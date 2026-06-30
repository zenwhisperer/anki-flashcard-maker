"""
sync_to_anki.py — Anki 卡片库同步引擎 v3

架构:
  cards/
    领域目录A/   → Anki 牌组 "领域A"
      主题1.md  → 标签: 领域A, 主题1
      主题2.md
    领域目录B/   → Anki 牌组 "领域B"
      ...

支持:
  - YAML Frontmatter: deck / category / tags（可选，覆盖默认值）
  - 递归扫描子目录
  - 自动创建不存在的 Anki 牌组
  - Pygments Monokai 内联语法高亮
"""
import urllib.request
import json
import re
import sys
import os
import hashlib
import time
import html as html_mod
import yaml
from pygments import highlight
from pygments.lexers import CppLexer
from pygments.formatters import HtmlFormatter

ANKICONNECT_URL = "http://localhost:8765"
MODEL_NAME = "BasicWithHighlightVSCode"
CARDS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards")

PYGMENTS_FORMATTER = HtmlFormatter(noclasses=True, style="monokai", nowrap=True)


# ---------- AnkiConnect API ----------

def anki_request(action, params=None):
    payload = {"action": action, "version": 6}
    if params is not None:
        payload["params"] = params
    req = urllib.request.Request(
        ANKICONNECT_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    resp = json.loads(urllib.request.urlopen(req, timeout=10).read())
    if resp.get("error"):
        raise Exception(f"AnkiConnect Error: {resp['error']}")
    return resp.get("result")


def ensure_deck_exists(deck_name):
    """确保 Anki 牌组存在，不存在则创建。"""
    existing = anki_request("deckNames")
    if deck_name not in existing:
        anki_request("createDeck", {"deck": deck_name})
        print(f"  [NEW DECK] {deck_name}")


# Pygments 缓存：相同代码块不重复高亮
_HIGHLIGHT_CACHE = {}


def highlight_code(code):
    code = html_mod.unescape(code)
    if not code.strip():
        return ""

    # 基于 hash 检查缓存
    code_hash = hashlib.md5(code.encode()).hexdigest()
    if code_hash in _HIGHLIGHT_CACHE:
        return _HIGHLIGHT_CACHE[code_hash]

    try:
        result = highlight(code, CppLexer(), PYGMENTS_FORMATTER)
    except Exception:
        result = html_mod.escape(code)

    _HIGHLIGHT_CACHE[code_hash] = result
    return result


def process_content(back_raw):
    """处理答案正文：代码块用 Pygments 高亮（带缓存），文本区域 \n → <br>"""
    placeholders = []

    def save_code(match):
        raw = match.group(1)
        highlighted = highlight_code(raw)
        if not highlighted:
            return ""
        block = (
            '<pre class="codeBlock" style="'
            "background-color:#272822;color:#f8f8f2;"
            "padding:12px 16px;border-radius:6px;"
            "margin:8px 0;overflow-x:auto;"
            "font-family:Consolas,monospace;"
            "font-size:13px;line-height:1.6;"
            "text-align:left;white-space:pre;"
            '">'
            f"<code>{highlighted}</code>"
            "</pre>"
        )
        placeholders.append(block)
        return f"__CODEBLOCK_{len(placeholders) - 1}__"

    protected = re.sub(r"<code>(.*?)</code>", save_code, back_raw, flags=re.DOTALL)
    textified = protected.replace("\n", "<br>")
    for i, block in enumerate(placeholders):
        textified = textified.replace(f"__CODEBLOCK_{i}__", block)
    return textified


# ---------- YAML Frontmatter 解析 ----------

def parse_frontmatter(content):
    """解析 YAML Frontmatter，返回 (metadata_dict, body_content)"""
    frontmatter = {}
    body = content

    # 匹配开头的 YAML block
    fm_match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if fm_match:
        try:
            frontmatter = yaml.safe_load(fm_match.group(1)) or {}
        except yaml.YAMLError:
            pass
        body = content[fm_match.end() :]

    return frontmatter, body


# ---------- 卡片解析 ----------

def parse_cards_from_file(filepath):
    """
    从 .md 文件解析卡片。
    文件顶部可含 YAML Frontmatter 定义 deck/category/tags。

    返回 [(front_html, back_html, deck_name, tags), ...]
    """
    with open(filepath, "r", encoding="utf-8") as f:
        raw = f.read()

    frontmatter, content = parse_frontmatter(raw)

    # 从路径推导默认值
    rel = os.path.relpath(filepath, CARDS_DIR)
    parts = rel.replace("\\", "/").split("/")
    domain = parts[0] if len(parts) > 1 else "general"
    basename = os.path.splitext(os.path.basename(filepath))[0]

    # deck: frontmatter > domain 目录名
    deck_name = frontmatter.get("deck", domain)
    # category: frontmatter > 文件名
    category = frontmatter.get("category", basename)
    # tags: frontmatter > 自动构建
    fm_tags = frontmatter.get("tags", [])
    if isinstance(fm_tags, str):
        fm_tags = [fm_tags]
    tags = ["vscode", domain, category] + fm_tags

    # 解析卡片
    blocks = re.split(r"\n## Q:\s*", content)
    cards = []

    for block in blocks[1:]:
        lines = block.strip().split("\n")
        if not lines:
            continue

        question = lines[0].strip()
        answer_lines = []
        answer_started = False
        code_block_open = False

        for line in lines[1:]:
            stripped = line.strip()
            if stripped.startswith("## Q:"):
                break
            if not code_block_open and stripped == "---":
                break
            if "<code>" in line:
                code_block_open = True
            if "</code>" in line:
                code_block_open = False
            if re.match(r"\*\*A:\*\*", line):
                answer_started = True
                answer_lines.append(re.sub(r"\*\*A:\*\*\s*", "", line))
            elif answer_started and (stripped or code_block_open):
                answer_lines.append(line)

        if question and answer_lines:
            front_html = f"<h3>{question}</h3>"
            back_html = process_content("\n".join(answer_lines))
            cards.append((front_html, back_html, deck_name, tags[:]))

    return cards


def find_card_files():
    """递归扫描 cards/ 下所有 .md 文件。"""
    if not os.path.isdir(CARDS_DIR):
        print(f"[ERROR] cards/ 目录不存在: {CARDS_DIR}", file=sys.stderr)
        sys.exit(1)

    all_files = []
    for root, dirs, files in os.walk(CARDS_DIR):
        for f in files:
            if f.endswith(".md"):
                all_files.append(os.path.join(root, f))

    if not all_files:
        print("[ERROR] cards/ 目录中未找到 .md 文件", file=sys.stderr)
        sys.exit(1)

    return sorted(all_files)


# ---------- 主流程 ----------

def main():
    files = find_card_files()

    # 打印领域概览
    domains = {}
    for fpath in files:
        rel = os.path.relpath(fpath, CARDS_DIR)
        domain = rel.replace("\\", "/").split("/")[0]
        domains.setdefault(domain, []).append(fpath)

    print(f"[INFO] 发现 {len(domains)} 个知识领域, {len(files)} 个卡片文件")

    for domain, dfiles in sorted(domains.items()):
        print(f"\n  📁 {domain}/")
        for fpath in dfiles:
            try:
                cards = parse_cards_from_file(fpath)
                fname = os.path.basename(fpath)
                deck = cards[0][2] if cards else "?"
                print(f"      {fname}  →  {len(cards)} 张 → 牌组 [{deck}]")
            except Exception as e:
                print(f"      {os.path.basename(fpath)}  →  ERROR: {e}")

    # 收集所有卡片
    all_cards = []
    for fpath in files:
        try:
            all_cards.extend(parse_cards_from_file(fpath))
        except Exception as e:
            print(f"  [ERROR] {os.path.basename(fpath)}: {e}")

    if not all_cards:
        print("\n[INFO] 未找到任何卡片。")
        return

    # 预创建所需牌组
    needed_decks = set(c[2] for c in all_cards)
    print(f"\n[INFO] 共 {len(all_cards)} 张卡片, {len(needed_decks)} 个牌组")
    for deck_name in sorted(needed_decks):
        try:
            ensure_deck_exists(deck_name)
        except Exception as e:
            print(f"  [WARN] 创建牌组失败 [{deck_name}]: {e}")

    # ====== 批量同步（性能优化关键）======
    print(f"\n[INFO] 批量推送中...")
    t0 = time.time()

    notes_payload = []
    for front_html, back_html, deck_name, tags in all_cards:
        notes_payload.append({
            "deckName": deck_name,
            "modelName": MODEL_NAME,
            "fields": {"Front": front_html, "Back": back_html},
            "tags": tags,
        })

    try:
        result = anki_request("addNotes", {"notes": notes_payload})
        # result 是一个列表，每个元素要么是 noteId，要么是 null（重复）
        added = sum(1 for r in result if r is not None)
        dups = sum(1 for r in result if r is None)
        elapsed = time.time() - t0
        print(f"\n=== 同步完成 ({elapsed:.1f}s) ===\n  新增 {added} | 跳过(重复) {dups} | 缓存命中 {len(_HIGHLIGHT_CACHE)}")
    except Exception as e:
        print(f"\n[ERROR] 批量同步失败: {e}")


if __name__ == "__main__":
    main()
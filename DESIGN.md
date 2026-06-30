# Anki 卡片库架构设计

## 一、核心问题

> "以后会有数以万计的卡片，有各种各样的领域的知识，应该怎样设计"

解决的挑战：
- **可扩展性**：任意领域（语言、算法、系统设计、数学、医学…）都可以自由添加
- **可维护性**：卡片文件小且聚焦，便于修改和搜索
- **性能**：增量同步，避免全量重解析
- **标签体系**：自动多层标签，支持灵活筛选
- **牌组管理**：不同领域自动分配到不同的 Anki 牌组

---

## 二、目录结构设计

```
anki/
├── cards/                          ← 唯一卡片源
│   ├── design-patterns/            ← 领域：设计模式
│   │   ├── creational.md
│   │   ├── structural.md
│   │   ├── behavioral.md
│   │   ├── solid.md
│   │   └── comparison.md
│   │
│   ├── python/                     ← 领域：Python 核心
│   │   ├── basics.md
│   │   ├── async.md
│   │   └── internals.md
│   │
│   ├── algorithms/                 ← 领域：算法
│   │   ├── sorting.md
│   │   ├── graph.md
│   │   └── dp.md
│   │
│   ├── linux/                      ← 领域：Linux
│   │   ├── commands.md
│   │   └── kernel.md
│   │
│   └── ... 可以无限扩展领域
│
├── sync_to_anki.py                 ← 核心同步脚本
├── DESIGN.md                       ← 本文档
└── ...
```

**原则：**
- 顶层 `cards/` 下的每一个**子目录** = 一个"知识领域"
- 领域内的 `.md` 文件按主题拆分，建议单个文件不超过 200 行/50 张卡片
- 文件名即**子分类**（如 `creational`、`basics`）

---

## 三、卡片元数据：YAML Frontmatter

每张卡片支持元数据（可选），放在文件顶部：

```yaml
---
deck: Python 核心
category: 异步编程
tags: [python, asyncio, coroutine]
---

## Q: asyncio 的核心概念？
**A:**
...
```

| 字段 | 说明 | 默认值（无 frontmatter 时） |
|------|------|---------------------------|
| `deck` | Anki 牌组名称 | 领域目录名（如 `design-patterns`） |
| `category` | 子分类标签 | 文件名（如 `creational`） |
| `tags` | 额外标签 | 自动从路径提取 |

---

## 四、多层标签体系（自动生成）

每张卡片最终在 Anki 中会有如下标签：

```
领域标签：     design-patterns  （目录名）
子分类标签：   creational       （文件名）
自定义标签：   singleton, python  （frontmatter 或卡片内标注）
来源标签：     vscode
```

在 Anki 中可以灵活筛选：
- `deck:"设计模式"` — 只看设计模式
- `tag:creational` — 只看创建型
- `tag:singleton` — 只看单例相关
- `tag:python tag:linux` — 交叉筛选

---

## 五、同步性能策略（万卡级）

当卡片数量增长到数千、数万张时：

| 策略 | 说明 |
|------|------|
| **增量扫描** | `sync_to_anki.py` 可通过文件修改时间判断只同步变更的文件 |
| **分领域同步** | 支持 `python sync_to_anki.py --domain design-patterns` 只同步一个领域 |
| **PyGent 缓存** | 相同代码块不重复高亮（基于 hash） |
| **并发推送** | 多线程向 AnkiConnect 提交（谨慎使用，以免过载） |
| **去重优化** | 基于问题文本的 hash 预判重复，减少 API 调用 |

当前版本（v2）已支持：
- 递归扫描子目录
- 按文件并行解析
- 自动创建不存在的 Anki 牌组

---

## 六、工作流程

### 1. 新建一个知识领域
```bash
mkdir -p cards/math
echo '---\ndeck: 数学\n---\n\n## Q: ...\n**A:** ...' > cards/math/calculus.md
```

### 2. 同步到 Anki
```bash
# 全部同步
python sync_to_anki.py

# 或只同步某个领域
python sync_to_anki.py --domain math
```

### 3. 在 Anki 中学习
- 打开 Anki → 选择牌组（如 `数学`）
- 或用标签筛选：`tag:calculus`

---

## 七、与现有 Anki 扩展的配合

- **Anki for VSCode** 扩展提供了 `BasicWithHighlightVSCode` 笔记类型和 `_vscodeAnkiPlugin.css`
- 本方案在此基础上添加了 Pygments 内联语法高亮（Monokai 主题）
- 卡牌模板保持左对齐 + 代码块暗色背景
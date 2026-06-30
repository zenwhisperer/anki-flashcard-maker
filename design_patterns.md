# 常用软件设计模式 — 文档

> 涵盖 23 种 GoF 设计模式 + 5 条 SOLID 原则
> 配套代码: [design_patterns.py](design_patterns.py)
> Anki 卡片源: [cards.md](cards.md)

---

## 一、创建型模式 (Creational) — 5 种

| 模式 | 一句话定义 | 适用场景 |
|------|-----------|----------|
| **Singleton** | 确保一个类只有一个实例 | 数据库连接池、配置管理器 |
| **Factory Method** | 子类决定实例化哪个类 | 不知道对象具体类型时 |
| **Abstract Factory** | 创建一系列相关对象家族 | 跨平台 UI 组件库 |
| **Builder** | 分步构建复杂对象 | 参数多且可选的对象 |
| **Prototype** | 克隆已有对象创建新对象 | 对象创建成本高时 |

```mermaid
classDiagram
    class Singleton {
        -_instance: Optional~Singleton~
        +__new__() Singleton
    }
    class Logistics {
        <<abstract>>
        +create_transport() Transport
        +plan_delivery() str
    }
    class Transport {
        <<abstract>>
        +deliver() str
    }
    Logistics <|-- RoadLogistics
    Logistics <|-- SeaLogistics
    Transport <|-- Truck
    Transport <|-- Ship
    RoadLogistics ..> Truck
    SeaLogistics ..> Ship
```

---

## 二、结构型模式 (Structural) — 7 种

| 模式 | 一句话定义 | 适用场景 |
|------|-----------|----------|
| **Adapter** | 转换接口使不兼容类协作 | 遗留系统集成 |
| **Bridge** | 分离抽象与实现，独立变化 | 多维度扩展 |
| **Composite** | 树形结构，统一处理整体/部分 | 文件系统、UI 组件树 |
| **Decorator** | 动态添加职责 | IO 流包装、中间件 |
| **Facade** | 统一高层接口简化子系统 | 复杂库封装 |
| **Flyweight** | 共享细粒度对象节省内存 | 大量相似对象 |
| **Proxy** | 控制对象访问 | 延迟加载、权限控制 |

---

## 三、行为型模式 (Behavioral) — 11 种

| 模式 | 一句话定义 | 适用场景 |
|------|-----------|----------|
| **Chain of Resp.** | 请求沿链传递直到被处理 | 审批流、中间件 |
| **Command** | 请求封装为对象 | 撤销/重做、任务队列 |
| **Iterator** | 顺序访问集合不暴露内部 | 遍历集合 |
| **Mediator** | 中介者协调对象交互 | 聊天室、GUI 组件 |
| **Memento** | 捕获/恢复对象状态 | 编辑器撤销、游戏存档 |
| **Observer** | 一对多依赖通知 | 事件监听、MVC |
| **State** | 对象行为随状态改变 | 工单流转、TCP 状态 |
| **Strategy** | 算法族可相互替换 | 排序策略、支付方式 |
| **Template Method** | 定义算法骨架，子类填空 | 框架设计 |
| **Visitor** | 不改变元素类添加新操作 | 编译器 AST、购物车 |
| **Interpreter** | 定义文法并解释句子 | SQL 解析、DSL |

---

## 四、SOLID 原则

| 原则 | 含义 | 记忆要点 |
|------|------|----------|
| **S** RP | 单一职责 | 一个类只做一件事 |
| **O** CP | 开闭原则 | 扩展开放，修改关闭 |
| **L** SP | 里氏替换 | 子类必须能替换父类 |
| **I** SP | 接口隔离 | 不强迫依赖不需要的接口 |
| **D** IP | 依赖倒置 | 依赖抽象而非具体实现 |

---

## 五、模式对比速查

| 对比组 | 核心区别 |
|--------|----------|
| 策略 vs 状态 vs 模板方法 | 策略=客户端选算法；状态=内部自动切换；模板=基类控制流程 |
| 代理 vs 装饰器 vs 适配器 | 代理=控制访问；装饰器=增强功能；适配器=转换接口 |
| 工厂方法 vs 抽象工厂 | 工厂方法=1个产品；抽象工厂=1族产品 |
| 桥接 vs 适配器 | 桥接=设计时拆分维度；适配器=补救接口不匹配 |

---

## 六、项目文件说明

| 文件 | 用途 |
|------|------|
| `design_patterns.py` | 全部 23 种模式的 Python 可运行代码示例 |
| `cards.md` | Anki 卡片源文件（Q/A 格式） |
| `sync_to_anki.py` | 解析 cards.md 并推送到 Anki |
| `verify_cards.py` | 查看已同步的卡片 |
| `.vscode/tasks.json` | 一键同步任务（Ctrl+Shift+B） |
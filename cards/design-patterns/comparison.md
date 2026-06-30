---
deck: 设计模式
category: 对比速查
---

## Q: 23 种 GoF 设计模式分哪三大类？
**A:**
<b>创建型 (5 种)：</b>Singleton、Factory Method、Abstract Factory、Builder、Prototype
<br><br>
<b>结构型 (7 种)：</b>Adapter、Bridge、Composite、Decorator、Facade、Flyweight、Proxy
<br><br>
<b>行为型 (11 种)：</b>Chain of Responsibility、Command、Iterator、Mediator、Memento、Observer、State、Strategy、Template Method、Visitor、Interpreter
<br><br>
<b>记忆技巧：</b><br>
- 创建型：<b>谁</b>创建对象（把 new 抽象掉）<br>
- 结构型：对象<b>怎么</b>组合在一起<br>
- 行为型：对象<b>如何</b>交互和分配职责

## Q: 策略模式 vs 状态模式 vs 模板方法模式？
**A:**
| 模式 | 核心 | 变化方式 | 关系 |
|------|------|----------|------|
| <b>策略</b> | 算法可替换 | 客户端显式切换 | 组合 |
| <b>状态</b> | 行为随状态变 | 内部自动切换 | 组合 |
| <b>模板方法</b> | 骨架固定 | 子类覆写步骤 | 继承 |

<b>一句话区分：</b><br>
- 策略：你<b>选择</b>用哪个算法<br>
- 状态：对象<b>自己</b>在不同状态间切换<br>
- 模板方法：基类<b>控制</b>流程，子类填空

## Q: 代理模式 vs 装饰器模式 vs 适配器模式？
**A:**
| 模式 | 目的 | 接口 |
|------|------|------|
| <b>代理</b> | 控制访问 | 相同接口 |
| <b>装饰器</b> | 增强功能 | 相同接口 |
| <b>适配器</b> | 转换接口 | 不同接口 |

<b>一句话区分：</b><br>
- 代理：<b>替身</b>（权限/延迟/日志）<br>
- 装饰器：<b>洋葱</b>（层层包裹增强）<br>
- 适配器：<b>转接头</b>（接口不兼容变兼容）
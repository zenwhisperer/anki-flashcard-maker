---
deck: 设计模式
category: SOLID 原则
---

## Q: 单一职责原则 (SRP) 的核心思想？
**A:**
<b>一个类应该只有一个引起它变化的原因（只做一件事）。</b>
<br><br>
<b>违反 SRP 的典型：</b>一个 Report 类同时负责 generate_pdf()、save_to_db()、send_email()。<br>
<b>修复：</b>拆分为 ReportGenerator、ReportRepository、EmailService 三个类。
<br><br>
<code>// Bad: 一个类干三件事
class Report {
public:
    std::string generatePDF() const { return "PDF"; }
    void saveToDB() { /* ... */ }
    void sendEmail() { /* ... */ }
};

// Good: 拆分为三个单一职责的类
class ReportGenerator {
public:
    std::string generate(const std::string& data) const {
        return "Report: " + data;
    }
};

class ReportRepository {
public:
    void save(const std::string& report) const {
        std::cout << "Saved: " << report << std::endl;
    }
};</code>

## Q: 开闭原则 (OCP) 的核心思想？
**A:**
<b>软件实体（类、模块、函数）应该对扩展开放，对修改关闭。</b>
<br><br>
<b>实现方式：</b>通过抽象（接口/基类）来实现多态扩展，而不是修改已有代码。<br>
<b>典型场景：</b>添加新支付方式、新打折策略时不需要改 PriceCalculator。
<br><br>
<code>class Discount {
public:
    virtual ~Discount() = default;
    virtual double apply(double price) const = 0;
};

class VipDiscount : public Discount {
public:
    double apply(double price) const override { return price * 0.8; }
};

class NewUserDiscount : public Discount {  // 扩展：新增策略，不修改已有代码
public:
    double apply(double price) const override { return price * 0.9; }
};

class PriceCalculator {  // 对修改关闭
    const Discount& discount_;
public:
    explicit PriceCalculator(const Discount& d) : discount_(d) {}
    double calc(double price) const { return discount_.apply(price); }
};</code>

## Q: 里氏替换原则 (LSP) 的核心思想？
**A:**
<b>子类型必须能够替换它们的基类型。即任何基类可以出现的地方，子类一定可以出现。</b>
<br><br>
<b>经典违反案例：</b>正方形继承矩形（setWidth 破坏了矩形的不变性）、企鹅继承鸟（不能飞）。<br>
<b>修复：</b>重构继承关系，或用组合代替继承。
<br><br>
<code>// 违反 LSP
class Bird {
public:
    virtual std::string fly() const { return "飞"; }
};

class Penguin : public Bird {
public:
    std::string fly() const override {
        throw std::runtime_error("企鹅不能飞!");  // 违反！
    }
};

// 修复：分离能飞的鸟
class FlyingBird {
public:
    virtual std::string fly() const { return "飞"; }
};

class SwimmingBird {
public:
    virtual std::string swim() const { return "游"; }
};</code>

## Q: 接口隔离原则 (ISP) 的核心思想？
**A:**
<b>客户端不应该被强迫依赖它们不使用的接口。大接口应拆分为更小、更专注的接口。</b>
<br><br>
<b>典型问题：</b>一个 Worker 接口有 work()、eat()、sleep()，Robot 被迫实现不需要的方法。<br>
<b>修复：</b>拆分为 Workable、Eatable 等独立接口。
<br><br>
<code>// Bad: 大接口
class Worker {
public:
    virtual void work() = 0;
    virtual void eat() = 0;   // Robot 不需要这个！
};

// Good: 拆分小接口
class Workable {
public:
    virtual ~Workable() = default;
    virtual std::string work() const = 0;
};

class Eatable {
public:
    virtual ~Eatable() = default;
    virtual std::string eat() const = 0;
};

class Human : public Workable, public Eatable {
public:
    std::string work() const override { return "人类工作"; }
    std::string eat() const override { return "人类吃饭"; }
};

class Robot : public Workable {  // 只依赖需要的 Workable
public:
    std::string work() const override { return "机器工作"; }
};</code>

## Q: 依赖倒置原则 (DIP) 的核心思想？
**A:**
<b>高层模块不应该依赖低层模块，两者都应该依赖抽象。抽象不应该依赖细节，细节应该依赖抽象。</b>
<br><br>
<b>典型重构：</b>App 直接依赖 MySQL → App 依赖 DBInterface，MySQL 和 Postgres 都实现 DBInterface（依赖注入）。
<br><br>
<b>一句话：</b>"倒置"是指传统自上而下的依赖方向被反转——现在双方都依赖中间的抽象层。
<br><br>
<code>// Bad: 高层直接依赖低层
class App {
    MySQL db_;  // 硬编码！
};

// Good: 依赖抽象
class DBInterface {
public:
    virtual ~DBInterface() = default;
    virtual std::string query(const std::string& sql) const = 0;
};

class MySQL : public DBInterface {
public:
    std::string query(const std::string& sql) const override {
        return "MySQL: " + sql;
    }
};

class Postgres : public DBInterface {
public:
    std::string query(const std::string& sql) const override {
        return "Postgres: " + sql;
    }
};

class App {
    const DBInterface& db_;
public:
    explicit App(const DBInterface& db) : db_(db) {}
    std::string runQuery(const std::string& sql) const {
        return db_.query(sql);
    }
};

// 运行时注入具体实现
Postgres pg;
App app(pg);</code>

## Q: SOLID 五大原则速记口诀？
**A:**
<b>S</b>RP — 单一职责：一个类只干一件事<br>
<b>O</b>CP — 开闭原则：对扩展开放，对修改关闭<br>
<b>L</b>SP — 里氏替换：子类必须能替换父类<br>
<b>I</b>SP — 接口隔离：不强迫依赖不需要的接口<br>
<b>D</b>IP — 依赖倒置：依赖抽象而非具体实现
<br><br>
<b>记忆技巧：</b>SOLID = SO(L)ID<br>
- <b>SO</b>: 稳定（单一+开闭）<br>
- <b>L</b>: 关系（替换）<br>
- <b>ID</b>: 接口（隔离+倒置）
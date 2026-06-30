---
deck: 设计模式
category: 行为型
---

## Q: 责任链模式 (Chain of Responsibility) 的核心思想？
**A:**
<b>使多个对象都有机会处理请求，避免请求的发送者和接收者之间的耦合。将这些对象连成一条链，沿链传递请求直到有对象处理它。</b>
<br><br>
<b>真实类比：</b>审批流程（主管→经理→总监）、Java Filter Chain、Python 中间件。
<br><br>
<b>C++ 实现：</b>
<code>class Handler {
protected:
    std::unique_ptr<Handler> next_;
public:
    virtual ~Handler() = default;
    Handler& setNext(std::unique_ptr<Handler> next) {
        next_ = std::move(next);
        return *next_;
    }
    virtual std::string handle(const std::string& request) {
        return next_ ? next_->handle(request) : "无处理者";
    }
};

class AuthHandler : public Handler {
public:
    std::string handle(const std::string& req) override {
        return (req == "auth") ? "身份验证通过" : Handler::handle(req);
    }
};

class LogHandler : public Handler {
public:
    std::string handle(const std::string& req) override {
        return (req == "log") ? "日志已记录" : Handler::handle(req);
    }
};

// 组装链
auto auth = std::make_unique<AuthHandler>();
auto log = std::make_unique<LogHandler>();
auth->setNext(std::move(log));
auth->handle("auth");  // "身份验证通过"</code>

## Q: 命令模式 (Command) 解决了什么问题？
**A:**
<b>将请求封装为对象，从而可用不同的请求参数化客户端、支持请求排队/记录日志/撤销操作。</b>
<br><br>
<b>适用场景：</b>遥控器、撤销/重做（Undo/Redo）、任务队列、宏命令。
<br><br>
<b>C++ 实现：</b>
<code>class Command {
public:
    virtual ~Command() = default;
    virtual std::string execute() const = 0;
};

class Light {
public:
    std::string turnOn() const { return "灯: 开了"; }
    std::string turnOff() const { return "灯: 关了"; }
};

class LightOnCommand : public Command {
    const Light& light_;
public:
    explicit LightOnCommand(const Light& l) : light_(l) {}
    std::string execute() const override { return light_.turnOn(); }
};

class RemoteControl {
    std::unique_ptr<Command> command_;
public:
    void setCommand(std::unique_ptr<Command> cmd) { command_ = std::move(cmd); }
    std::string pressButton() const {
        return command_ ? command_->execute() : "无命令";
    }
};</code>

## Q: 迭代器模式 (Iterator) 的核心思想？
**A:**
<b>提供一种方法顺序访问聚合对象中的各个元素，而不暴露其内部表示。</b>
<br><br>
<b>C++ 原生支持：</b>STL 迭代器（`begin()`/`end()`），`range-for` 语法。
<br><br>
<b>结构：</b>Aggregate（集合）→ createIterator() → Iterator → hasNext()/next()
<br><br>
<code>template<typename T>
class Iterator {
public:
    virtual ~Iterator() = default;
    virtual bool hasNext() const = 0;
    virtual T next() = 0;
};

template<typename T>
class NameCollection {
    std::vector<T> items_;
public:
    void add(T item) { items_.push_back(std::move(item)); }
    auto begin() { return items_.begin(); }
    auto end() { return items_.end(); }
};</code>

## Q: 中介者模式 (Mediator) 解决了什么问题？
**A:**
<b>用一个中介对象来封装一系列对象之间的交互，使各对象不需要显式地相互引用，从而降低耦合。</b>
<br><br>
<b>真实类比：</b>聊天室服务（用户不直接发消息，通过聊天室转发）。
<br><br>
<b>C++ 实现：</b>
<code>class ChatMediator {
public:
    virtual ~ChatMediator() = default;
    virtual void sendMessage(const std::string& msg, const std::string& sender) = 0;
};

class ChatRoom : public ChatMediator {
    std::unordered_map<std::string, std::vector<std::string>> inboxes_;
public:
    void addUser(const std::string& name) { inboxes_[name] = {}; }
    void sendMessage(const std::string& msg, const std::string& sender) override {
        for (auto& [name, inbox] : inboxes_)
            if (name != sender) inbox.push_back(sender + ": " + msg);
    }
};</code>

## Q: 备忘录模式 (Memento) 的核心思想？
**A:**
<b>在不破坏封装性的前提下，捕获一个对象的内部状态，并在对象之外保存这个状态，以便之后恢复。</b>
<br><br>
<b>适用场景：</b>编辑器撤销（Undo）、游戏存档、事务回滚。
<br><br>
<b>C++ 实现：</b>
<code>class EditorMemento {
    std::string content_;
    friend class TextEditor;
    explicit EditorMemento(std::string c) : content_(std::move(c)) {}
public:
    std::string getContent() const { return content_; }
};

class TextEditor {
    std::string content_;
public:
    void type(const std::string& words) { content_ += words; }
    EditorMemento save() const { return EditorMemento(content_); }
    void restore(const EditorMemento& m) { content_ = m.content_; }
    std::string getContent() const { return content_; }
};</code>

## Q: 观察者模式 (Observer) 的核心思想？
**A:**
<b>定义对象之间的一对多依赖关系，当一个对象状态改变时，所有依赖它的对象都自动收到通知并更新。</b>
<br><br>
<b>又名：</b>发布-订阅（Pub-Sub）。
<br><br>
<b>典型应用：</b>事件监听（DOM 事件）、MVC 架构（Model → View）。
<br><br>
<code>class Observer {
public:
    virtual ~Observer() = default;
    virtual void update(const std::string& msg) = 0;
};

class Subject {
    std::vector<std::unique_ptr<Observer>> observers_;
public:
    void attach(std::unique_ptr<Observer> o) { observers_.push_back(std::move(o)); }
    void notify(const std::string& msg) {
        for (auto& o : observers_) o->update(msg);
    }
};

class EmailObserver : public Observer {
    std::string email_;
public:
    explicit EmailObserver(std::string e) : email_(std::move(e)) {}
    void update(const std::string& msg) override {
        std::cout << "发送邮件到 " << email_ << ": " << msg << std::endl;
    }
};</code>

## Q: 观察者模式与发布-订阅模式的区别？
**A:**
<b>观察者模式：</b>Subject 和 Observer 是直接耦合的（Subject 维护 Observer 列表，同步调用）。<br>
<b>发布-订阅模式：</b>Publisher 和 Subscriber 通过 Event Bus / Broker 解耦（异步，通常跨进程/跨服务）。
<br><br>
<b>简单记忆：</b>观察者 = 老师直接通知学生；发布-订阅 = 老师发到布告栏，学生自己去看。

## Q: 状态模式 (State) 解决了什么问题？
**A:**
<b>允许对象在其内部状态改变时改变它的行为，对象看起来似乎修改了它的类。</b>
<br><br>
<b>适用场景：</b>消除庞大的 if-else/switch 状态判断。
<b>典型例子：</b>工单状态流转（新建→处理中→已解决）、TCP 连接状态。
<br><br>
<code>class State {
public:
    virtual ~State() = default;
    virtual std::string handle() = 0;
};

class NewState : public State {
public:
    std::string handle() override {
        return "新建 -> 已分配";
    }
};

class AssignedState : public State {
public:
    std::string handle() override {
        return "已分配 -> 已解决";
    }
};

class TicketContext {
    std::unique_ptr<State> state_;
public:
    void setState(std::unique_ptr<State> s) { state_ = std::move(s); }
    std::string request() { return state_->handle(); }
};</code>

## Q: 策略模式 (Strategy) 解决了什么问题？
**A:**
<b>定义一系列算法，把它们一个个封装起来，并使它们可以相互替换。策略模式使算法独立于使用它的客户端而变化。</b>
<br><br>
<b>与状态模式的区别：</b>策略由客户端显式选择和切换；状态是内部自动切换。<br>
<b>典型应用：</b>排序策略（冒泡/快排/归并）、支付方式。
<br><br>
<code>class SortStrategy {
public:
    virtual ~SortStrategy() = default;
    virtual std::vector<int> sort(std::vector<int> data) const = 0;
};

class BubbleSort : public SortStrategy {
public:
    std::vector<int> sort(std::vector<int> data) const override {
        for (size_t i = 0; i < data.size(); ++i)
            for (size_t j = 0; j < data.size() - i - 1; ++j)
                if (data[j] > data[j + 1])
                    std::swap(data[j], data[j + 1]);
        return data;
    }
};

class Sorter {
    std::unique_ptr<SortStrategy> strategy_;
public:
    void setStrategy(std::unique_ptr<SortStrategy> s) { strategy_ = std::move(s); }
    std::vector<int> execute(std::vector<int> data) const {
        return strategy_->sort(std::move(data));
    }
};</code>

## Q: 模板方法模式 (Template Method) 的核心思想？
**A:**
<b>在一个方法中定义算法的骨架（模板），将一些步骤延迟到子类中实现。子类可以不改变算法结构，重新定义某些步骤。</b>
<br><br>
<b>核心原则：</b>好莱坞原则——"Don't call us, we'll call you."<br>
<b>与策略模式的区别：</b>模板方法用<b>继承</b>；策略模式用<b>组合</b>。
<br><br>
<code>class DataProcessor {
public:
    virtual ~DataProcessor() = default;
    std::string process() const {
        auto data = readData();
        data = transform(data);
        return save(data);
    }
protected:
    virtual std::string readData() const = 0;
    virtual std::string transform(std::string data) const = 0;
    virtual std::string save(const std::string& data) const {
        return "保存: " + data;
    }
};

class CSVProcessor : public DataProcessor {
    std::string readData() const override { return "name,age"; }
    std::string transform(std::string data) const override {
        std::transform(data.begin(), data.end(), data.begin(), ::toupper);
        return data;
    }
};</code>

## Q: 访问者模式 (Visitor) 的核心思想？
**A:**
<b>表示一个作用于某对象结构中各元素的操作。它使你可以在不改变各元素的类的前提下，定义作用于这些元素的新操作。</b>
<br><br>
<b>适用场景：</b>元素结构稳定但操作经常变化（如编译器 AST 遍历、购物车计算）。<br>
<b>双分派：</b>`element.accept(visitor)` → `visitor.visit(element)`
<br><br>
<code>class Visitor;
class Element {
public:
    virtual ~Element() = default;
    virtual std::string accept(Visitor& v) const = 0;
};

class Book : public Element {
public:
    double price;
    std::string accept(Visitor& v) const override;
};

class Fruit : public Element {
public:
    double price, weight;
    std::string accept(Visitor& v) const override;
};

class Visitor {
public:
    virtual std::string visitBook(const Book& b) { return "书籍: " + std::to_string(b.price); }
    virtual std::string visitFruit(const Fruit& f) { return "水果: " + std::to_string(f.price * f.weight); }
};

std::string Book::accept(Visitor& v) const { return v.visitBook(*this); }
std::string Fruit::accept(Visitor& v) const { return v.visitFruit(*this); }</code>

## Q: 解释器模式 (Interpreter) 的核心思想？
**A:**
<b>给定一个语言，定义它的文法的一种表示，并定义一个解释器，这个解释器使用该表示来解释语言中的句子。</b>
<br><br>
<b>适用场景：</b>SQL 解析、正则表达式引擎、数学表达式求值、简单 DSL。
<br><br>
<code>class Expression {
public:
    virtual ~Expression() = default;
    virtual int interpret(const std::unordered_map<std::string, int>& ctx) const = 0;
};

class Number : public Expression {
    int value_;
public:
    explicit Number(int v) : value_(v) {}
    int interpret(const auto&) const override { return value_; }
};

class Add : public Expression {
    std::unique_ptr<Expression> left_, right_;
public:
    Add(std::unique_ptr<Expression> l, std::unique_ptr<Expression> r)
        : left_(std::move(l)), right_(std::move(r)) {}
    int interpret(const auto& ctx) const override {
        return left_->interpret(ctx) + right_->interpret(ctx);
    }
};</code>
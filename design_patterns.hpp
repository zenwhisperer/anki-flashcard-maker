// ============================================================
//  常用软件设计模式 — C++ 代码示例
//  C++17 标准，涵盖 23 种 GoF 模式 + SOLID 原则
// ============================================================

#pragma once
#include <iostream>
#include <memory>
#include <string>
#include <vector>
#include <unordered_map>
#include <algorithm>

// ============================
//  一、创建型模式
// ============================

// 1. Singleton (单例) — Meyer's Singleton (C++11 线程安全)
class Singleton {
public:
    static Singleton& getInstance() {
        static Singleton instance;
        return instance;
    }
private:
    Singleton() = default;
    Singleton(const Singleton&) = delete;
    Singleton& operator=(const Singleton&) = delete;
};

// 2. Factory Method (工厂方法)
struct Transport { virtual ~Transport() = default; virtual std::string deliver() const = 0; };
struct Truck : Transport { std::string deliver() const override { return "陆路运输"; } };
struct Ship : Transport { std::string deliver() const override { return "海运运输"; } };

struct Logistics {
    virtual ~Logistics() = default;
    virtual std::unique_ptr<Transport> createTransport() const = 0;
    std::string planDelivery() const { return createTransport()->deliver(); }
};
struct RoadLogistics : Logistics { std::unique_ptr<Transport> createTransport() const override { return std::make_unique<Truck>(); } };
struct SeaLogistics : Logistics { std::unique_ptr<Transport> createTransport() const override { return std::make_unique<Ship>(); } };

// 3. Abstract Factory (抽象工厂)
struct Button { virtual ~Button() = default; virtual std::string paint() const = 0; };
struct WinButton : Button { std::string paint() const override { return "Windows 风格按钮"; } };
struct MacButton : Button { std::string paint() const override { return "macOS 风格按钮"; } };

struct GUIFactory { virtual ~GUIFactory() = default; virtual std::unique_ptr<Button> createButton() const = 0; };
struct WinFactory : GUIFactory { std::unique_ptr<Button> createButton() const override { return std::make_unique<WinButton>(); } };
struct MacFactory : GUIFactory { std::unique_ptr<Button> createButton() const override { return std::make_unique<MacButton>(); } };

// 4. Builder (建造者)
class Pizza {
public:
    std::string size;
    bool cheese = false, pepperoni = false;
    std::string desc() const { return size + ", cheese=" + std::to_string(cheese); }
};
class PizzaBuilder {
    Pizza p;
public:
    PizzaBuilder& setSize(std::string s) { p.size = std::move(s); return *this; }
    PizzaBuilder& addCheese() { p.cheese = true; return *this; }
    PizzaBuilder& addPepperoni() { p.pepperoni = true; return *this; }
    Pizza build() const { return p; }
};

// 5. Prototype (原型)
struct Shape { virtual ~Shape() = default; virtual std::unique_ptr<Shape> clone() const = 0; virtual std::string type() const = 0; };
struct Circle : Shape {
    int r;
    explicit Circle(int radius) : r(radius) {}
    std::unique_ptr<Shape> clone() const override { return std::make_unique<Circle>(*this); }
    std::string type() const override { return "Circle(r=" + std::to_string(r) + ")"; }
};

// ============================
//  二、结构型模式
// ============================

// 6. Adapter (适配器)
class OldPrinter {
public:
    std::string printText(const std::string& t) const { return "旧打印机: " + t; }
};
struct NewPrinterInterface { virtual ~NewPrinterInterface() = default; virtual std::string printMessage(const std::string& msg) const = 0; };
struct PrinterAdapter : NewPrinterInterface {
    const OldPrinter& p;
    explicit PrinterAdapter(const OldPrinter& pr) : p(pr) {}
    std::string printMessage(const std::string& msg) const override { return p.printText(msg); }
};

// 7. Bridge (桥接)
struct Renderer { virtual ~Renderer() = default; virtual std::string renderCircle(double r) const = 0; };
struct VectorRenderer : Renderer { std::string renderCircle(double r) const override { return "矢量: r=" + std::to_string(r); } };

struct Shape2 { const Renderer& renderer; explicit Shape2(const Renderer& r) : renderer(r) {} virtual std::string draw() const = 0; };
struct Circle2 : Shape2 {
    double radius;
    Circle2(const Renderer& r, double rad) : Shape2(r), radius(rad) {}
    std::string draw() const override { return renderer.renderCircle(radius); }
};

// 8. Composite (组合)
struct Component { virtual ~Component() = default; virtual std::string operation() const = 0; };
struct Leaf : Component {
    std::string name;
    explicit Leaf(std::string n) : name(std::move(n)) {}
    std::string operation() const override { return "Leaf(" + name + ")"; }
};
struct Composite : Component {
    std::string name;
    std::vector<std::unique_ptr<Component>> children;
    explicit Composite(std::string n) : name(std::move(n)) {}
    void add(std::unique_ptr<Component> c) { children.push_back(std::move(c)); }
    std::string operation() const override {
        std::string r = "Composite(" + name + ")->[";
        for (auto& c : children) r += c->operation() + ", ";
        return r + "]";
    }
};

// 9. Decorator (装饰器)
struct Coffee { virtual ~Coffee() = default; virtual double cost() const = 0; virtual std::string desc() const = 0; };
struct SimpleCoffee : Coffee { double cost() const override { return 5.0; } std::string desc() const override { return "纯咖啡"; } };
struct MilkDecorator : Coffee {
    const Coffee& c;
    explicit MilkDecorator(const Coffee& coffee) : c(coffee) {}
    double cost() const override { return c.cost() + 1.5; }
    std::string desc() const override { return c.desc() + " + 牛奶"; }
};

// 10. Facade (外观)
struct CPU { std::string freeze() const { return "CPU:冻结"; } std::string exec() const { return "CPU:执行"; } };
struct Memory { std::string load(const std::string& d) const { return "Mem:" + d; } };
struct ComputerFacade {
    CPU cpu; Memory mem;
    std::string start() const { return cpu.freeze() + "|" + mem.load("BOOT") + "|" + cpu.exec(); }
};

// 11. Flyweight (享元)
struct TreeType { std::string name, color; TreeType(std::string n, std::string c) : name(std::move(n)), color(std::move(c)) {} };
struct TreeFactory {
    inline static std::unordered_map<std::string, TreeType> types;
    static const TreeType& get(const std::string& n, const std::string& c) {
        auto k = n + "_" + c;
        if (!types.count(k)) types.emplace(k, TreeType(n, c));
        return types.at(k);
    }
};

// 12. Proxy (代理)
struct Subject { virtual ~Subject() = default; virtual std::string request() const = 0; };
struct RealSubject : Subject { std::string request() const override { return "真实处理"; } };
struct Proxy : Subject {
    mutable std::unique_ptr<RealSubject> real;
    bool check() const { return true; }
    std::string request() const override {
        if (!check()) return "拒绝";
        if (!real) real = std::make_unique<RealSubject>();
        return "日志->" + real->request();
    }
};

// ============================
//  三、行为型模式
// ============================

// 13. Chain of Responsibility (责任链)
struct Handler {
    std::unique_ptr<Handler> next;
    virtual ~Handler() = default;
    Handler& setNext(std::unique_ptr<Handler> n) { next = std::move(n); return *next; }
    virtual std::string handle(const std::string& r) { return next ? next->handle(r) : "无处理者"; }
};
struct AuthHandler : Handler { std::string handle(const std::string& r) override { return r == "auth" ? "验证通过" : Handler::handle(r); } };
struct LogHandler : Handler { std::string handle(const std::string& r) override { return r == "log" ? "已记录" : Handler::handle(r); } };

// 14. Command (命令)
struct Command { virtual ~Command() = default; virtual std::string execute() const = 0; };
struct Light { std::string on() const { return "灯:开"; } std::string off() const { return "灯:关"; } };
struct LightOnCommand : Command { const Light& l; explicit LightOnCommand(const Light& lt) : l(lt) {} std::string execute() const override { return l.on(); } };

// 15. Iterator — 使用 STL
template<typename T> using Collection = std::vector<T>;  // STL 自带迭代器

// 16. Mediator (中介者)
struct ChatMediator { virtual ~ChatMediator() = default; virtual void send(const std::string& msg, const std::string& sender) = 0; };
struct ChatRoom : ChatMediator {
    std::unordered_map<std::string, std::vector<std::string>> inbox;
    void add(const std::string& u) { inbox[u] = {}; }
    void send(const std::string& msg, const std::string& sender) override {
        for (auto& [name, msgs] : inbox) if (name != sender) msgs.push_back(sender + ":" + msg);
    }
};

// 17. Memento (备忘录)
class EditorMemento { std::string c; friend class TextEditor; explicit EditorMemento(std::string s) : c(std::move(s)) {} };
class TextEditor {
    std::string c;
public:
    void type(const std::string& w) { c += w; }
    EditorMemento save() const { return EditorMemento(c); }
    void restore(const EditorMemento& m) { c = m.c; }
};

// 18. Observer (观察者)
struct Observer { virtual ~Observer() = default; virtual void update(const std::string& msg) = 0; };
struct Subject3 {
    std::vector<Observer*> obs;
    void attach(Observer* o) { obs.push_back(o); }
    void notify(const std::string& msg) { for (auto* o : obs) o->update(msg); }
};
struct EmailObserver : Observer {
    std::string email;
    explicit EmailObserver(std::string e) : email(std::move(e)) {}
    void update(const std::string& msg) override { std::cout << "[" << email << "] " << msg << "\n"; }
};

// 19. State (状态)
struct State2 { virtual ~State2() = default; virtual std::string handle() = 0; };
struct NewState : State2 { std::string handle() override { return "新建->已分配"; } };
struct TicketContext {
    std::unique_ptr<State2> state;
    void setState(std::unique_ptr<State2> s) { state = std::move(s); }
    std::string request() { return state->handle(); }
};

// 20. Strategy (策略)
struct SortStrategy { virtual ~SortStrategy() = default; virtual std::vector<int> sort(std::vector<int> d) const = 0; };
struct BubbleSort : SortStrategy {
    std::vector<int> sort(std::vector<int> d) const override {
        for (size_t i = 0; i < d.size(); ++i)
            for (size_t j = 0; j < d.size() - i - 1; ++j)
                if (d[j] > d[j+1]) std::swap(d[j], d[j+1]);
        return d;
    }
};

// 21. Template Method (模板方法)
struct DataProcessor {
    virtual ~DataProcessor() = default;
    std::string process() const { return save(transform(readData())); }
    virtual std::string readData() const = 0;
    virtual std::string transform(std::string d) const = 0;
    virtual std::string save(const std::string& d) const { return "保存:" + d; }
};
struct CSVProcessor : DataProcessor {
    std::string readData() const override { return "name,age"; }
    std::string transform(std::string d) const override { std::transform(d.begin(), d.end(), d.begin(), ::toupper); return d; }
};

// 22. Visitor (访问者)
struct Visitor;
struct Element { virtual ~Element() = default; virtual std::string accept(Visitor& v) const = 0; };
struct Book : Element { double price; std::string accept(Visitor& v) const override; };
struct Fruit : Element { double price, weight; std::string accept(Visitor& v) const override; };
struct Visitor {
    virtual std::string visitBook(const Book& b) { return "书:" + std::to_string(b.price); }
    virtual std::string visitFruit(const Fruit& f) { return "果:" + std::to_string(f.price * f.weight); }
};
inline std::string Book::accept(Visitor& v) const { return v.visitBook(*this); }
inline std::string Fruit::accept(Visitor& v) const { return v.visitFruit(*this); }

// 23. Interpreter (解释器)
struct Expression { virtual ~Expression() = default; virtual int interpret(const std::unordered_map<std::string,int>& c) const = 0; };
struct Number : Expression { int v; explicit Number(int n) : v(n) {} int interpret(const auto&) const override { return v; } };
struct Add : Expression {
    std::unique_ptr<Expression> l, r;
    Add(std::unique_ptr<Expression> a, std::unique_ptr<Expression> b) : l(std::move(a)), r(std::move(b)) {}
    int interpret(const auto& c) const override { return l->interpret(c) + r->interpret(c); }
};

// ============================
//  SOLID 原则
// ============================
struct DBInterface { virtual ~DBInterface() = default; virtual std::string query(const std::string& sql) const = 0; };
struct MySQL : DBInterface { std::string query(const std::string& sql) const override { return "MySQL:" + sql; } };
struct Postgres : DBInterface { std::string query(const std::string& sql) const override { return "PG:" + sql; } };

#endif // DESIGN_PATTERNS_HPP
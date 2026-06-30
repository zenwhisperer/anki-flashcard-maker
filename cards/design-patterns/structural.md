---
deck: 设计模式
category: 结构型
---

## Q: 适配器模式 (Adapter) 的核心思想？
**A:**
<b>将一个类的接口转换成客户端期望的另一个接口，使原本不兼容的类可以一起工作。</b>
<br><br>
<b>真实类比：</b>电源适配器（中国 220V 插头 → 美国 110V 插座）。
<br><br>
<b>C++ 实现：</b>
<code>// 旧接口
class OldPrinter {
public:
    std::string printText(const std::string& text) const {
        return "旧打印机: " + text;
    }
};

// 新系统期望的接口
class NewPrinterInterface {
public:
    virtual ~NewPrinterInterface() = default;
    virtual std::string printMessage(const std::string& msg) const = 0;
};

// 适配器：包装旧打印机，适配新接口
class PrinterAdapter : public NewPrinterInterface {
    const OldPrinter& printer_;
public:
    explicit PrinterAdapter(const OldPrinter& p) : printer_(p) {}
    std::string printMessage(const std::string& msg) const override {
        return printer_.printText(msg);
    }
};

// 新代码只依赖接口
void client(const NewPrinterInterface& printer) {
    printer.printMessage("Hello");
}</code>

## Q: 桥接模式 (Bridge) 与适配器模式有什么区别？
**A:**
<b>桥接：</b>将抽象与实现分离，使两者可独立变化（设计前期使用，<b>拆分</b>两个维度的变化）。<br>
<b>适配器：</b>让不兼容的接口协同工作（设计后期使用，<b>补救</b>接口不匹配）。
<br><br>
<b>桥接示例：</b>Shape（圆形/方形）× Renderer（矢量/栅格）→ 各自独立扩展。
<code>// 实现者接口
class Renderer {
public:
    virtual ~Renderer() = default;
    virtual std::string renderCircle(double radius) const = 0;
};

class VectorRenderer : public Renderer {
public:
    std::string renderCircle(double r) const override {
        return "矢量渲染: 半径=" + std::to_string(r);
    }
};

// 抽象
class Shape {
protected:
    const Renderer& renderer_;
public:
    explicit Shape(const Renderer& r) : renderer_(r) {}
    virtual std::string draw() const = 0;
};

class Circle : public Shape {
    double radius_;
public:
    Circle(const Renderer& r, double rad) : Shape(r), radius_(rad) {}
    std::string draw() const override {
        return renderer_.renderCircle(radius_);
    }
};</code>

## Q: 桥接模式 (Bridge) 的核心思想？
**A:**
<b>将抽象部分与实现部分分离，使它们都可以独立地变化。</b>
<br><br>
<b>使用桥接的关键标志：</b>一个类在两个独立维度上扩展（如 Shape × Renderer），用组合代替多层继承。
<br><br>
<b>一句话：</b>把 m×n 的类爆炸变成 m + n。

## Q: 组合模式 (Composite) 的核心思想？
**A:**
<b>将对象组合成树形结构以表示「部分-整体」的层次结构，使客户端对单个对象和组合对象的使用具有一致性。</b>
<br><br>
<b>适用场景：</b>文件系统（文件夹/文件）、UI 组件树（Panel/Button）、组织架构。
<br><br>
<b>C++ 实现：</b>
<code>class Component {
public:
    virtual ~Component() = default;
    virtual std::string operation() const = 0;
};

class Leaf : public Component {
    std::string name_;
public:
    explicit Leaf(std::string n) : name_(std::move(n)) {}
    std::string operation() const override { return "Leaf(" + name_ + ")"; }
};

class Composite : public Component {
    std::string name_;
    std::vector<std::unique_ptr<Component>> children_;
public:
    explicit Composite(std::string n) : name_(std::move(n)) {}
    void add(std::unique_ptr<Component> c) { children_.push_back(std::move(c)); }
    std::string operation() const override {
        std::string result = "Composite(" + name_ + ") -> [";
        for (auto& c : children_) result += c->operation() + ", ";
        return result + "]";
    }
};</code>

## Q: 装饰器模式 (Decorator) 解决了什么问题？
**A:**
<b>动态地给对象添加额外的职责，比继承更灵活。</b>
<br><br>
<b>典型场景：</b>咖啡 + 牛奶 + 糖（层层叠加），Java I/O 流（BufferedInputStream 包装 FileInputStream）。
<br><br>
<b>C++ 实现：</b>
<code>class Coffee {
public:
    virtual ~Coffee() = default;
    virtual double cost() const = 0;
    virtual std::string desc() const = 0;
};

class SimpleCoffee : public Coffee {
public:
    double cost() const override { return 5.0; }
    std::string desc() const override { return "纯咖啡"; }
};

class MilkDecorator : public Coffee {
    const Coffee& coffee_;
public:
    explicit MilkDecorator(const Coffee& c) : coffee_(c) {}
    double cost() const override { return coffee_.cost() + 1.5; }
    std::string desc() const override { return coffee_.desc() + " + 牛奶"; }
};

// 动态叠加
SimpleCoffee base;
MilkDecorator milk(base);
milk.cost();  // 6.5
milk.desc();  // "纯咖啡 + 牛奶"</code>

## Q: 外观模式 (Facade) 的核心思想？
**A:**
<b>为子系统中的一组接口提供一个统一的高层接口，使子系统更容易使用。</b>
<br><br>
<b>真实类比：</b>电脑开机按钮（一键启动 CPU、内存、硬盘等子系统）。
<br><br>
<b>C++ 实现：</b>
<code>class CPU {
public:
    std::string freeze() const { return "CPU: 冻结"; }
    std::string execute() const { return "CPU: 执行"; }
};

class Memory {
public:
    std::string load(const std::string& data) const {
        return "Memory: 加载 " + data;
    }
};

// 外观类：对外提供简单接口
class ComputerFacade {
    CPU cpu_;
    Memory memory_;
public:
    std::string start() const {
        return cpu_.freeze() + " | " +
               memory_.load("BOOT") + " | " +
               cpu_.execute();
    }
};</code>

## Q: 享元模式 (Flyweight) 解决了什么问题？
**A:**
<b>运用共享技术有效地支持大量细粒度的对象，减少内存占用。</b>
<br><br>
<b>核心：</b>将对象状态分为「内部状态」（可共享，不变）和「外部状态」（不可共享，由客户端传入）。
<br><br>
<b>真实类比：</b>游戏中的树木——只需 3 种树类型对象，通过坐标渲染 10000 棵树。
<br><br>
<code>class TreeType {  // 享元（共享）
    std::string name_, color_;
public:
    TreeType(std::string n, std::string c) : name_(std::move(n)), color_(std::move(c)) {}
    std::string draw(int x, int y) const {
        return "(" + std::to_string(x) + "," + std::to_string(y) + ") " + color_ + " " + name_;
    }
};

class TreeFactory {
    static std::unordered_map<std::string, TreeType> types_;
public:
    static const TreeType& getTreeType(const std::string& name, const std::string& color) {
        auto key = name + "_" + color;
        if (!types_.count(key))
            types_.emplace(key, TreeType(name, color));
        return types_.at(key);
    }
};</code>

## Q: 代理模式 (Proxy) 与装饰器模式的区别？
**A:**
<b>代理 (Proxy)：</b>控制对对象的访问（权限检查、延迟加载、日志记录）。代理和被代理对象实现同一个接口。<br>
<b>装饰器 (Decorator)：</b>增强对象的功能，不改变接口，可以多层嵌套。
<br><br>
<b>代理的三种类型：</b><br>
1. <b>远程代理</b>：隐藏对象在不同地址空间（RPC）<br>
2. <b>虚拟代理</b>：延迟创建开销大的对象（如大图缩略图）<br>
3. <b>保护代理</b>：基于权限的访问控制
<br><br>
<code>class Subject {
public:
    virtual ~Subject() = default;
    virtual std::string request() const = 0;
};

class RealSubject : public Subject {
public:
    std::string request() const override { return "真实处理"; }
};

class Proxy : public Subject {
    std::unique_ptr<RealSubject> real_;
    bool checkAccess() const { return true; }
public:
    std::string request() const override {
        if (checkAccess()) {
            auto r = std::make_unique<RealSubject>();
            return "日志 -> " + r->request();
        }
        return "拒绝访问";
    }
};</code>
---
deck: 设计模式
category: 创建型
---

## Q: 单例模式 (Singleton) 的核心思想？
**A:**
<b>确保一个类只有一个实例，并提供全局访问点。</b>
<br><br>
<b>适用场景：</b>数据库连接池、配置管理器、日志器。
<br><br>
<b>C++ 实现：</b>
<code>class Singleton {
private:
    static Singleton* instance_;
    Singleton() = default;

public:
    static Singleton* getInstance() {
        if (instance_ == nullptr) {
            instance_ = new Singleton();
        }
        return instance_;
    }

    // 禁止拷贝
    Singleton(const Singleton&) = delete;
    Singleton& operator=(const Singleton&) = delete;
};

Singleton* Singleton::instance_ = nullptr;</code>

## Q: 单例模式有哪些实现方式？线程安全如何保证？
**A:**
<b>C++ 中常见的 3 种实现：</b><br>
1. <b>懒汉式</b>（静态局部变量，C++11 线程安全）<br>
2. <b>饿汉式</b>（静态成员变量直接初始化）<br>
3. <b>双重检查锁定</b>（DCL + volatile/mutex）
<br><br>
<b>C++11 最优方案：</b>Meyer's Singleton（静态局部变量保证线程安全）：
<code>class Singleton {
public:
    static Singleton& getInstance() {
        static Singleton instance;  // C++11 保证线程安全
        return instance;
    }
private:
    Singleton() = default;
    Singleton(const Singleton&) = delete;
    Singleton& operator=(const Singleton&) = delete;
};</code>

## Q: 工厂方法模式 (Factory Method) 的核心思想？
**A:**
<b>定义一个创建对象的接口，但由子类决定实例化哪个类。将对象的创建延迟到子类。</b>
<br><br>
<b>适用场景：</b>当一个类不知道它所需对象的类型时；当子类需要扩展时。
<br><br>
<b>C++ 实现：</b>
<code>// 产品接口
class Transport {
public:
    virtual ~Transport() = default;
    virtual std::string deliver() const = 0;
};

class Truck : public Transport {
public:
    std::string deliver() const override { return "陆路运输"; }
};

class Ship : public Transport {
public:
    std::string deliver() const override { return "海运运输"; }
};

// 工厂接口
class Logistics {
public:
    virtual ~Logistics() = default;
    virtual std::unique_ptr<Transport> createTransport() const = 0;

    std::string planDelivery() const {
        auto t = createTransport();
        return t->deliver();
    }
};

class RoadLogistics : public Logistics {
public:
    std::unique_ptr<Transport> createTransport() const override {
        return std::make_unique<Truck>();
    }
};</code>

## Q: 抽象工厂模式 (Abstract Factory) 与工厂方法的区别？
**A:**
<b>抽象工厂：创建一系列相关对象家族（多个产品等级结构）。</b><br>
<b>工厂方法：创建一个产品。</b>
<br><br>
<b>类比：</b>工厂方法 = 一个物流公司只生产一种交通工具<br>
抽象工厂 = 一个 GUI 工厂同时生产 Button + Checkbox + Scrollbar
<br><br>
<b>C++ 实现：</b>
<code>class Button {
public:
    virtual ~Button() = default;
    virtual std::string paint() const = 0;
};

class WinButton : public Button {
public:
    std::string paint() const override { return "Windows 风格按钮"; }
};

class MacButton : public Button {
public:
    std::string paint() const override { return "macOS 风格按钮"; }
};

class GUIFactory {
public:
    virtual ~GUIFactory() = default;
    virtual std::unique_ptr<Button> createButton() const = 0;
};

class WinFactory : public GUIFactory {
public:
    std::unique_ptr<Button> createButton() const override {
        return std::make_unique<WinButton>();
    }
};

// 切换工厂即可换整套 UI 风格
auto factory = std::make_unique<WinFactory>();
auto button = factory->createButton();</code>

## Q: 抽象工厂模式 (Abstract Factory) 的核心思想？
**A:**
<b>提供一个接口，用于创建一系列相关或相互依赖的对象，无需指定它们具体的类。</b>
<br><br>
<b>结构：</b>AbstractFactory → ConcreteFactory1/ConcreteFactory2 → 一组 AbstractProduct → ConcreteProduct
<br><br>
<b>真实类比：</b>跨平台 UI 组件库——切换工厂即可从 Windows 风格切换到 macOS 风格。

## Q: 建造者模式 (Builder) 解决了什么问题？
**A:**
<b>将一个复杂对象的构建与其表示分离，使同样的构建过程可以创建不同的表示。</b>
<br><br>
<b>适用场景：</b>参数多且可选的对象（如 Pizza、HTTP Request、SQL 查询）<br>
<b>优点：</b>链式调用 `.setA().setB().build()`，可读性高，避免参数过多。
<br><br>
<b>C++ 实现：</b>
<code>class Pizza {
public:
    std::string size;
    bool cheese = false;
    bool pepperoni = false;
    std::string desc() const {
        return size + ", cheese=" + std::to_string(cheese);
    }
};

class PizzaBuilder {
    Pizza pizza_;
public:
    PizzaBuilder& setSize(const std::string& s) { pizza_.size = s; return *this; }
    PizzaBuilder& addCheese() { pizza_.cheese = true; return *this; }
    PizzaBuilder& addPepperoni() { pizza_.pepperoni = true; return *this; }
    Pizza build() const { return pizza_; }
};

// 使用
auto pizza = PizzaBuilder()
    .setSize("大")
    .addCheese()
    .addPepperoni()
    .build();</code>

## Q: 原型模式 (Prototype) 的核心思想？
**A:**
<b>用原型实例指定创建对象的种类，通过拷贝（克隆）创建新对象。</b>
<br><br>
<b>适用场景：</b>对象创建成本高（如需要数据库查询或复杂计算），直接克隆已有对象更高效。
<br><br>
<b>C++ 实现：</b>
<code>class Shape {
public:
    virtual ~Shape() = default;
    virtual std::unique_ptr<Shape> clone() const = 0;
    virtual std::string type() const = 0;
};

class Circle : public Shape {
    int radius_;
public:
    explicit Circle(int r) : radius_(r) {}
    std::unique_ptr<Shape> clone() const override {
        return std::make_unique<Circle>(*this);
    }
    std::string type() const override {
        return "Circle(radius=" + std::to_string(radius_) + ")";
    }
};

// 使用
auto original = std::make_unique<Circle>(5);
auto copied = original->clone();  // 深拷贝</code>
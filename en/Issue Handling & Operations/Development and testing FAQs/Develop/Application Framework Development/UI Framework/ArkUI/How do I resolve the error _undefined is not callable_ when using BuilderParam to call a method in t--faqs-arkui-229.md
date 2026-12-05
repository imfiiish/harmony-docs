---
title: "How do I resolve the error 'undefined is not callable' when using BuilderParam to call a method in the parent component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-229
fileName: faqs-arkui-229
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# How do I resolve the error "undefined is not callable" when using BuilderParam to call a method in the parent component?

**Symptom**

In the child component **Child**, there is an @BuilderParam decorated parameter. If the builder function from the parent component is passed into the child component and a method in the parent component is called within the builder function, the "Error message: undefined is not callable" message is displayed.

The code where the exception occurs is as follows:

```
@Component
struct Child {
  @Builder
  FunABuilder0() {};

  @BuilderParam aBuilder0: () => void = this.FunABuilder0;

  build() {
    Column() {
      this.aBuilder0()
    }
  }
}

@Entry
@Component
struct Parent {
  @Builder
  componentBuilder() {
    Text('Parent builder')
      .onClick(() => {
        this.test1();
      })
  }

  test1(): void {
    console.info('test1');
  }

  build() {
    Column() {
      Child({ aBuilder0: this.componentBuilder })
    }
  }
}
```

**Solution**

In JavaScript, it is important to pay attention to the context in which **this** is used. In the preceding code, with the builder method declared in the child component, **this** refers to the parent component. When you pass @Builder **componentBuilder()** (a method from the parent component) to the child component through @BuilderParam, this inside the child component (**Child**) now refers to **Child**, not the parent. Therefore, when you try to **call test()** from the parent, **Child** does not have a **test1()** method, leading to a JavaScript crash.

To resolve this issue, the parent component should pass a function that encapsulates the call to **this** when declaring the child component. Change the code as follows:

```
Child({
  aBuilder0: () => {
    this.componentBuilder()
  }
})
```

**Reference**

[@BuilderParam Decorator: Referencing the @Builder Function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builderparam)

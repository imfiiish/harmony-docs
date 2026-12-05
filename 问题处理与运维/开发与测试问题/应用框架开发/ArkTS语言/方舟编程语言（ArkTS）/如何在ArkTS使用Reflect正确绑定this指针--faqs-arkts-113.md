---
title: "如何在ArkTS使用Reflect正确绑定this指针"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-113
fileName: faqs-arkts-113
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:37"
---
# 如何在ArkTS使用Reflect正确绑定this指针

参考以下示例代码，注意只有对象的get/set方法才能绑定this指针。

```
class ReflectClass {
  private a = 'a';

  get getA() {
    return () => {
      return this.a;
    };
  }

  set setA(a: string) {
    this.a = a;
  }
}

function testInvoke() {
  const reflectClass = new ReflectClass();
  const fn: Function = Reflect.get(reflectClass, 'getA', reflectClass);
  console.info(fn());
}

@Entry
@Component
struct ReflectBoundThis {
  aboutToAppear(): void {
    testInvoke();
  }

  build() {
  }
}
```

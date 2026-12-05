---
title: "ArkTS是否支持Partial类型"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-174
fileName: faqs-arkts-174
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:52"
---
# ArkTS是否支持Partial类型

#### 问题现象

ArkTS是否支持Partial类型，如何使用？

#### 背景知识

Partial是TypeScript（简称TS）一个内置的泛型工具类型，作用是将目标类型的所有属性变为可选属性，即给每个属性添加?修饰符。

ArkTS是HarmonyOS应用的默认开发语言，在TS生态基础上做了扩展，是兼容TS/JavaScript（简称JS）生态的，因此也支持Partial。

HarmonyOS系统对TS/JS支持的详细情况见[兼容TS/JS的约束](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/arkts-migration-background#方舟运行时兼容tsjs)。

#### 解决方案

假设声明了一个表示用户信息的接口User：

```
interface User {
  name: string;
  age: number;
  email: string;
}
```

在默认情况下，User类型的变量必须包含name、age、email三个属性，缺一不可，否则编辑器就会出现"Property 'xxx' is missing in type..."的报错提示。而使用Partial后，得到的新类型中的所有属性都会变为可选，此时PartialUser类型的变量可以只包含部分属性，甚至为空：

```
type PartialUser = Partial<User>;
let pUser: PartialUser = {
  name: 'Alice'
};
```

完整示例参考如下：

```
interface User {
  name: string;
  age: number;
  email: string;
}

@Entry
@Component
struct PartialDemo {
  build() {
    Column() {
      Button('Partial类型')
        .onClick(() => {
          type PartialUser = Partial<User>;
          let pUser: PartialUser = {
            name: 'Alice'
          };
        });
    }
    .justifyContent(FlexAlign.Center)
    .height('100%')
    .width('100%');
  }
}
```

---
title: "@Observed：嵌套类对象属性变化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-state-management-observed
fileName: ts-state-management-observed
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 状态管理与渲染控制 > 状态管理V1装饰器"
updated: "2026-11-30 07:23:49"
---
# @Observed：嵌套类对象属性变化

@Observed是类装饰器，用于[状态管理V1](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-state-management-overview#状态管理v1)中，观察嵌套类对象的属性变化。

开发指南参考：[@Observed装饰器和@ObjectLink装饰器：嵌套类对象属性变化](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-observed-and-objectlink)。

从API version 7开始，支持该装饰器。

#### @Observed

const Observed: ClassDecorator

**卡片能力：** 从API version 9开始，该接口支持在ArkTS卡片中使用。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**示例：**

```
// 使用@Observed类装饰器，使Info类的属性变化可被ArkUI框架观察
@Observed
class Info {
  name: string;
  constructor(name: string) {
    this.name = name;
  }
}

@Entry
@Component
struct Index {
  @State info: Info = new Info('Tom');
  build() {
    Column() {
      Text(`name: ${this.info.name}`)
    }
  }
}
```

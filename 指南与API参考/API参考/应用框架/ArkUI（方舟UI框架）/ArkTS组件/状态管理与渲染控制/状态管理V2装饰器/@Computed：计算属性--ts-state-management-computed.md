---
title: "@Computed：计算属性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-state-management-computed
fileName: ts-state-management-computed
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 状态管理与渲染控制 > 状态管理V2装饰器"
updated: "2026-11-30 07:22:49"
---
# @Computed：计算属性

@Computed为方法装饰器，用于[状态管理V2](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-state-management-overview#状态管理v2)中，装饰getter方法，使其变为计算属性，其返回值会被缓存，仅当依赖的源数据发生变化时才重新计算，减少重复计算带来的开销。

开发指南参考：[@Computed装饰器：计算属性](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-computed)。

从API version 12开始，支持该装饰器。

#### @Computed

const Computed: MethodDecorator

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API version 12开始，该接口支持在元服务中使用。

**卡片能力：** 从API version 23开始，该接口支持在ArkTS卡片中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**示例：**

```
@Entry
@ComponentV2
struct Index {
  @Local firstName: string = 'Hua';
  @Local lastName: string = 'Li';

  // 声明Computed getter函数，避免重复计算
  @Computed
  get fullName() {
    return this.firstName + ' ' + this.lastName;
  }

  build() {
    Column() {
      Text(`${this.fullName}`)
    }
  }
}
```

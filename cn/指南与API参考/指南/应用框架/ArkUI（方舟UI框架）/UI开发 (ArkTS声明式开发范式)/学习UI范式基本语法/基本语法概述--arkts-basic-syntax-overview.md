---
title: "基本语法概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-basic-syntax-overview
fileName: arkts-basic-syntax-overview
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (ArkTS声明式开发范式) > 学习UI范式基本语法"
updated: "2026-11-30 07:10:17"
---
# 基本语法概述

在初步了解ArkTS语言后，本指南将以具体的示例来说明ArkTS的基本组成。

如下图所示，点击“按钮”时，文本内容从“Hello World”变为“Hello ArkUI”。

**图1** 示例效果图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/J_KfkXI8TryqH40fVWzP8A/zh-cn_image_0000002826510815.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121140Z&HW-CC-Expire=31536000000&HW-CC-Sign=78A85497EE07B49A086A07D1437143DDF6E47B4C8E18BC3114C8FFC708CE570B)

本示例中，ArkTS的基本组成如下所示。

**图2** ArkTS的基本组成

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/dlomOemsQjaXh3sXsWocyA/zh-cn_image_0000002798150818.png?HW-CC-KV=V1&HW-CC-Date=20261205T121140Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD1FCBE2AA5855A054B0F876D5A446BCCBC239B80F3EFDBDE820FE3616276B6B)

自定义变量不能与基础通用属性/事件名重复。

- [UI装饰器](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-decorator-overview)： 用于装饰类、结构、方法以及变量，并赋予其特殊的含义。如上述示例中@Entry、@Component和@State都是装饰器，[@Component](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-create-custom-components#component)表示自定义组件，[@Entry](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-create-custom-components#entry)表示该自定义组件为入口组件，[@State](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-state)表示组件中的状态变量，状态变量变化会触发UI刷新。
- [UI描述](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-declarative-ui-description)：以声明式的方式来描述UI的结构，例如build()方法中的代码块。
- [自定义组件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-create-custom-components)：可复用的UI单元，可组合其他组件，如上述被@Component装饰的struct Hello。
- 系统组件：ArkUI框架中默认内置的基础和容器组件，可以直接调用，例如示例中的Column、Text、Divider、Button。
- [属性方法](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-component-general-attributes)：组件可以通过链式调用配置多项属性，如fontSize()、width()、height()、backgroundColor()等。
- [事件方法](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-component-general-events)：组件可以通过链式调用设置多个事件的响应逻辑，如跟随在Button后面的onClick()。

除此之外，ArkTS扩展了多种语法范式来使开发更加便捷：

- [@Builder](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-builder)/[@BuilderParam](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-builderparam)：特殊的封装UI描述的方法，细粒度的封装和复用UI描述。
- [@Extend](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-extend)/[@Styles](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-style)：扩展系统组件和封装属性样式，更灵活地组合系统组件。
- [stateStyles](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-statestyles)：多态样式，可以依据组件的内部状态的不同，设置不同样式。

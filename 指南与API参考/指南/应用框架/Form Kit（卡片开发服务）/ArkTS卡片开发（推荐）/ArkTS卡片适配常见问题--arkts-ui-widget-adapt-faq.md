---
title: "ArkTS卡片适配常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-adapt-faq
fileName: arkts-ui-widget-adapt-faq
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Form Kit（卡片开发服务） > ArkTS卡片开发（推荐）"
updated: "2026-11-30 07:10:13"
---
# ArkTS卡片适配常见问题

#### ArkTS卡片使用V2装饰器进行状态管理

ArkTS卡片开发支持V2装饰器语法(如[@ObservedV2](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-observedv2-and-trace)、[@ComponentV2](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-create-custom-components#componentv2))，建议开发者使用V2装饰器替代V1语法进行状态管理，以获得更优的组件渲染性能和状态同步能力。

完整的语法差异对比、迁移步骤及示例代码，请参见官方文档： [V1->V2迁移指导概述](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-v1-v2-migration)。

#### 如何定位ArkTS卡片白屏问题？

ArkTS卡片白屏问题定位请参考[服务卡片显示问题定位指导](https://developer.huawei.com/consumer/cn/forum/topic/0202182083369423556)

#### ArkTS卡片适配深色模式

当前系统存在深浅色两种显示模式，为了给用户更好的使用体验，保障卡片与页面视觉体验一致性，ArkTS卡片支持适配深浅色模式，具体请参考[应用深浅色适配](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-dark-light-color-adaptation)。

#### 导入particleAbility、audio、camera、media、backgroundTaskManager模块导致应用崩溃问题

#### 问题现象

导入particleAbility、audio、camera、media、backgroundTaskManager后应用崩溃，FaultLog指向相关调用行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/6QB03HNTSj-AlZc_Qa0Wrw/zh-cn_image_0000002826631867.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B4EB521BD937FBBD4CDF7D2ADCB55AAA1C407B22768646F17C14353942D09BA)

报错对应的代码行如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/IPFzOeAXTb-O72NyVuEmdQ/zh-cn_image_0000002826511925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=9498083401DAF57D692C3D76DD73A89C56FC4A988CEB07C08C06EB07651EE0A4)

#### 原因

ArkTS卡片的FormExtensionAbility不支持加载上述模块，参考[@ohos.app.form.FormExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-form-formextensionability)。强行加载得到的对象是undefined，使用时就会产生JS crash。

#### 解决措施

检查 FormExtensionAbility 的导入链，将涉及上述模块的文件与 ArkTS 卡片使用的文件拆分，避免被 FormExtensionAbility 加载。

---
title: "Class (MediaQuery)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-mediaquery
fileName: arkts-apis-uicontext-mediaquery
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS API > UI界面 > @ohos.arkui.UIContext (UIContext)"
updated: "2026-11-30 07:24:08"
---
# Class (MediaQuery)

提供根据不同媒体类型定义不同的样式。

- 本模块首批接口从API version 10开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
- 本Class首批接口从API version 10开始支持。
- 以下API需先使用UIContext中的[getMediaQuery()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmediaquery)方法获取到MediaQuery对象，再通过该对象调用对应方法。

#### matchMediaSync

matchMediaSync(condition: string): mediaQuery.MediaQueryListener

设置媒体查询的查询条件，并返回对应的监听句柄。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**模型约束：** 此接口仅可在Stage模型下使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| condition | string | 是 | 媒体查询的匹配条件，具体可参考[媒体查询语法规则](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-media-query#语法规则)。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [mediaQuery.MediaQueryListener](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-mediaquery#mediaquerylistener) | 媒体事件监听句柄，用于注册和去注册监听回调。 |

**示例：**

完整示例请参考[mediaquery示例](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-mediaquery#示例)。

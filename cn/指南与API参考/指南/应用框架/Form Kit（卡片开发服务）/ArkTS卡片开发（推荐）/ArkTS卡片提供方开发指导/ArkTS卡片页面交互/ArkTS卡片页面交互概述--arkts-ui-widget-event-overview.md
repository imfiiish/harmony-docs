---
title: "ArkTS卡片页面交互概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-event-overview
fileName: arkts-ui-widget-event-overview
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Form Kit（卡片开发服务） > ArkTS卡片开发（推荐） > ArkTS卡片提供方开发指导 > ArkTS卡片页面交互"
updated: "2026-11-30 07:12:09"
---
# ArkTS卡片页面交互概述

ArkTS卡片提供页面交互能力，包括卡片与卡片提供方（例如：应用）的页面跳转、卡片拉起卡片提供方进程、卡片与卡片提供方的消息传递。其中[动态卡片](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-form-overview#动态卡片)可以使用[postCardAction](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-postcardaction#postcardaction-1)接口、[静态卡片](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-form-overview#静态卡片)使用[FormLink](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-formlink)实现页面交互功能。并且postCardAction和FormLink，均支持router、message和call三种类型的事件，具体使用场景如下：

- router事件：可以使用router事件跳转到指定UIAbility，以完成点击卡片跳转至应用内页面的功能。对于非系统应用仅支持跳转到自己应用内的UIAbility。
- call事件：可以使用call事件拉起指定UIAbility到后台，再通过UIAbility申请对应后台长时任务完成音乐播放等功能。
- message事件：可以使用message拉起FormExtensionAbility，通过onFormEvent接口回调通知，以完成点击卡片控件后传递消息给应用的功能。

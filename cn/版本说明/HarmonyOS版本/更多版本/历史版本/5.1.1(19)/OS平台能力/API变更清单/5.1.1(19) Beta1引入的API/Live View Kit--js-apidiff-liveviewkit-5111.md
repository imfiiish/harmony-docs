---
title: "Live View Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-liveviewkit-5111
fileName: js-apidiff-liveviewkit-5111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.1(19) > OS平台能力 > API变更清单 > 5.1.1(19) Beta1引入的API"
updated: "2026-11-30 09:44:38"
---
# Live View Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：liveViewManager； API声明：export interface ServiceButton 差异内容：export interface ServiceButton | api/@hms.core.liveview.liveViewManager.d.ts |
| 新增API | NA | 类名：ServiceButton； API声明：name?: string; 差异内容：name?: string; | api/@hms.core.liveview.liveViewManager.d.ts |
| 新增API | NA | 类名：ServiceButton； API声明：clickAction?: WantAgent; 差异内容：clickAction?: WantAgent; | api/@hms.core.liveview.liveViewManager.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：LayoutData； API声明：isServiceButtonsDisplayed?: boolean; 差异内容：isServiceButtonsDisplayed?: boolean; | api/@hms.core.liveview.liveViewManager.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：LayoutData； API声明：serviceButtons?: Array<ServiceButton>; 差异内容：serviceButtons?: Array<ServiceButton>; | api/@hms.core.liveview.liveViewManager.d.ts |

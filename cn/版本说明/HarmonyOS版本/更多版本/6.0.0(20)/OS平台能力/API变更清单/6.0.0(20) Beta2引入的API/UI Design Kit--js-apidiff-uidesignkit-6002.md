---
title: "UI Design Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-uidesignkit-6002
fileName: js-apidiff-uidesignkit-6002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta2引入的API"
updated: "2026-11-30 09:44:21"
---
# UI Design Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 函数变更 | 类名：HdsTabsController； API声明：bindScroller(value: number, scroller: Scroller): void; 差异内容：NA | 类名：HdsTabsController； API声明：bindScroller(value: number, scroller: Scroller, parentScroller?: Scroller): void; 差异内容：parentScroller?: Scroller | api/@hms.hds.hdsBaseComponent.d.ets |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：HdsTabsAttribute； API声明：onTabBarClick(event: Callback<number>): HdsTabsAttribute; 差异内容：onTabBarClick(event: Callback<number>): HdsTabsAttribute; | api/@hms.hds.hdsBaseComponent.d.ets |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：SnackBarStyleOptions； API声明：pressBackCallback?: Callback<void>; 差异内容：pressBackCallback?: Callback<void>; | api/@hms.hds.HdsSnackBar.d.ets |

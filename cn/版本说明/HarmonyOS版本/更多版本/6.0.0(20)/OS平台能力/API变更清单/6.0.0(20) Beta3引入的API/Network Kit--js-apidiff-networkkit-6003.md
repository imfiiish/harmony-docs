---
title: "Network Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-networkkit-6003
fileName: js-apidiff-networkkit-6003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta3引入的API"
updated: "2026-11-30 09:44:21"
---
# Network Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：LocalSocketServer； API声明：close(): Promise<void>; 差异内容：close(): Promise<void>; | api/@ohos.net.socket.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：TCPSocketServer； API声明：close(): Promise<void>; 差异内容：close(): Promise<void>; | api/@ohos.net.socket.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：TLSSocketServer； API声明：close(): Promise<void>; 差异内容：close(): Promise<void>; | api/@ohos.net.socket.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：RouteInfo； API声明：isExcludedRoute?: boolean; 差异内容：isExcludedRoute?: boolean; | api/@ohos.net.connection.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：HttpRequestOptions； API声明：caData?: string; 差异内容：caData?: string; | api/@ohos.net.http.d.ts |

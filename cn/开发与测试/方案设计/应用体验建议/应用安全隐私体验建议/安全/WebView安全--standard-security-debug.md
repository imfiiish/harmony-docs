---
title: "WebView安全"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/standard-security-debug
fileName: standard-security-debug
lang: cn
section: "开发与测试 > 方案设计 > 应用体验建议 > 应用安全隐私体验建议 > 安全"
updated: "2026-11-27 03:12:01"
---
# WebView安全

|  |  |
| --- | --- |
| 描述 | 不加载不安全的URL或页面。 |
| 类型 | 建议 |
| 适用设备 | 手机，平板，PC/2in1，智慧屏，车机，智能穿戴 |
| 应用形态适用性 | 鸿蒙应用，鸿蒙元服务 |
| 说明 | 实现方案参考[最佳实践](https://developer.huawei.com/consumer/cn/doc/doccenter-app-security/bpta-harmony-application-security#section1113104054110) |

|  |  |
| --- | --- |
| 描述 | 不能将mixedMode属性配置成All。 |
| 类型 | 建议 |
| 适用设备 | 手机，平板，PC/2in1，智慧屏，车机，智能穿戴 |
| 应用形态适用性 | 鸿蒙应用，鸿蒙元服务 |
| 说明 | 实现方案参考[最佳实践](https://developer.huawei.com/consumer/cn/doc/doccenter-app-security/bpta-harmony-application-security#section4947114114317) |

|  |  |
| --- | --- |
| 描述 | 在加载webview页面时不得在SSL校验出错时继续加载页面。 |
| 类型 | 规则 |
| 适用设备 | 手机，平板，PC/2in1，智慧屏，车机，智能穿戴 |
| 应用形态适用性 | 鸿蒙应用，鸿蒙元服务 |
| 说明 | 实现方案参考[最佳实践](https://developer.huawei.com/consumer/cn/doc/doccenter-app-security/bpta-harmony-application-security#section1256314434316) |

|  |  |
| --- | --- |
| 描述 | 未经用户同意不得在WebView页面返回位置信息。 |
| 类型 | 规则 |
| 适用设备 | 手机，平板，PC/2in1，智慧屏，车机，智能穿戴 |
| 应用形态适用性 | 鸿蒙应用，鸿蒙元服务 |
| 说明 | 实现方案参考[最佳实践](https://developer.huawei.com/consumer/cn/doc/doccenter-app-security/bpta-harmony-application-security#section12671987440) |

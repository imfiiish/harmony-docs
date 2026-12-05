---
title: "元服务信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-service-info
fileName: apis-service-info
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > API > 基础"
updated: "2026-11-27 06:56:08"
---
# 元服务信息

#### has.getServiceInfoSync

has.getServiceInfoSync()

使用同步方式获取元服务信息。

**起始版本：** 1.0.9

**返回值：**

返回元服务信息的Object对象，包括以下字段。

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| appId | string | 元服务appId。 |
| version | string | 元服务版本号。 |

**错误码信息：**

| 错误码 | 错误信息 |
| --- | --- |
| 101 | getServiceInfoSync:fail, bundleInfo is undefined. |

**示例：**

```
const serviceInfo = has.getServiceInfoSync();
console.info(serviceInfo.appId);
console.info(serviceInfo.version);
```

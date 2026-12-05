---
title: "Rcp_TransferConfiguration"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___transfer_configuration
fileName: _rcp___transfer_configuration
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_TransferConfiguration

#### 概述

传输配置。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool [autoRedirect](#autoredirect) | 是否自动遵循HTTP重定向响应。true表示开启自动重定向，false表示不开启自动重定向。默认为true。 |
| [Rcp_Timeout](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___timeout) [timeout](#timeout) | 超时配置。如果未设置此选项，将应用默认超时。 |
| bool [assumesHTTP3Capable](#assumeshttp3capable) | 是否假定目标服务器支持HTTP/3。true代表假定目标服务器支持HTTP/3，false代表不假定。默认值为false。 |
| [Rcp_PathPreference](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_pathpreference) [pathPreference](#pathpreference) | 请求路径首选项。 |

#### 结构体成员变量说明

#### assumesHTTP3Capable

```
bool Rcp_TransferConfiguration::assumesHTTP3Capable
```

**描述**

是否假定目标服务器支持HTTP/3。true代表假定目标服务器支持HTTP/3，false代表不假定。默认值为false。

#### autoRedirect

```
bool Rcp_TransferConfiguration::autoRedirect
```

**描述**

是否自动遵循HTTP重定向响应。true表示开启自动重定向，false表示不开启自动重定向。默认为true。

#### pathPreference

```
Rcp_PathPreference Rcp_TransferConfiguration::pathPreference
```

**描述**

请求路径首选项。

#### timeout

```
Rcp_Timeout Rcp_TransferConfiguration::timeout
```

**描述**

超时配置。如果未设置此选项，将应用默认超时。如果已配置，则使用配置的超时时间。

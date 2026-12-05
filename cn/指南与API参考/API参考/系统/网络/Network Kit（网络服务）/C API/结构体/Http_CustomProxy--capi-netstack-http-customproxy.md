---
title: "Http_CustomProxy"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-customproxy
fileName: capi-netstack-http-customproxy
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Http_CustomProxy

```
typedef struct Http_CustomProxy {...} Http_CustomProxy
```

#### 概述

用户自定义代理配置。

**起始版本：** 20

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_http_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char *host | 代理服务器主机名，如果没有显式设置端口，端口将默认为1080。 |
| int32_t port | 主机端口。取值范围[0, 65535]。 |
| const char *exclusionLists | 不使用代理的主机名列表，主机名支持域名、IP地址以及通配符形式。 |

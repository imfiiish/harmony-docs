---
title: "系统账号特权列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appendix-osaccount-authorization-privileges
fileName: appendix-osaccount-authorization-privileges
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > ArkTS API > 账号管理"
updated: "2026-11-30 07:26:21"
---
# 系统账号特权列表

下表内容为系统账号授权模块可授权的特权。

特权的可用性取决于当前系统版本是否已部署该特权的配置。若系统版本未包含该特权配置，调用[authorization.getAuthorizationManager().requestAuthorization](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-osaccount-authorization#requestauthorization)时将返回[AUTHORIZATION_NOT_SUPPORTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-osaccount-authorization#authorizationresultcode)。

| 特权 | 特权值 | 说明 | 有效期 | 关联的权限 |
| --- | --- | --- | --- | --- |
| ohos.privilege.operate_raw_net_packets | PRIVILEGE_OPERATE_RAW_NET_PACKETS | 操作原始网络包的特权。 | 与被授权进程的生命周期相绑定 | ohos.permission.kernel.NET_RAW |
| ohos.privilege.monitor_raw_usb_packets | PRIVILEGE_MONITOR_RAW_USB_PACKETS | 监听USB数据包的特权。 | 与被授权进程的生命周期相绑定 | ohos.permission.kernel.USB_CAPTURE |

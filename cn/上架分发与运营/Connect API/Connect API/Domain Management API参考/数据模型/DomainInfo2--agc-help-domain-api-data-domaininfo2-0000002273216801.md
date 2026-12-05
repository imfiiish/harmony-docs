---
title: "DomainInfo2"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-data-domaininfo2-0000002273216801
fileName: agc-help-domain-api-data-domaininfo2-0000002273216801
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Domain Management API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# DomainInfo2

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| type | M | String(32) | 域名类型。 取值范围： httpRequest：httpRequest服务器域名upload：upload服务器域名download：download服务器域名webSocket：webSocket服务器域名webView：webView业务域名 |
| value | M | String(128) | 完整的域名。例如： https://huawei.com:8080 |

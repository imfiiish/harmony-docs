---
title: "Domain Management API指南"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-domain-api-guide-0000002236041402
fileName: agc-help-domain-api-guide-0000002236041402
lang: cn
section: "上架分发与运营 > Connect API > Connect API"
updated: "2026-10-09 13:46:45"
---
# Domain Management API指南

针对元服务管控访问域名的范围，您可以调用Domain Management API配置域名信息。

1. 如果是业务域名，则调用下载域名配置文件接口，下载域名配置文件。
  如果是服务器域名，则无需下载域名配置文件，直接跳至[3](#ZH-CN_TOPIC_0000002718928738__zh-cn_topic_0000002133790653_li137133773120)。
2. 将下载的域名配置文件部署到域名服务器侧。
3. 调用新增应用的域名配置信息接口，配置域名。
  - 配置域名后，可以调用查询应用的域名配置信息接口查询配置是否成功。
  - 新增超过10个业务域名时，建议先调用预检查业务域名配置接口确认是否可以新增成功。
  - 因为华为运营会在管理台配置域名配置的修改次数上限，如果配置失败，可以调用查询域名修改次数/配置上限接口检查修改是否超过上限。

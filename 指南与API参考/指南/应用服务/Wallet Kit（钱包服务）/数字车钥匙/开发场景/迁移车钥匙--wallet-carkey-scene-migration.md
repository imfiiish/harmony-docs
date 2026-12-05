---
title: "迁移车钥匙"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-migration
fileName: wallet-carkey-scene-migration
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 数字车钥匙 > 开发场景"
updated: "2026-11-30 07:09:23"
---
# 迁移车钥匙

用户更换移动设备后，车钥匙自动迁移至新设备，无须重新线下配对，保障用户持续使用数字车钥匙的便捷体验。

目前仅手机车钥匙支持该功能。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/MViwHwoCToC5uBX__aeiJQ/zh-cn_image_0000002826632913.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=F02B7162C7B707B92580176E15847726BF67B17BF9D4DC7442DCACAFA75AC50D)

#### 服务端开发

1. 在[开通车钥匙](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-open#服务端开发)的服务器激活过程中，DK服务器收到钱包App（经过钱包服务器代理）的[设备认证](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-public#设备认证)请求时，需要留存请求中的华为账号OpenId，建立双端账号对应关系，用作后续用户将车钥匙从老设备迁移到新设备。
2. 收到新设备上钱包App（经过钱包服务器代理）的[迁移车钥匙](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-carkey#车钥匙迁移)请求之后，DK服务器向钱包服务器[申请ICCE钥匙](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-carkey#申请icce钥匙)。
3. 申请成功之后，将生成的车钥匙JWE数据作为[迁移车钥匙](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-carkey#车钥匙迁移)请求的响应返回钱包App。
4. 钱包App与DK服务器进行激活车钥匙的服务器交互，激活车钥匙过程参见[开通车钥匙](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-open#服务端开发)服务端开发步骤3。
5. 车钥匙激活成功之后，DK服务器收到新设备车钥匙开通成功的[NFC相关事件回调通知接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-public#nfc相关事件回调通知接口)之后，触发老设备[删除车钥匙](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-delete)。

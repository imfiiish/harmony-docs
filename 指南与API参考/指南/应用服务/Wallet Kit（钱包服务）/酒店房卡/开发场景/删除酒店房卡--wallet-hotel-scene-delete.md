---
title: "删除酒店房卡"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-hotel-scene-delete
fileName: wallet-hotel-scene-delete
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 酒店房卡 > 开发场景"
updated: "2026-11-30 07:09:22"
---
# 删除酒店房卡

用户主动删除，将酒店房卡从钱包中移除。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/mFvsNW97TiWBiNVDSv7Ilw/zh-cn_image_0000002797993072.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=24DF07A0BF9A7A48E480CD032CFB72EE9EC2B3B20635B1323AAEB5F7BB860865)

#### 服务端开发

删除酒店房卡的场景主要分为如下两个场景：

- **钱包侧触发删除**
  用户在钱包App中手动删除（包括恢复出厂、退出账号等场景）。
- **开发者客户端侧触发删除**
  用户在开发者客户端中手动删除，开发者客户端请求开发者服务器触发删除。

服务端开发参考[酒店房卡更新](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-hotel#酒店房卡数据更新)，采用PATCH方式进行局部更新，请求体如下：

```
{
  "fields": {
    "status": {
      "state": "expired"
    }
  }
}
```

#### 删除成功回调

当酒店房卡删除成功之后，钱包App携带删除成功回调请求钱包服务器，钱包服务器通过[NFC相关事件回调通知接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-public#nfc相关事件回调通知接口)通知开发者服务器。

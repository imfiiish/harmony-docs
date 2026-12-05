---
title: "删除出行凭证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-delete
fileName: wallet-travel-scene-delete
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 出行凭证 > 开发场景"
updated: "2026-11-30 07:09:22"
---
# 删除出行凭证

用户主动删除，将出行凭证从钱包中移除。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/42rRSleKSuaEwE3iNoF0qg/zh-cn_image_0000002826512991.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=A53D2028C73BB04E716BF32A1AE4DE2AD1E4744A529FBA4C5154FE8EE8162063)

#### 服务端开发

删除出行凭证的场景主要分为如下两个场景：

- **钱包侧触发删除**
  用户在钱包App中手动删除（包括恢复出厂、退出账号等场景）。
- **开发者客户端侧触发删除**
  用户在开发者客户端中手动删除，开发者客户端请求开发者服务器触发删除。

服务端开发参考[出行凭证更新](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-travel#出行凭证数据更新)，采用PATCH方式进行局部更新，请求体如下：

```
{
  "fields": {
    "status": {
      "state": "expired"
    }
  }
}
```

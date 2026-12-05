---
title: "删除通用凭证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-generalcard-scene-delete
fileName: wallet-generalcard-scene-delete
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 通用凭证 > 开发场景"
updated: "2026-11-30 07:09:22"
---
# 删除通用凭证

用户主动删除，将通用凭证从钱包中移除。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/AU8SqvchTBGEPUX1PTIz0Q/zh-cn_image_0000002826512991.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=013B044C70EB4BDF99CB3AB14A135DCE5C3FF320FB39D5BA1F797EB5B51570D8)

#### 服务端开发

删除通用凭证的场景主要分为如下两个场景：

- **钱包侧触发删除**
  用户在钱包App中手动删除（包括恢复出厂、退出账号等场景）。
- **开发者客户端侧触发删除**
  用户在开发者客户端中手动删除，开发者客户端请求开发者服务器触发删除。

服务端开发参考[通用凭证更新](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-generalcard#通用凭证数据更新)，采用PATCH方式进行局部更新，请求体如下：

```
{
  "fields": {
    "status": {
      "state": "expired"
    }
  }
}
```

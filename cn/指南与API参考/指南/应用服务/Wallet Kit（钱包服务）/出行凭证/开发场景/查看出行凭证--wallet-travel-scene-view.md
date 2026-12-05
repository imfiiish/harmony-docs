---
title: "查看出行凭证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-view
fileName: wallet-travel-scene-view
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 出行凭证 > 开发场景"
updated: "2026-11-30 07:09:15"
---
# 查看出行凭证

查询已开通出行凭证的状态并展示，用户可以点击跳转钱包出行凭证详情页，查看和使用更多功能。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/MjcPQ4t4SJGTrtuB3_0dbQ/zh-cn_image_0000002797993064.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAC919BC91FC72EFC12172F72332FDEE0DAB486F795E01CB42FCF2DA25D6725A)

#### 客户端开发

调用[queryPass](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-walletpass#querypass)接口查询出行凭证信息。如果已经开通过该卡片，展示“去查看”按钮，点击后调用[viewPass](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-walletpass#viewpass)接口跳转钱包出行凭证详情页。

```
async queryPass(): Promise<void> {
   const passStr = JSON.stringify({
      passType: this.passType,
      serialNumber: this.serialNumber
   });
   try {
      const result = await this.walletPassClient.queryPass(passStr);
      const queryPassResult = JSON.parse(result) as QueryPassResult[];
      if (queryPassResult.length > 0 && queryPassResult[0].cardStatus === '0') {
      // 该卡片当前状态已激活，开发者可以展示“去查看”按钮，点击后调用this.viewPass()跳转钱包卡片详情页。
      } else {
      // 无卡片或者卡片状态失效，展示“去开通”按钮，点击后进入卡片开通流程。
      }
   } catch (err) {
      console.error(`Failed to query pass, code:${err.code}, message:${err.message}`);
   }
}

async viewPass(): Promise<void> {
   const passStr = JSON.stringify({
      passType: this.passType,
      serialNumber: this.serialNumber
   });
   try {
      await this.walletPassClient.viewPass(passStr);
   } catch (err) {
      console.error(`Failed to view pass, code:${err.code}, message:${err.message}`);
   }
}
```

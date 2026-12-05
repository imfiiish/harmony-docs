---
title: "查看酒店房卡"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-hotel-scene-view
fileName: wallet-hotel-scene-view
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 酒店房卡 > 开发场景"
updated: "2026-11-30 07:09:15"
---
# 查看酒店房卡

查询已开通酒店房卡的状态并展示，用户可以点击跳转钱包酒店房卡详情页，查看和使用更多功能。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/QTDQF90jSrSsrrSjsDcAsg/zh-cn_image_0000002826512997.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B2ED0CAAF69A1E767C020503A5A12002A7245F081B71B91FE0B8C46A1E57E70)

#### 客户端开发

调用[queryPass](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-walletpass#querypass)接口查询酒店房卡信息。如果已经开通过该卡片，展示“去查看”按钮，点击后调用[viewPass](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-walletpass#viewpass)接口跳转钱包酒店房卡详情页。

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

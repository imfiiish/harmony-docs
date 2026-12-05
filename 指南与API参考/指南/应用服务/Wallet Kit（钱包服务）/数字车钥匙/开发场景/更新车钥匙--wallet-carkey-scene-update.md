---
title: "更新车钥匙"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-update
fileName: wallet-carkey-scene-update
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 数字车钥匙 > 开发场景"
updated: "2026-11-30 07:09:19"
---
# 更新车钥匙

当车钥匙信息发生变化时，车主App通知钱包更新实例数据，完成移动端数字车钥匙更新。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/FB6Nybe8QGKgTa_n85g9wA/zh-cn_image_0000002798152974.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F7D6B33244CCEF9DA3ADD477117852900FBC0C8FE9FB226C627BA05B5AF600C)

#### 服务端开发

收到车主App或者DK服务器管理台的更新请求之后，由DK服务器调用车钥匙更新到钱包服务器完成[更新车钥匙](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-carkey#车钥匙数据更新)。然后钱包服务器会推送更新请求给钱包App完成移动端的更新。

#### 客户端开发（可选）

DK服务器调用钱包服务器接口[更新车钥匙](#服务端开发)为异步流程，可能存在延迟。车主App可以调用[updatePass](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-walletpass#updatepass)接口，立刻触发钱包端云对账，及时更新车钥匙。

```
async updatePass(): Promise<void> {
  const passStr = JSON.stringify({
    passType: this.passType,
  });
  try {
    const result = await this.walletPassClient.updatePass(passStr);
    const updatePassResult = JSON.parse(result) as UpdatePassResult;
    if (updatePassResult.result === '0') {
      console.info('Succeeded in updating pass');
    }
  } catch (err) {
    console.error(`Failed to update pass, code:${err.code} message:${err.message}`);
  }
}
```

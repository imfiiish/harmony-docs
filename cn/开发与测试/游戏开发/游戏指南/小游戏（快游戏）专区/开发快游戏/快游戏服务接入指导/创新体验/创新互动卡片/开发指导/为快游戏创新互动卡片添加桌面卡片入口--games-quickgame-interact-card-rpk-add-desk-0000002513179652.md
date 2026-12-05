---
title: "为快游戏创新互动卡片添加桌面卡片入口"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-interact-card-rpk-add-desk-0000002513179652
fileName: games-quickgame-interact-card-rpk-add-desk-0000002513179652
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导 > 创新体验 > 创新互动卡片 > 开发指导"
updated: "2026-10-26 08:59:31"
---
# 为快游戏创新互动卡片添加桌面卡片入口

为您的快游戏创新互动卡片添加桌面卡片入口。

#### 前提条件

快游戏中已包含创新互动卡片游戏的独立分包。

#### 准备图片素材

| 准备项 | 说明 |
| --- | --- |
| 封面图 | 在玩家选择添加到桌面时在窗口内展示的图片。 尺寸：要求宽高比为4:4。 格式：PNG、JPG。 大小：不超过512KB。 |

#### 用户体验

玩家可以在游戏过程中选择添加卡片至桌面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/mSVMaJrAQaml5mGdn4ufOg/zh-cn_image_0000002544859557.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=94E064A6D2AEDD951307CC31F8E92B878796121DE1D5D06665623578E88FAD8F)

#### 开发步骤

1. 调用qg.canIUse('MiniGame.InteractiveCard')，判断当前设备是否支持将创新互动卡片添加至桌面。
  ```
  const isSupportInteractiveCard = qg.canIUse('MiniGame.InteractiveCard');
  console.log('isSupportInteractiveCard: ' + isSupportInteractiveCard) // 是否支持互动卡片加桌能力
  ```
2. 调用qg.addInteractiveCard(Object object)，将创新互动卡片添加至桌面。
  ```
  if (qg.canIUse("MiniGame.InteractiveCard") {
      qg.addInteractiveCard({
          cardName: '卡片标题',
          cardDesc: '卡片描述',
          coverPath: 'image/cardCover.png',
          cardDimension: '4x4',
          cardSubName: 'funWidgetSub2.rt',
          keepStateDuration: '10000',
          success: function success(res) {
            console.log(`addInteractiveCard success: ${JSON.stringify(res)}`);
          },
          fail: function fail(errMsg, errCode) {
              console.log(`addInteractiveCard fail, msg: ${errMsg}, code: ${errCode}"`);
          },
          complete: function complete() {
              console.log('addInteractiveCard complete');
          }
    });
  }
  ```

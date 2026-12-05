---
title: "弹出APK游戏安装页"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-collection-kit-0000002318054724
fileName: games-quickgame-runtime-collection-kit-0000002318054724
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导 > 运营推广 > APK游戏推广"
updated: "2026-10-26 08:59:05"
---
# 弹出APK游戏安装页

在快游戏中关联APK游戏即可方便、安全、快速地推广APK游戏，为用户提供基于华为应用市场的下载和安装能力。

#### 用户体验

用户点击快游戏界面的APK游戏图标后，弹出mini详情页：

- 若手机未安装此APK游戏，用户可在mini详情页手动点击“安装”确认下载、安装APK游戏。安装完成后可在mini详情页点击“打开”进入APK游戏，或点击“关闭”留在当前快游戏。
- 若手机已安装此APK游戏，用户可在mini详情页点击“打开”直接进入APK游戏，或点击“关闭”留在当前快游戏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/pp3_XE6FTbir21-uW9QTKg/zh-cn_image_0000002366164164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=48C7EE7C77B077F288873E4665566794F1EB706B5EAB2A7ED5E94C99A0DA1FB9)

#### 前提条件

- 已注册开发者账号。
- 已创建项目和快游戏。
- 相关联的APK游戏已上架至华为应用市场。
- 请提前准备放置在快游戏界面上的APK游戏图标，要求不遮挡游戏主要画面，不阻碍游戏进程，且与游戏整体风格保持一致。

#### 开发指导

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/Cf_0Zy7sSTW5O9Sl-WeHSw/zh-cn_image_0000002399804001.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=189E2EFD70902575DE91AF40B3CF7D804D2E836792611F79913D85BE15A7C3E7)

1. 在快游戏点击相关联的APK游戏图标，调用qg.downloadApp弹出华为应用市场的游戏mini详情页。
  未安装华为应用市场的用户，将提醒先安装华为应用市场。
  ```
  qg.downloadApp({
      // 替换成真实有效的APK游戏包名
      packageName:"com.huawei.***",
      success: function () {
        console.log("downloadApp successfully invoked");
      },
      fail: function (data, code) {
        console.log("downloadApp fail data =" + JSON.stringify(data), "code =" + code);
      },
      callback: function (data) {
        console.log("downloadApp callback data =", JSON.stringify(data));
      },
  });
  ```
2. 若手机未安装此APK游戏，用户需要手动确认是否同意安装APK游戏。
3. 若用户同意，华为应用市场将下载、安装APK游戏至手机。
  若用户的快游戏客户端版本低于3.0.1，将无法下载和安装相关联的APK游戏。

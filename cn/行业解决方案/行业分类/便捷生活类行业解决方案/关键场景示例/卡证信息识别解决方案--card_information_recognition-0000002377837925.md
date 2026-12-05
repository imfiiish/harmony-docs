---
title: "卡证信息识别解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/card_information_recognition-0000002377837925
fileName: card_information_recognition-0000002377837925
lang: cn
section: "行业解决方案 > 行业分类 > 便捷生活类行业解决方案 > 关键场景示例"
updated: "2026-11-06 04:58:21"
---
# 卡证信息识别解决方案

#### 场景介绍

在实名认证场景中，卡证信息识别是身份核验、信息录入与合规认证的入口。围绕二代身份证的高频认证流程，本示例基于[CardRecognition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/vision-card-recognition)卡证识别控件，提供"即拍即识、识别即填"的卡证信息识别能力：

- 双通道采集：支持调起相机拍摄卡证，也支持从相册选择已有图片；二代身份证支持正反两面连续采集。
- 自动识别填充：识别成功后，姓名、证件号等卡证信息自动回填到提交页面，无需手动录入，降低错录率。
- 一次提交完成实名：信息提交后返回认证主页，即时展示已实名状态，兼顾认证转化率与录入准确性。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/5HpzWA3uRtCF2LJi-5Ed9Q/zh-cn_image_0000002811667535.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1E010C41E280085EE11B668C8232CB857E6B484A0B5B25025BCBFF71DC10571)

#### 实现思路

本示例基于 Navigation 组织认证流程：MainPage 为认证主页，固定展示二代身份证类型并提供采集入口与实名状态展示；CardRecognitionPage 集成 CardRecognition 卡证识别控件，完成证件采集与识别；识别结果由 CardData 组件展示并提交。

**采集入口**

认证主页将证件类型固定展示为二代身份证，暂不提供证件类型选择：

```
Text() {
  Span($r('app.string.card_type'))
  Span('\r');
  Span($r('app.string.Second_generation_ID_card'))
}
```

点击上传入口跳转识别页进入采集流程，识别页返回时接收实名结果：

```
.onClick(() => {
  this.pageStack.pushPathByName('CardRecognitionPage', '', (popInfo) => {
    this.isRealName = popInfo.result as string;
  });
});
```

**双通道采集**

识别页挂载 CardRecognition 控件，supportType 固定传入二代身份证识别类型；cardRecognitionConfig 中 defaultShootingMode 设置手动拍摄模式、isPhotoSelectionSupported 开启相册选图入口，形成相机拍摄与相册选择双采集通道；cardSide 使用默认值，二代身份证可连续采集正反两面：

```
CardRecognition({
  supportType: CardType.CARD_ID, // Type of card to recognize
  cardSide: CardSide.DEFAULT, // Card side to recognize
  // Card recognition configuration
  cardRecognitionConfig: {
    defaultShootingMode: ShootingMode.MANUAL,
    isPhotoSelectionSupported: true
  },
```

**自动识别填充**

识别结果通过 onResult 回调返回：正面识别成功后将姓名、证件号、证件图片等卡证信息回填到提交页面，反面识别结果一并存入识别数据源；识别失败时自动返回主页。为保护个人隐私，识别过程不打印任何个人信息：

```
// Card recognition result
onResult: (params: CardRecognitionResult) => {
  // ...
  if (params.code !== 200) {
    this.pageStack.pop();
  }
  // ...
  // Front of ID photo
  if (params.cardInfo?.front !== undefined) {
    this.cardDataSource.push(params.cardInfo?.front);
    this.cardData.cardType = $r('app.string.Second_generation_ID_card');
    this.cardData.name = this.cardDataSource[0].name;
    this.cardData.id = this.cardDataSource[0].idNumber;
    this.cardImgUri = this.cardDataSource[0].cardImageUri;
    // To protect personal privacy, personal information cannot be printed
  }
  // Back of ID photo
  if (params.cardInfo?.back !== undefined) {
    this.cardDataSource.push(params.cardInfo?.back);
  }
}
```

**一次提交完成实名**

识别信息确认无误后，点击信息提交按钮触发 submitRealName，携带已实名结果返回认证主页：

```
private submitRealName(): void {
  this.realName = $r('app.string.haven_real_name');
  this.pageStack.pop(this.realName);
}
```

主页接收识别页回传结果后刷新 isRealName 状态，页面即时展示已实名：

```
if (this.isRealName) {
  Text($r('app.string.haven_real_name'))
    .fontSize(16)
    .fontWeight(500)
    .lineHeight(21)
    .fontColor('rgb(10, 89, 247)')
    .alignSelf(ItemAlign.Start)
    .margin({
      top: 16,
      left: 10
    });
}
```

#### 环境准备

- 本示例支持 API Version 26 Release 及以上版本。
- 本示例支持 HarmonyOS 26.0.0 Release SDK 及以上版本。
- 本示例需要使用 DevEco Studio 26.0.0 Release 及以上版本进行编译运行。
- 本示例不支持在模拟器上运行，请使用真机运行。

#### 工程目录

```
├──entry/src/main/ets                       // 代码区
│  ├──common
│  │  └──BreakpointSystem.ets               // 断点适配工具类
│  ├──components
│  │  └──CardData.ets                       // 卡证信息展示与提交组件
│  ├──entryability
│  │  └──EntryAbility.ets                   // 程序入口
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets
│  ├──model
│  │  └──DataModel.ets                      // 数据类
│  └──pages
│     ├──CardRecognitionPage.ets            // 卡证识别页
│     └──MainPage.ets                       // 认证主页
└──entry/src/main/resources                 // 应用资源目录
```

#### 参考文档

[CardRecognition（卡证识别控件）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/vision-card-recognition)

[卡证识别](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/vision-cardrecognition)

#### 示例代码

[卡证信息识别解决方案示例代码](https://gitcode.com/scenario_samples/CardInformationRecognition)

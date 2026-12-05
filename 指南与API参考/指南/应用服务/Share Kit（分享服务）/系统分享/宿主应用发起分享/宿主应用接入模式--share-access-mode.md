---
title: "宿主应用接入模式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/share-access-mode
fileName: share-access-mode
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Share Kit（分享服务） > 系统分享 > 宿主应用发起分享"
updated: "2026-11-30 07:08:59"
---
# 宿主应用接入模式

为应对开发者接入系统分享能力时的不同诉求，Share Kit支持两种宿主应用接入模式。

| 接入模式 | 接入方式&适用应用类型 | 效果图 |
| --- | --- | --- |
| 全接模式 | **直接使用系统分享面板** 适用于华为自研应用以及对分享方式区无商业诉求的开发者，可直接使用系统面板，降低开发成本。 | 直接使用系统分享面板 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/Fu8JppcvRmK1n5i3VpoCmQ/zh-cn_image_0000002797993020.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=17E2D544C89CB5934D0725A3084637B24A3648EB59DDD6F297CD732AD366878A) |
| 半接模式 | **开发者自行开发分享能力面板，并在分享面板中提供系统分享入口** 适用于分享方式区有商业诉求，或有自己独有的业务逻辑的开发者 | 左侧为自开发分享面板，同时提供系统分享入口，用户点击时调用系统分享面板 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/OPmsdgT0RtelfP8CV2GvZQ/zh-cn_image_0000002826632887.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=80D40A218D6580D7D284096C36F9C5FBDD0C2DCE858ADD6B6E8E0346099CF6D3) |

#### 全接模式示例代码

[参考：手机应用发起系统分享开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/share-mobilephone-app-share#开发步骤)

#### 半接模式示例代码片段

为了确保用户获得良好的分享体验，图标请使用HarmonyOS系统资源"$r('sys.symbol.share')"，文本使用"系统分享"，请勿自行更改。

```
// 分享图标使用系统提供的Symbol格式图标
SymbolGlyph($r('sys.symbol.share'))
// 文本使用'系统分享'
Text('系统分享')
```

完整示例代码请参见：[samplecode-接入模式](https://gitcode.com/harmonyos_samples/share-kit_-sample-code_-clientdemo_-arkts/blob/master/entry/src/main/ets/components/AccessModel.ets)。

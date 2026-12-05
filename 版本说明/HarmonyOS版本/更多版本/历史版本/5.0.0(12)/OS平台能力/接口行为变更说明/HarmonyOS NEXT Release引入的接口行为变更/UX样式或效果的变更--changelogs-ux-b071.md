---
title: "UX样式或效果的变更"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/changelogs-ux-b071
fileName: changelogs-ux-b071
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > 接口行为变更说明 > HarmonyOS NEXT Release引入的接口行为变更"
updated: "2026-11-30 09:44:28"
---
# UX样式或效果的变更

#### showToast接口TOP_MOST模式行为变更

**变更原因**

toast层级过高，会挡住权限弹窗等敏感内容，存在安全隐患。

**变更影响**

此变更涉及应用适配。

API version 12及以后，TOP_MOST模式弹出的Toast的层级发生改变，即：

变更前：Toast层级较高，可以悬浮显示在输入法、系统授权弹窗之上。输入法弹出后不避让，保持在原来的位置。

变更后：

1. Toast不能悬浮显示在输入法之上，如果Toast与输入法有重叠，则将Toast避让到输入法上方固定80vp处。
2. Toast在系统敏感内容显示时不显示或被覆盖。
3. 在画中画窗口和悬浮窗中不支持创建TOP_MOST模式的Toast。

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/0QGUfCi_SBmycEUrAys4RA/zh-cn_image_0000002087445937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADA84D9E02C073E3ABF6A4AF27E9A541894453BE931D34861CECD8E782495B59) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/V_UrctgdQ7ieZdSDY6wcSg/zh-cn_image_0000002051328526.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2E51041EF9FD4C7BAAB7AC8305CA3F6C04499D6F6C8C063247376D4B133D461) |

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/Yi_gDy9_SCqIURY0H_fIoQ/zh-cn_image_0000002087327329.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D611C50990B70BF6619CA2D9A00803DEA74B7F62D5E5A9C3CCBB17963D1D040) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/lAKCwFLXQTyHMzjKpm-B3g/zh-cn_image_0000002051486834.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=332C86DA1363E8411E94FA42DD85F2095C79102AF833352613153D1381233C6F) |

| 变更前 | 变更后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/PmCVq7naQQaNs3F3cyLm2w/zh-cn_image_0000002087445941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=1215B6CDFC6AF4F81C84EEFB37444D08C9767CC84583171228ABA0215683D29D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/HsCHufEFTIKALPgbE-xTuw/zh-cn_image_0000002051328530.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=03647747DFF199D1B199771263556A35739EB2BE1D8CAC691F92D387780915FA) |

**起始API Level**

11

**变更的接口/组件**

showToast接口

**适配指导**

1. 对于输入法的场景，开发者可以设置高度将Toast放到合适的位置，主动避开输入法。
2. 对于敏感内容的场景，开发者无法适配。
3. 对于画中画和悬浮窗的场景，开发者可以改为使用DEFAULT模式。

#### 模态UIExtension创建默认行为变更

**访问级别**

公开接口

**变更原因**

通过各个应用或者kit提供的开放能力创建出来的模态UIExtension，可能被三方应用组件或窗口遮挡，造成安全风险。

各个应用或者kit是通过CreateModalUIExtension这个系统接口来创建模态UIExtension，

本质上是这个接口的默认行为发生了变化

**变更影响**

此变更涉及应用适配。

模态UIExtension不允许被不安全窗口遮挡，拉起模态UIExtension时，会隐藏三方应用已创建的不安全窗口和组件，并阻止三方应用创建新的不安全窗口

变更前后行为如下表所示：

| 变更前 | 变更后 |
| --- | --- |
| 允许不安全窗口遮挡，允许三方应用组件遮挡 | 不允许不安全窗口遮挡，不允许三方应用组件遮挡 |

不安全窗口的定义新增宿主创建的Dialog窗口，变更前后不安全窗口包含的窗口类型如下表所示。

| 变更前 | 变更后 |
| --- | --- |
| 非系统全局悬浮窗 宿主创建的非系统子窗 | 非系统全局悬浮窗 宿主创建的非系统子窗 宿主创建的非系统Dialog窗口 |

**变更前**：

图中的分享框就是一个模态UIExtension，该组件弹出后，带有"Sub Window"字样的子窗不会被隐藏，并且盖在分享框的上面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/dPGtMVboRjOtYiMnORck6Q/zh-cn_image_0000002078063544.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B089DDDB4F2A667864611A4F9F4485FDAB233288A4C0CD2F3039999E383B97F)

**变更后**：

图中的分享框就是一个模态UIExtension，该组件弹出后，带有"Sub Window"字样的子窗被隐藏，关闭分享框后这个子窗重新展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/7JQB6sgVQhyoC3mTeEupPw/zh-cn_image_0000002113588317.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE11721F2A627A85FB3B483FAD66CFF024CABD740ED50532494685CE7E096F2D)

**起始API Level**

11

**变更的接口/组件**

| kit名称 | 接口名/组件名 |
| --- | --- |
| Core File Kit | DocumentViewPicker组件 |
| Store Kit | productViewManager.loadService productViewManager.loadProduct |
| Media Library Kit | PhotoAccessHelper.createDeleteRequest PhotoAccessHelper. removeAssets PhotoAccessHelper.showAssetsCreationDialog PhotoAccessHelper.createAssetWithShortTermPermission PhotoAccessHelper.select |
| Scan Kit | scanBarcode.startScanForResult |
| Ads Kit | advertising.showAd |
| ShareKit | SystemShare.show |
| Map Kit | sceneMap.chooseLocation sceneMap.queryLocation sceneMap.selectDistrict |
| Account Kit | authentication.executeRequest.LoginWithHuaweiID authentication.executeRequest.AuthorizationWithHuaweiID extendService.verifyAccount extendService.startAccountCenter loginComponent.LoginWithHuaweiIDButton loginComponent.LoginPanel loginComponent.startFacialRecognitionVerification realName.startFacialRecognitionVerification shippingAddress.chooseAddress minorsProtection.verifyMinorsProtectionCredential minorsProtection.leadToTurnOnMinorsMode minorsProtection.leadToTurnOffMinorsMode |
| ArkUI | TextInput输入框组件(仅系统密码自动填充服务场景涉及, InputType设置为USER_NAME/Password/NEW_PASSWORD类型) |

**适配指导**

默认行为变更，应注意变更后的行为是否对整体应用逻辑产生影响。

#### 安全控件offset属性设置行为变更

**变更原因**

应用在集成安全控件时，安全控件通过offset属性设置相对父组件的偏移后，若被父组件裁剪不能完整显示时，其仍可响应点击授权，存在隐私安全风险，可能被恶意应用利用。

该变更在10月18日更新的系统ROM版本引入，ROM版本号为NEXT.0.0.72。

**变更影响**

此变更涉及应用适配。

变更前：

应用在集成安全控件时，安全控件通过offset属性设置相对父组件的偏移后，且被父组件裁剪不能完整显示时，其仍可响应点击授权。

例如：

安全控件设置offset属性后被父组件裁剪不能完整显示时，安全控件仍可响应点击授权。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/Wna7Z5PxTVayroHQlJZ2Uw/zh-cn_image_0000002087445945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=722605335AC5566D150E246C52CA55ED27323B53A925465ADE9149FE7E887E56)

变更后：

应用在集成安全控件时，安全控件通过offset属性设置相对父组件的偏移后，且被父组件裁剪不能完整显示时，其不可响应点击授权。

例如：

安全控件设置offset属性后被父组件裁剪不能完整显示时，安全控件不响应点击授权。

**起始API Level**

10

**变更的接口/组件**

@internal/component/ets/location_button.d.ts中 LocationButton接口。

@internal/component/ets/save_button.d.ts中 SaveButton接口。

@internal/component/ets/paste_button.d.ts中 PasteButton接口。

**适配指导**

安全控件设置offset属性后被父组件裁剪不能完整显示时，可通过调整offset({x: value, y: value})中x或y值，使得安全控件完整显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/JLuLnSszR2WixBH-cgZing/zh-cn_image_0000002051328534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=285161BB70A7A1A1E08B39C9E7D6D75C71F2EEC081A696DE966C22B181566649)

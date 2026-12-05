---
title: "跨设备互通特性简介"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/servicecollaboration-service-overview
fileName: servicecollaboration-service-overview
lang: cn
section: "指南与API参考 > 指南 > 系统 > 网络 > Service Collaboration Kit（协同服务） > 跨设备互通（ArkTS）"
updated: "2026-11-30 07:14:23"
---
# 跨设备互通特性简介

对于API 6.0.0(20)之前版本，仅支持匹配跨端拍照、文档扫描、图库选择器；对于API 6.0.0(20)及之后版本，支持匹配跨端拍照、文档扫描、图库选择器、视频选择器、图片和视频选择器；从API 6.1.0(23)开始，TV、Phone、Tablet或PC/2in1设备可调用具备如下能力的远程设备：支持拍照、扫描及图库（图片与视频）能力的Phone和Tablet，支持图库（图片与视频）能力的PC/2in1设备。

跨设备互通提供相机、扫描以及图库（图片和视频）的跨设备调用能力，例如：Tablet或PC/2in1设备可以调用Phone的相机、扫描、图库等功能。

本章节以拍照为例展开介绍，扫描、图库功能的使用与拍照类似。

用户在Tablet、PC/2in1设备或Phone上使用富文本类编辑应用（如：备忘录、邮件、笔记等）时，想要拍摄一些照片作为素材，但是当前设备拍摄不太方便。通过跨设备互通-拍照，用户可以在当前设备的应用中指定Tablet或Phone设备，并打开Tablet或Phone的相机来拍摄所需的素材。通过Phone或者Tablet设备拍摄，移动更便利、取景更灵巧、相机能力也更强大。拍摄的照片将实现快速回传到Tablet或PC/2in1设备的应用中，帮助用户高效完成图文并茂的文档设计。

如果同一组网下有多台Phone或Tablet设备，用户可以选择不同的设备进行拍摄。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/204TuEj2Q3WtEntQ5CmW6g/zh-cn_image_0000002826632023.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CF749677CE042AC8FFEB2C991B186FDF31323AEAFCD01681298D623D2A696A3)

#### 运作机制

基于分布式协同框架面向跨设备拍照的业务场景，为您提供了[createCollaborationServiceMenuItems](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationservice#createcollaborationservicemenuitems)（相机设备列表组件）和[CollaborationServiceStateDialog](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationservice#collaborationservicestatedialog)（远端相机状态弹窗组件）两个组件。应用只需要调用这两个组件，即可完成跨端拍照，无需关注分布式场景下数据传输、指令控制等具体细节。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/g02PpgN-Rg2DHq2TmsM1Cg/zh-cn_image_0000002826512083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1DAD4A8065200E829DCEAE16ABFCE488522A2254E47AA2714A88C50C8017E5E)

跨设备互通-拍照的具体流程如上图所示。

1. **系统分布式协同框架跨设备自动建链**
  通过系统的分布式协同框架，同账号下的本端设备（PC/2in1设备/Tablet）与远端设备（Phone/Tablet）自动建立连接。系统将自动完成设备的发现、连接、认证等流程，将可用的具有相机能力的远端设备信息提供给应用，并通过[createCollaborationServiceMenuItems](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationservice#createcollaborationservicemenuitems)（相机设备列表组件）展示。
  [createCollaborationServiceMenuItems](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationservice#createcollaborationservicemenuitems)（相机设备列表组件）将展示附近可用的设备信息。当附近一个或两个可用设备时，将直接显示该设备信息；当附近有两个以上可用设备时，将自动创建子菜单项，层叠显示多个设备信息。
  | 附近仅有一个或两个可用设备 | 附近有两个以上可用设备 |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/5yu26TarTAK2rDMdekr3TQ/zh-cn_image_0000002798152084.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD1C315082CEE8E792073420BEA9366A6C1F79BB5500FB8AD9AAE5B7026F37E8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/vfQUiX-eRMO5SdBsx9UBGA/zh-cn_image_0000002797992158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5A40C9F536E102A08C2586BF85CF0653E5160C905E2410975299884E6DF0E17) |
2. **用户在本端应用界面操作，唤醒相机**
  1. 用户在应用界面上，通过[createCollaborationServiceMenuItems](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationservice#createcollaborationservicemenuitems)（相机设备列表组件）选择远端设备。应用将通过分布式协同框架发起跨端拍照请求，唤醒对应设备上的相机。
  2. 系统将自动唤醒对端设备上的相机，进入拍照预览界面。设备屏幕将自动点亮，用户拿起设备就可以拍照。
  3. 分布式协同框架会将远端拍摄状态信息实时回传到组件[CollaborationServiceStateDialog](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationservice#collaborationservicestatedialog)（远端相机状态弹窗组件），[createCollaborationServiceMenuItems](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationservice#createcollaborationservicemenuitems)（相机设备列表组件）显示在应用界面供用户查看。
    拍摄状态可能为：对端设备拍摄中、图片导入中、协同失败、本端WLAN未开启、双端WLAN或者蓝牙未开启。
    | 对端设备拍摄中 | 图片导入中 | 协同失败 | 本端WLAN未开启 | 双端WLAN或者蓝牙未开启 |
    | --- | --- | --- | --- | --- |
    | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/gpPeDf27SP-5SvFJhZF-iw/zh-cn_image_0000002826632025.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=93762636ADA6A5DCE881A0A7568110D1C65997C8DE275C3A46771AF2282FDF20) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/Z3-XWFIHQNiV-NT27-f2cA/zh-cn_image_0000002826512085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0417F5F63A3038B7699652CD36B94CEB23D32576EF170E41664F8FE2CA3C34C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/umxwPFJeTcOgOSTP7D_oCw/zh-cn_image_0000002798152086.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E0F0984988AD5650EF6C5EF7B05F83D567B9D7AD457C79FEEBD458542C750A6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/UU6uH2V1RXSzW_70aC4hgQ/zh-cn_image_0000002797992160.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=B096FC45C682A34B7C2D3346689BD991E4ECE87C289D7B584DAD98375317C3FE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/ZHxNeMOHQ2q5AvHUMsFjOw/zh-cn_image_0000002826632027.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEDD8BE0E875D0E8357FF70955B267F6FF531D43B75B62003573F532EC918862) |
    当提示失败（包括协同失败、本端WLAN未开启、双端WLAN或者蓝牙未开启）时，需要用户根据提示打开对应设备的WLAN或蓝牙，然后重新点击[createCollaborationServiceMenuItems](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/servicecollaboration-collaborationservice#createcollaborationservicemenuitems)（相机设备列表组件）触发流程。
3. **用户使用远端设备拍照**
  1. 用户使用远端设备完成拍照并确认，照片将回传到本端设备的应用，完成整个流程。
  2. 远端设备将自动退出相机界面，回到初始状态。

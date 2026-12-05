---
title: "通过Push Kit更新实况窗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-update-by-push
fileName: liveview-update-by-push
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Live View Kit（实况窗服务） > 开发实况窗场景"
updated: "2026-11-30 07:08:09"
---
# 通过Push Kit更新实况窗

#### 场景介绍

本地实况窗的更新依赖于应用进程的存活，为了让实况窗在生命周期内正常完成更新和结束，我们更推荐开发者使用Push Kit实时更新实况窗状态。

通过Push Kit更新实况窗的流程如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/l2LxdzfTSwq7wt9-hER5OA/zh-cn_image_0000002798152738.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=88874B229DEE712D5F0F28F23FC60DC8C32A6907B380F5D4CEF3420D9F478AA0)

1. 使用Push Kit，获取Push Token。
2. 使用Live View Kit创建实况窗成功后，开发者需要将实况窗id、pushToken、实况窗场景event以及业务服务的相关的状态属性保存到业务服务端。
3. 当业务服务的用户订单状态发生变化时，通过Push Kit通道推送更新消息，更新/结束实况窗。

详细开发流程请参见Push Kit[推送实况窗消息](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-update-liveview)。

具体的Live View Kit ArkTS API和Push Kit REST API的字段关联关系请参见[Live View Kit ArkTS API与Push Kit REST API的字段关联关系表](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/liveview-api-map)。

#### 支持网络图片下载

从26.0.0开始，实况窗支持通过Push Kit下载网络图片，存在以下限制条件：

1. 支持下载的网络图片大小不大于512KB。
2. 支持下载的网络图片文件格式包括jpg、jpeg、png、bmp、webp。
3. 仅支持HTTPS协议的网络图片下载，即只支持以"https://"开头的图片网址。
4. 仅如下1到7位置支持网络图片下载，具体请参考[请求体参数说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-scenariozed-api-request-param)。

| 模板类型 | 示意图 |
| --- | --- |
| 基础模板 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/Xz-ZnznKRRa20K0hU5BRIA/zh-cn_image_0000002797992810.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D2E1DF12EC210612B794D884FE7A2B3BB4A36321198D9B481BA4AC7D8C689A8) |
| 进度可视化模板 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/wMY_XLBYTESYWdGYs3hz4g/zh-cn_image_0000002826632677.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=47F76CA0131C95120E569AAE9AA3A0F566D11DF21F29E9268C1AFD4830864EF3) |
| 强调文本模板 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/_JdU9SPnQz67kBc167CJdg/zh-cn_image_0000002826512735.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D47D89385670EC6340A90FD1CAF85D92D4D6DB87EF1C4DAAC43A1A345CC448B) |
| 左右文本模板 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/BOT-o6x_TqeJW-ufh8V5lA/zh-cn_image_0000002798152740.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=22399BCF7586F18C66E9D41A89A0F33190164B62C4F951EDDB18D3C8F116A3F7) |
| 赛事比分模板 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/2hYADo8zQDO1i3e53AV_Dw/zh-cn_image_0000002797992812.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=439824AA69BC6FCB89258D80F847DBF7FA1F79BFF2661ADD4C2477E2EDB68E8A) |
| 胶囊模板 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/Xoq8kG_FQL6NXaV8sfTJyA/zh-cn_image_0000002826632679.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CDA342008AE32B4EF8595216F69A854D6E3EA72A7727314EADEC294B0680AAD) |

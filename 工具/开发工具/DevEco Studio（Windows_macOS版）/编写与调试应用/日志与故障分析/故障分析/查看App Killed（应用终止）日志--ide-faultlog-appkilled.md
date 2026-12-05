---
title: "查看App Killed（应用终止）日志"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-faultlog-appkilled
fileName: ide-faultlog-appkilled
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:33:51"
---
# 查看App Killed（应用终止）日志

从DevEco Studio 6.0.2 Beta1版本开始，提供**AppKilled**窗口，用于查看设备上应用终止的相关信息，包括应用异常退出的时间、进程名、是否前台应用、异常退出原因，点击**recordId**可以查看详细的FaultLog信息。

如需对问题进行排查处理，请参考[App Killed（应用终止）检测](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/appkilled-guidelines)。

2in1、Tablet设备不支持查看APP_INPUT_BLOCK和THREAD_BLOCK_6S类型的数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/JR_-uyiIRreNb_omd92FTQ/zh-cn_image_0000002821743511.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C52DD7055CEF8B2A201802F8EB781394C97FE98FA9D616F883A5122EB68AAC65)

支持按设备、应用和异常原因对信息进行过滤。从26.0.1版本开始，新增按类型批量过滤和按时间范围过滤。将不同的异常退出原因分为三大类，用户主动行为类、系统管理类和应用异常/崩溃类，点击大类名称可以全选该类别下的所有类型，默认会选择系统管理类和应用异常/崩溃类。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/MVbu94ubQ-e2_hOlAGM7Rg/zh-cn_image_0000002792863608.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0D34E2244EC040D4631040A59EE9564BF2DED7725CE851B1196A2144B64FD37)

当设备产生新的异常退出记录时，DevEco Studio会弹出消息提示框，点击**Jump to Log**即可跳转至AppKilled窗口查看。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/b9kPyTb5SXiq2-ChsuJy7w/zh-cn_image_0000002821743515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=15091211CEBE3C41A6ECEE439340598E85AD460BA174A764B7647F48EA4FB481)

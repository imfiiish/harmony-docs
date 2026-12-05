---
title: "启动和关闭模拟器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-start-and-close
fileName: ide-emulator-start-and-close
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 使用模拟器运行应用 > 管理模拟器"
updated: "2026-11-28 01:33:39"
---
# 启动和关闭模拟器

在设备管理器页面，单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/0ZG_sp3yTVG6Iu61CZQFzw/zh-cn_image_0000002793022068.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E1BAE8FD8FE45D08CDC66BBFDD21E535CA8246D3BC0D51C63ED59164AE4A6C2)即可启动模拟器。模拟器启动时会默认携带之前运行时的用户数据，包括用户上传的文件，安装的应用等。如果是新创建的模拟器，则不会携带用户数据。如果想清除之前运行时的用户数据，点击**Actions >**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/fclZs4_dQq2fNuqXBdY1Eg/zh-cn_image_0000002821741961.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BB16DC7C70F5EF8CAD022F5CA3B18B2C7744388918A6F60C6DE0A755114AF92)**> Wipe User Data**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/Zt1GaoJQQjinQMrV_D7U3w/zh-cn_image_0000002821741971.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E10F9073BBCCBDCB14654D1C52E4AC4D12E3DC2B063AFB6B048EC78CCF2E2BE9)

从DevEco Studio 6.1.0 Beta1版本开始，如果创建模拟器时选择热启动，则启动模拟器时会加载上次关闭时保存的快照，启动后会恢复至上次关闭时的状态。热启动后，多屏状态会恢复为单屏状态。

从26.0.0版本开始，如果热启动后出现异常，可点击**Actions >**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/hvclGYZ9T_uJodtM-lryXA/zh-cn_image_0000002792862060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D003097B3B9ABD08F240D705A5899628A502E913D1DE25CB56634113606B941)**> Cold Boot**，本次将以冷启动方式启动模拟器，并且会保留之前的用户数据，关闭模拟器时仍会保存快照。

例如推包运行后关闭模拟器，再次启动时会显示在上次运行的界面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/q5xEL0RnTyebOweOvFD-Gg/zh-cn_image_0000002821741993.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB8A4B0CC259EC7D1C529986AC2E0C861090F1BCB6E121912A8333ACBDE9A2E8)

在模拟器运行期间，可以点击**Actions >**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/fFHp20jtSruGftQrXuV6ow/zh-cn_image_0000002793022030.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F23C104E38BB8D174B5B1049E5067FB8E1486F5172546023CD8D87762902BD9B)**> Show on Disk**显示模拟器在本地生成的用户数据。点击**Actions >**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/I-mOIYDGRoCM-wHawIuSbQ/zh-cn_image_0000002821822015.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF4A75709E494BC1ABB74328099E0D52D993B6EE0D2B358B3D0EF4656B53483C)**> Generate logs**可以生成模拟器自启动到此刻的所有日志信息。想要关闭运行中的模拟器，可以在设备管理器页面点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/yZ7iSNR5SMSa6I7Hak98ng/zh-cn_image_0000002821742001.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=352A8D354AADB822A298E17EF944A1C1133426D13826151ACECA651F1C1D1E5A)，或者点击模拟器工具栏上的关闭按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/_i1E33v3Qwmit1lr_VIf4A/zh-cn_image_0000002793022048.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E8208D4BD836ABFB4D60F7073CFCD002CD490352594B247C56C9638E4DB91E5)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/xsh-JA9PRTWYE01bRdkdwA/zh-cn_image_0000002792862098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=207521F5301311B927FA5BE717EBB78A389E171F2E58862C09B09F8B4EE41DD0)

模拟器关闭后，点击**Actions >**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/abdhC7gOQL62woHXbR2nnw/zh-cn_image_0000002792862146.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=982A0BB78413D02F65F1D7D730350F5EF181D2FB7145634601A0143DACE35FA0)**> Delete**可以删除模拟器，并清除模拟器的用户数据和配置信息。

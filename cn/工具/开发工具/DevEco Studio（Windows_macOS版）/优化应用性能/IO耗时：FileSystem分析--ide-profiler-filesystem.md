---
title: "IO耗时：FileSystem分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-filesystem
fileName: ide-profiler-filesystem
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能"
updated: "2026-11-28 01:32:41"
---
# IO耗时：FileSystem分析

#### 功能介绍

应用在开发过程中，可能因为线程频繁切换、磁盘负载高等情况导致文件系统IO耗时问题。从26.0.0版本开始，DevEco Profiler新增FileSystem模板，可以结合应用逻辑IO和物理IO的读写耗时、整机（设备上所有应用）逻辑IO和物理IO的读写耗时等情况，定位IO耗时问题。

FileSystem模板支持的泳道包括：APP Name IO、File System IO、Callstack、Frame。本文介绍APP Name IO、File System IO泳道，其他泳道的详细信息请参考对应模板内容。

- Callstack泳道的介绍请参考基础耗时：Time分析。
- Frame泳道的介绍请参考Frame分析。

- 任务分析前，需创建FileSystem分析任务并录制相关数据，操作方法可参考性能问题定位：深度录制，或在会话区选择Open File，导入历史数据。
- 仅应用触发逻辑IO读写时，Callstack泳道才会采集数据。

#### 约束与限制

仅支持2in1设备。

#### 查看应用IO耗时

APP Name IO泳道显示调测应用的逻辑读、逻辑写、物理读写的累计次数和字节数，具体统计项如下。默认显示所有的统计项，如需取消查看某项数据，可在APP Name IO泳道的右上角取消勾选。

- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/7c1YEPCSTS27y83HMnvi7w/zh-cn_image_0000002821742793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=F55D1BAF7298AC877FB92E9864704899E959E3B082117723963F1B97D34B0A57)Logical Write Bytes：逻辑写的累计次数和字节数。
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/9CQq6H_nREayywxOi1_0Fg/zh-cn_image_0000002821822787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA30D9E0443EFA97125DBE9AEC9A5B433DD5AAD6D617D8016CA4E95560ED7BC9)Logical Read Bytes：逻辑读的累计次数及字节数。
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/Rnl6vMjcTV2Wf1u0Etifew/zh-cn_image_0000002821822781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=11E8395A1F83BFF878EF754F2B75CDDAEA805205E777A688538134EA41BB381C)Physical Write/Read Bytes：物理读写的累计次数和字节数。

框选

APP Name IO

主泳道，通过

Statistics

区域和

Details

区域查看选定时间段内的统计数据。

- Statistics区域：以进程维度展示了选定时间段内IO的统计数据，包括进程信息、IO类型、累计次数、累计字节数、最小时延、最大时延、平均时延、平均方差时延。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/elYAx1ZiT0-qRDWlaNwAdw/zh-cn_image_0000002792862882.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAC98EB6351F2D911C1871417822D333CBAF2111F4AE65BB6C31E9BAF22E9E9C)
- Details区域：展示详细的IO数据，包括开始时间、进程信息、线程信息、IO类型、单次时延、单次字节数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/yYfcjk5GSua_5UvqfDZBVw/zh-cn_image_0000002821742773.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DFE3008E76255027B135BA8B09684FBAE00B0072B1435E9A30A17FFB0424A7C)

主泳道包括Logical Writes、Logical Reads、Physical Writes/Reads三条子泳道。Logical Writes展示应用逻辑写的详细数据，Logical Reads展示应用逻辑读的详细数据，Physical Writes/Reads用于展示应用物理读写的详细数据。通过点选子泳道中的条块或框选子泳道，查看特定的统计数据。

- 点选子泳道中的条块，Slice Detail区域展示详情数据，包括IO的开始时间、所属进程、所属线程、类型、单次时延、单次字节数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/rAzvbXXiSWq1EDeYzn_i6Q/zh-cn_image_0000002793022844.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C7029ABCC6DA33F587911F29F4DE3B30B453EBBACBB1B45C6F26C416524DF3B)

- 框选子泳道，Details详情区查看选定时间段内的详细数据，包括IO的开始时间、进程信息、线程信息、类型、单次时延、单次字节数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/lE03IiuIQCe7rGMxIDowYg/zh-cn_image_0000002821742785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EA20789A4B950991C5EB09C2340EC757E2166D428BD935D780BCA30B59A0DC2)

#### 查看整机IO耗时

File System IO泳道显示整机的逻辑读、逻辑写、物理读写累计次数和字节数，具体统计项如下。默认显示所有的统计项，如需取消查看某项数据，可在File System IO泳道的右上角取消勾选。

- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/bzth9ORTTCida7cFC_9Atg/zh-cn_image_0000002821742789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FECFF6888AAE1174E85E1E855E182AF243B361F77222029EC9EFE3D106A5DFF)Logical Write Bytes：逻辑写的累计次数和字节数。
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/Y-qrSJBTRDeBUqYED4Yd3Q/zh-cn_image_0000002821742795.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=A61209D8D441EDB78C654EA9946C23237434AC4A23ED87DD50D63BB20C482800)Logical Read Bytes：逻辑读的累计次数和字节数。
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/-dKB54GLQr6JQSY8YjBpzQ/zh-cn_image_0000002792862876.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E95BFD01305CB5C26B3D59F3D559B0AFDD03390F3380C7592C1B397DFB4718F)Physical Write/Read Bytes：物理读写的累计次数和字节数。

主泳道包括Logical Writes、Logical Reads、Physical Writes/Reads三条子泳道。Logical Writes子泳道展示整机逻辑写的详细数据，Logical Reads子泳道展示整机逻辑读的详细数据，Physical Writes/Reads子泳道展示整机物理读写的详细数据。

框选File System IO主泳道或子泳道，**Statistics**区域以进程维度展示选定时间段内的IO统计数据，包括进程信息、IO类型、次数、字节数、最小时延、最大时延、平均时延、平均方差时延。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/B1EP1WaCRFqGD4d2EbASHw/zh-cn_image_0000002821742779.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=F27F115E678AADE094AB73EA1BC198D0B1038F060926475B9094C2BF10A28075)

单击主泳道或子泳道的Statistics区域中任意一行，右侧**More**区域中会显示详情数据，包括IO的开始时间、线程信息、单次时延、单次字节数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/FnEYSObKSFCvJj-ZknKBKQ/zh-cn_image_0000002793022850.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAE9C27C04A9AF181E6724E4B30AAA75CB479F440531708CB7D0135512098407)

点选子泳道中的条块，展示条块对应时间区域的整机IO聚合数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/bQcUB1sYROqx7d4O7MC9MA/zh-cn_image_0000002821742777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=0788FB11AFC464C7E649A0D126C42C5A594CA2A44B9CE2921BDC47E5CEA5AC58)

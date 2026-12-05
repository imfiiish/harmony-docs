---
title: "GPU counter"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-gpu-counter-0000002286844730
fileName: games-hismartperf-gpu-counter-0000002286844730
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 游戏性能诊断（HiSmartPerf） > Editor > 解析数据"
updated: "2026-10-26 08:59:11"
---
# GPU counter

GPU counter是GPU硬件内部的计数，当前仅支持采集GPU Type为**ARMG76**、**G78**、**Maleoon**的数据项，不同**GPU Type**的华为手机将采集到不同的GPU counter数据项。您在测试报告查看数据项时，可以组合勾选GPU counter数据项，同时支持选择时间展示间隔（默认1s）。

#### Maleoon

GPU Type为**Maleoon**的华为手机采集到的GPU counter数据项如下：

#### 运行Cycle

运行Cycle，可以简单折算为运行时间。观察vertex_load、fragment_load和compute_load，若存在较长的运行时间，建议优化对应的cycle。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/4O3hNDCZTlq-7krEpzYlaw/zh-cn_image_0000002382055033.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=63EDA9FA09F2909959DE09366BD6143F847BCFC505DA1759DC16521A47938E86)

#### Drawcall信息

Drawcall是向GPU发送绘图请求，Drawcall数值较高，但游戏不卡顿时，您需要综合Drawcall所有数据一起分析。vertex_count、primitives_count如果数据过高，可能会引起vertex_load数值过高。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/qsGkO8pyTV6byRM484kLAA/zh-cn_image_0000002382174741.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF9C1C308720448CCA97E82022958D22EA1A9F3A27D6F014C7D07131B3DDF206)

#### Shader信息

shader信息分别考察GPU指令数纹理采样负载。观察两种指令的执行时间，建议优化执行时间较长的指令类型。instruction_count、texture_load如果数值过高，可能会引起fragment_load数值过高。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/3DsyM80kTg6CeFDoWeF5xw/zh-cn_image_0000002382174729.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E0D3BD1DB4B00124836E2D3562881637DC3FA716FE48AE30682A9E49D9B7B22)

#### 内存读写

考察GPU读取、写入的内存容量。分别观察读取、写入时的数值，若存在占用较大的内存容量，建议优化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/iKSZpnQkRA26zNcZ0L9e7A/zh-cn_image_0000002348454332.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA1DC5778E9883F77A9D56305693A13389FE8C46CDAB7484E4DAD0D13E0A9FB0)

#### ARMG76/G78

GPU Type为**ARMG76**、**G78**的华为手机采集到的GPU counter数据项如下：

#### 运行Cycle

运行Cycle，可以简单折算为运行时间，主要包括GPU总cycle、执行非着色任务的时间Non_frag_cycle和着色任务的时间Frag_cycle。观察Non_frag_cycle与Frag_cycle，若存在较长的运行时间，建议优化对应的cycle。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/FGwZiUKaQtuzGMhqvk1fjA/zh-cn_image_0000002382055053.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E2B0686F109E77AB9382B33BAC67720DBD721EC61B18D54FA227639840A3008)

#### 三角形数量

三角形数量，标识GPU输入三角形的数量，主要包括总三角形和可见三角形。游戏体量应与三角形数量成正比，观察总三角形和可见三角形的数量，若比同类型程序的三角形数量多，建议简化模型和场景。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/ApqgsWGXTyai2KuE_mVJzQ/zh-cn_image_0000002382174761.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=48498CDC45F129832A27016E61360B0B2AF08C3179B983AFED6178CD26E19AFC)

#### Shader Cycle

shader core的执行cycle数，分别考察算术指令、插值计算、非纹理采样的内存读写、纹理采样的执行时间。观察四种指令的执行时间，建议优化执行时间较长的指令类型。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/OspGQ1lfR--ar2DBuX_GOw/zh-cn_image_0000002382055041.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=552475A517A637314E50442F6675DE06148F904021FDF07E7B6C63AAAF107CB4)

#### 内存读写

考察GPU读取、写入的内存容量。分别观察读取、写入时的容量大小，若存在占用较大的内存容量，建议优化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/LQZycof2R4eDr0SaPPYLkQ/zh-cn_image_0000002382174737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CDD393038E4D24D3DBA96EC5D539D3DC74F87466B7BF4ADF4EFA724D609D6A6)

#### Overdraw倍数

衡量绘制每个像素点的次数，即绘制的总像素点/分辨率。若存在像素点超过倍数过多的情况，建议优化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/qzl5zcpdQr2q84nFRnjHQw/zh-cn_image_0000002382055037.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=944AB266D91E4192B63D9CAF5091717CD686CAFE00E2B939E28B23D9BA55D5EF)

#### 非完整像素绘制占比

检测三角形未覆盖到完整像素点的占比情况。同类型游戏的非完整绘制占比相似，若出现非完整像素绘制占比较高的情况，说明小三角形过多、模型过于细致，建议将模型绘制得简单一些。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/hQ_ZGjlcRlSGFLaRYhQccQ/zh-cn_image_0000002348454316.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=088BC54E6E91CCDFC6E749AF19C6FD5B068CAA42F0F378A7EE3A57F50E7F154B)

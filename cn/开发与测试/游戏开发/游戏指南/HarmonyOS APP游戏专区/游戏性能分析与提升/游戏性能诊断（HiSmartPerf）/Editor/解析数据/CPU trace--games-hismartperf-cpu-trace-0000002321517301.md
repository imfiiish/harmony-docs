---
title: "CPU trace"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-cpu-trace-0000002321517301
fileName: games-hismartperf-cpu-trace-0000002321517301
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 游戏性能诊断（HiSmartPerf） > Editor > 解析数据"
updated: "2026-10-26 08:59:14"
---
# CPU trace

CPU trace展示CPU调度、频点、进程线程时间片、绘帧、perf等数据的性能功耗，展示方式为泳道图，支持图形用户界面GUI操作、分析数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/KRvfcV1FRqe3Xm6TkGYhHQ/zh-cn_image_0000002348453936.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F3B4F570ED0E2C79ABD891DC1E1128E1170BDF4DAFEA158EA2D29C5ECD1ECEE)

#### CPU使用情况

- 点击查看任一核心CPU上运行的总进程数，包括进程名和进程ID，也可以查看任一进程下的总线程数，包括线程名和线程ID。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/49iLdmYRRxGdCoI7fLLM6w/zh-cn_image_0000002382054649.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=655BDC9055AD0AC23937023E457950C90A1B5CBCFE25CDADA561FEE8F97CC50D)
- 框选查看多个核心CPU的统计数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/PU_RnlrgSkKTUb9n_ffhtA/zh-cn_image_0000002382054661.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=0553CC768EFB7E0EC0D38AE9DC0A71BF48D05F0C5BDA824923B4E40928954FEF)

#### CPU频率信息

- 点击查看任一核心CPU的频率信息。若CPU进程长时间运行在低频的状态，建议优化。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/9wt087MxRh-KALruL3TqmA/zh-cn_image_0000002382174349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A2DF40E6214C89F1A28F3342EA2F29EE59A4ED66B641807FF3CC56C08428589)
- 框选查看多个核心CPU的频率。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/lF6nmHqhRyyQ62PuUblZ0w/zh-cn_image_0000002348294164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=F05920AAAC6CA824E3B70FA0A64EE027159DA4AD997C37ACED83B83DDEC7FD50)

#### CPU工作状态

CPU的工作状态主要有“0”、“1”、“2”、“3”。“0”表示“工作中”；“1”、“2”、“3”表示“不在工作状态”，且数值越大代表CPU睡眠程度越深，功耗也越低。

- 查看任一核心CPU的idle状态信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/I9czYtDdQVmRTPq5oNsdKw/zh-cn_image_0000002348294160.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=34764FE301C7870C36D2FC124F8462DFFDE1A3040DB672BA1DE042569A61045A)
- 框选多个CPU的idle状态。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/iE3Dv-dnQo6uyXC3l007Mw/zh-cn_image_0000002348294156.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F6F799EEB79E61D57AC8A9B8FA76204E983FA7B486D58427CF024D362795FF3)

#### Hiperf数据

Hiperf性能数据体现了进程的函数调用情况，在测试过程中测试工具会每隔一段时间去访问CPU的运行栈。您可以框选查看Hiperf数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/bQaCxNrHTuuuMs6k9xk97A/zh-cn_image_0000002348453940.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=7294BFEE1908B6195F0D8DCFA3808228DE99B2218EDD5F01B8097370BA843E43)

您也可以切换到火焰图进行可视化观察。观察调用函数的运行时长，若函数的实际运行时长偏离预估时长，建议优化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/uITrxUooSueyoDICS5OLNQ/zh-cn_image_0000002348453944.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=E61FAABE140A8A448E00F04FCC994B997B4727233438068CA393A41FFEF8A27A)

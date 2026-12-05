---
title: "成功案例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-success-cases-0000002286788040
fileName: games-hismartperf-success-cases-0000002286788040
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 游戏性能诊断（HiSmartPerf）"
updated: "2026-10-26 08:58:38"
---
# 成功案例

#### 工具介绍

华为游戏性能调优工具HiSmartPerf依托华为芯片和操作系统的优势，通过工具监测，准确、高效地采集到游戏运行时的CPU、GPU等性能数据，了解游戏的性能状况。您可以使用工具测试特定的游戏场景、固定的游戏环境等，分析问题、调优程序，在游戏优化之后，使用工具再次验证优化收益。

#### 案例说明

使用游戏性能调优工具帮助一款即将上线华为游戏中心的新游戏进行性能测试，重点关注在高画质配置下游戏的性能表现，整体性能如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/h0UF7I0CTDWX31cBS-1mcQ/zh-cn_image_0000002348294476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A04F29CEC59237872BA235217A197E7663AAA03DFA56DA65FE304B7890B1B28)

通过FPS发现在某一时段场景下存在掉帧问题：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/T0CoLdFaRg2PYIP1ez4L2A/zh-cn_image_0000002348454252.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=932F2EBED2D034C2E785DE62A6DA9EAEE48FB1256865A1B9E16E9E62D4C195C7)

GPU频率也在这段时间内达到设备负载峰值：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/z0hyFNqARiW6qDmPLIRhEw/zh-cn_image_0000002348294472.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=913A9BC741A2E9D53D076D309D67FDEB98C6FAF57384DF400631323CAA16C119)

继续跟进GPU counter数据，可以观察到这段时间运行Cycle明显高于其他时段：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/WMxPtD4dRGqLbBuibOBQGQ/zh-cn_image_0000002382174673.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=86FDBEC6A5075D68C4CDC0F3728D0D04DA1A7C7558A99300993BCE687DBC62BC)

在GPU counter数据中进一步跟进观察，定位到这段场景下Overdraw过高的问题：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/_su5EGiqR5eKEv0tK55UiQ/zh-cn_image_0000002382054973.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9A71950BCB6DE979EBECD96396901A8BF0D5E48274969A425A4C6BA7CB9DDFF)

继续对该游戏的战斗场景进行测试，整体性能情况如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/pl9OLjiGQf-aQVgHO7Eysw/zh-cn_image_0000002382174677.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2F2F609E1C74ED2241011D8FC59A6E12E78F57A5919D85AC9AB586CAD218EF5)

发现在一段时间后，帧率发生了明显的降低：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/2b6fM7UoTfWcjbsJJlzauw/zh-cn_image_0000002348294468.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=09CA61B4CAB78E5C8635C594F2B30975BB9C20E6753D63B49703059523CF7970)

定位到是由于温度过高引起的温控保护，Soc温度达到了64°C：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/ApCH7dWTSHCVFXSe76Mgmw/zh-cn_image_0000002348454248.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=64874FEA275383522C15E08CE6E61A374396963579C19BAE45D89C5E67146DAA)继续查看功耗数据，发现功耗在温控保护前一直处于较高状态，达到了3W：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/DskUQD9fSjC5G95unsRsXA/zh-cn_image_0000002382054969.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A2C22F40BEA892FF7D9D747BEC2CA3A14A58293DC01CD7EDF13D7181B65755B)

进一步跟进其他数据，发现在温控保护前GPU频率也一直处于满负荷状态，具有可进一步优化的空间：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/sf3E1oO9RzmhCOSDX3_-gw/zh-cn_image_0000002348454256.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=76A226C62790D7371BFCADF80870EC349758BFF314A81B00DB485447FECE6572)

通过游戏性能调优工具，有效地帮助CP定位到游戏在某段场景下Overdraw过高导致的掉帧问题，以及在高画质战斗场景下存在的高GPU负载高功耗问题，帮助CP在游戏上线前针对性地采取优化措施。

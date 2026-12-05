---
title: "内存分析数据筛选"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-insight-session-allocations-data-filtering
fileName: ide-hmos-insight-session-allocations-data-filtering
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 优化应用性能 > 基础内存分析：Allocation分析"
updated: "2026-11-28 01:35:44"
---
# 内存分析数据筛选

Allocation分析过程中提供多种数据筛选方式，方便开发者缩小分析范围，更精确地定位问题所在。

#### 通过内存状态筛选

在Allocation分析过程中，对Native Allocation泳道的内存状态信息进行过滤，便于开发者定位内存问题。

在**Native Allocation**泳道的**Statistics**区域左上方的下拉框中，可以选择过滤内存状态：

- All Allocations：详情区域展示当前框选时间段内的所有内存分配信息。
- Created & Existing：详情区域展示当前框选时间段内分配未释放的内存。
- Created & Released：详情区域展示当前框选时间段内分配已释放的内存。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/tg25y6RYTd2NZQXmtEjsUw/zh-cn_image_0000002820680911.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF70057DC002C2E3FA07C7EF18C6E0C9383F0025033AC85554E256DFED64B839)

#### 通过统计方式筛选

在**Native Allocation**泳道的**Statistics**页签中，可以打开**Native Size**选择统计方式以过滤统计数据：

- Native Size：详情区域按照对象的原生内存进行展示。
- Native Library：详情区域按照对象的so库进行展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/Y_hCFF6SQbChzGrbo0sLVQ/zh-cn_image_0000002820680907.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=F20B42D906E934CBACA29C991C4D8E45C2A813E291E1FA16E497DC242715AB89)

#### 通过搜索筛选

在**Native Allocation**泳道的页签中， 根据界面提示信息输入需要搜索的项目，可定位到相关内容位置，使用搜索框的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/dPELd9riSSmyP0O-5Ol29w/zh-cn_image_0000002820720913.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D4E2CDEA4F40AA6BD65C4839BA3E861A455897B4E501FA91478465BEF1A3273)按钮可依次显示搜索结果的详细内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/iv38VP-dQ5KG_8oRTidNEA/zh-cn_image_0000002792000948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=137D9E9A4398FDFFB31BB9D17F0B1BF351EAED2DE8B02E2A8D0634EB561479D2)

#### 筛选内存分配堆栈

在Native Allocation泳道的Call Trees页签中，可以通过**Call Trees**和**约束条件**选择框来筛选和过滤内存分配栈。

Call Trees选择框包含两种过滤条件：

- 按分配大小分离：在内存分配栈完全相同的情况下，会按照每次分配栈申请的内存大小将栈分开；
- 隐藏系统堆栈：隐藏内存分配栈中的系统堆栈。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/ya0OzBIMRl6VZagWq1b3sA/zh-cn_image_0000002792000944.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F898540F9B4CB7351E9D0772B46EA8D0917BE73946BD4366F3779FC843618C6)

**约束条件**选择框也包含了两种过滤条件：

- Count：根据指定的内存申请次数过滤内存分配栈信息；
- Bytes：根据指定的内存申请大小过滤内存分配栈信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/3BsEmLAiR8O_UH_KbJ2FrA/zh-cn_image_0000002791840972.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=5140A8764B59EF87D5AF2D9A6345FB981D5C0FC25F4B9E55F2922770631AD6C2)

在Call Trees页签的More区域，单击**Heaviest Stack**旁的隐藏按钮可以单独控制是否显示More区域最大内存分配栈中的系统堆栈。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/3i4hEELfQ8WcHilgbA9JgA/zh-cn_image_0000002820720911.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B4F3F11F6E53216F5FE6C60C29F1C1F6129D35D2628EE4CC53DA259C73EAE7D)

在Call Trees页签，可以通过右上角的**火焰图**切换到火焰图视图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/7dbqHnosQYG3Loc-mznAlg/zh-cn_image_0000002791840976.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=19FB552B4716FE8317D7AB703A800D65E44B817C70AE88C563B254A1CD046FB4)

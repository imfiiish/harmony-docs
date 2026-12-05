---
title: "内存分析数据筛选"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-allocations-data-filtering
fileName: ide-insight-session-allocations-data-filtering
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能 > 基础内存：Allocation分析"
updated: "2026-11-28 01:33:08"
---
# 内存分析数据筛选

Allocation分析过程中提供多种数据筛选方式，方便开发者缩小分析范围，更精确地定位问题所在。

#### 通过内存状态筛选

从DevEco Studio 6.0.2 Beta1版本开始，支持对Native Allocation泳道、Graphic Memory泳道的内存状态信息进行过滤。

从DevEco Studio 6.1.0 Beta1版本开始，支持对All Heap & Anonymous VM泳道、All Heap泳道、All Anonymous VM泳道、System Resources泳道、Graphic Memory泳道的内存状态信息进行过滤，便于开发者定位内存问题。

在详情区域左下方的下拉框中，可以选择过滤内存状态：

- All Allocations：详情区域展示当前框选时间段内的所有内存分配信息。
- Created & Existing：默认选中，详情区域展示当前框选时间段内分配未释放的内存。
- Created & Released：详情区域展示当前框选时间段内分配已释放的内存。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/yDJfZlaBSyqFDHnahtmw9A/zh-cn_image_0000002821823829.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=18F99F8C4E89C528D038A648A9B8FA12AC2C76E4BB15454338353CF4FD99094B)

#### 通过统计方式筛选

在All Heap & Anonymous VM泳道、All Heap泳道、All Anonymous VM泳道、System Resources泳道、Graphic Memory泳道的**Statistics**区域，可以打开**Native Size**选择统计方式以过滤统计数据：

- Native Size：详情区域按照对象的内存进行展示。
- Native Library：详情区域按照对象的so库进行展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/HDlSy4oCQSaxv0EIZRP5OQ/zh-cn_image_0000002792863918.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=15AB0B413AF62885E38787598E7A9B00F70EAD8583B6919434D8F013AAC45875)

#### 通过so库名筛选

非统计模式下，在All Heap & Anonymous VM泳道、All Heap泳道、All Anonymous VM泳道、System Resources泳道、Graphic Memory泳道的**Allocations List**区域，可以单击**Click to choose**选择要筛选的so库以过滤出与目标so库相关的数据：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/EiX_ZijwSQ-SBhoServf3Q/zh-cn_image_0000002793023870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD900F7781907C320E30EF4271DF2B50669703A15F55B5BA00C58ACEBBA87B78)

#### 通过搜索筛选

在All Heap & Anonymous VM泳道、All Heap泳道、All Anonymous VM泳道、System Resources泳道、Graphic Memory泳道的页签中， 根据界面提示信息输入需要搜索的项目，可定位到相关内容位置，使用搜索框的<、>按键可依次显示搜索结果的详细内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/SSF-_G8mS7aIyMHjOpVf1g/zh-cn_image_0000002792863922.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=5976334F2C5F2CAF5A987F23772ECB25A8AF209E3D22F8015B2D455478E16184)

#### 筛选内存分配堆栈

在All Heap & Anonymous VM泳道、All Heap泳道、All Anonymous VM泳道、System Resources泳道、Graphic Memory泳道的Call Trees页签中，可以通过底部的**Call Trees**和**Constraints**选择框筛选和过滤内存分配栈。

Call Trees选择框包含两种过滤条件：

- Separate by Allocated Size：在内存分配栈完全相同的情况下，会按照每次分配栈申请的内存大小将栈分开；System Resources泳道中不包含该过滤条件；
- Hide System Libraries：隐藏内存分配栈中的系统堆栈。

**Category**字段表示函数调用类型，将调用栈类型归类如下：

- ArkTS：程序正在执行ArkTS代码；
- NAPI：程序正在执行的NAPI代码；
- Native：程序正在执行的Native代码；
- Native(G)：程序正在执行的Native代码所申请的Global Handle对象，DevEco Studio 6.1.0 Beta2版本新增；
- Native(L)：程序正在执行的Native代码所申请的Local Handle对象，DevEco Studio 6.1.0 Release版本新增；
  其中每一个类型的亮色和灰色分别代表开发者和系统的代码。其中，亮色代表开发者自定义的代码，灰色代表直接使用系统中代码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/Bv2xO6uQSuKp5pKAxbnP5g/zh-cn_image_0000002821823821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7F7DFF43739DACB7BD42702F8F2AE96C1B6FD464F5C1FF750987696C149FBEC)

Constraints选择框也包含了两种过滤条件：

- Count：根据指定的内存申请次数过滤内存分配栈信息；
- Bytes：根据指定的内存申请大小过滤内存分配栈信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/OTguAU3OS1uiEb_ah-K-YA/zh-cn_image_0000002821743825.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=34266F4959D9F731C22C6FD67FE41BEAAC2A7CA34AC3AF7EC16EB39F17FADC53)

在Call Trees页签的More区域，单击**Heaviest Stack**旁的隐藏按钮可以单独控制是否显示More区域最大内存分配栈中的系统堆栈。System Resources泳道中不包含Bytes字段。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/RpYGMXbHT4aQywNeOhGkSQ/zh-cn_image_0000002821743819.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=89753E76C1D489EC41BE6B7770EB4ECE25E2EC1B833A49D62941FCF7C43869A9)

在Call Trees页签，可以通过底部的**Flame Chart**切换到火焰图视图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/pyl_TmN8RjG9LJSFUe6E9w/zh-cn_image_0000002821743817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=6731CC64DCFC7B2D8DA2868140F8687C5D59E64EA155642C07D6DCB027BE0112)

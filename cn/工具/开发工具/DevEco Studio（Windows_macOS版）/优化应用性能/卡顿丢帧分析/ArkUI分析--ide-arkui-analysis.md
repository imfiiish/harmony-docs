---
title: "ArkUI分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-analysis
fileName: ide-arkui-analysis
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能 > 卡顿丢帧分析"
updated: "2026-11-28 01:33:05"
---
# ArkUI分析

#### 功能介绍

ArkUI模板用于定位由于组件耗时、页面布局、状态变量更新导致的卡顿问题。常见场景包含：布局嵌套过多引起的性能问题；数据结构设计不合理，应用使用一个较大的Object，在更新时，只更新某些属性，导致其他没变化的属性也会更新，产生冗余刷新；父组件中的子组件重复绑定同一个状态变量进行更新；未正确使用装饰器，如错误使用@Prop传递一个大的对象进行深度拷贝等。

ArkUI模板支持的泳道包括：APP Frame、ArkUI Component、ArkUI State、ArkTS Callstack、Callstack、CPU Core、Process。本文介绍ArkUI Component、ArkUI State泳道，其他泳道的详细信息请参考对应模板内容。

- APP Frame泳道的介绍请参考Frame分析。
- ArkTS Callstack、Callstack泳道的介绍请参考基础耗时：Time分析。
- CPU Core、Process泳道的介绍请参考CPU活动分析。

任务分析前，需创建ArkUI分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)，或在[会话区](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-session)选择**Open File**，导入历史数据。

#### 查看组件绘制耗时

开发者通过**ArkUI Component**泳道可以直观感知组件绘制频率、耗时等统计情况。

1. 在时间轴上拖拽鼠标选定要查看的时间段。
2. **Summary**区域展示录制时段内自定义组件以及系统组件的绘制统计情况，包括绘制次数、总耗时、最小耗时、平均耗时、最大耗时、耗时标准差。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/ehWYAgDiTzqIXsEgFakbpw/zh-cn_image_0000002821742519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=3492F92ABDE6763ED547CB6AEE264669B51FF3EBAA330EF096100FBDF864D6F3)
3. **Details**详情区域可以查看按照时间线排序的组件详情，同时**More**区域展示以该组件为根节点的组件树信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/ADVKEwFYQ5ywdiVapxiypw/zh-cn_image_0000002792862602.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0376553C3066B39E401B76EBBE808CAF12A5AB12D65780B1DDD68363DB28D15)
4. 点选ArkUI Component泳道中的条块，会打开**Slice Detail**区域，点击Slice Detail中的Name支持跳转至对应Process子泳道并选中trace信息，**More**区域展示以该组件为根节点的组件树信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/qnYXDiEcTIWssF-mSdDvOQ/zh-cn_image_0000002792862604.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF1173F78E0BC2FFF74D790A91F37B73EAB9A91B9F3AC40162BF483669004F52)
  由于隐私安全政策，已上架应用市场的应用不支持录制ArkUI Component泳道。

#### 查看状态变量变化

1. 点击**ArkUI State**泳道，可在下方数据区查看录制过程中发生的状态变量变化。
  - Summary区域可查看状态变量名称、变化次数、状态变量类型、所属组件和所属类。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/Yo5kYYMeRmObzKap-0bG9w/zh-cn_image_0000002793022574.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=18DF70084170D10A0856C8F262984444AA58E925E4322BF219E071417E4CBFF1)
  - Current Value区域以时间顺序展示状态变量变化，Current Values列展示变化后的值。选择Current Value中某一个数据，泳道区域将以虚线展示其时间位置，右侧More区域展示该状态变量影响的组件关联关系。打开页面下方的Delivery Chain开关，该状态变量影响的组件关联关系将以图形展示。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/gx-OC6u2R0CDai_C6ZR_sg/zh-cn_image_0000002793022580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=9567427554CEF89562775E26CFA3B5CFEB4ED189B1D51D57AEC2C68EC9EBEB24)
2. 定位到可能造成卡顿的状态变量变化时间点，框选对应时间段，选择**ArkUI Component**泳道查看对应组件刷新时间。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/HGNTLxRaTHmKIO9v4M5oEQ/zh-cn_image_0000002821822515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8D1928B95B6A4432F3B8CB6239DADBBF15BB80E1572C7FC0A54DBDC3E46CA8D)

- 由于隐私安全政策，已上架应用市场的应用不支持录制ArkUI State泳道。

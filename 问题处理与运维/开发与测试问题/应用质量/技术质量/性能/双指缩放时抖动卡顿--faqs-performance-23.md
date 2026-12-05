---
title: "双指缩放时抖动卡顿"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-23
fileName: faqs-performance-23
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 性能"
updated: "2026-10-27 03:19:59"
---
# 双指缩放时抖动卡顿

#### 问题现象

在双指缩放应用内页面或图片时，缩放的动效卡顿不流畅。

#### 背景知识

- ArkUI Inspector：DevEco Studio提供的布局分析工具，可用于查看应用在真机上的UI显示效果，能够快速分析定位状态变量、组件嵌套层次、UI界面布局存在的问题等。
- DevEco Profiler：集成在DevEco Studio中的性能调优工具，提供场景化的性能调优功能体验，目前版本提供六大特性解决快速定界、效率提升、内存分析、内核分析和卡顿分析等问题，帮助应用开发者定位到问题代码，具体可参考调优工具简介。
- 屏幕刷新率：每秒钟屏幕会刷新的次数，120Hz是一秒内刷新120次，平均一次耗时8.33ms。

#### 问题定位

1. 使用DevEco Profiler中的Frame模板抓取双指缩放过程中的Trace，在UserEvents泳道可以看到手指操作事件的开始和结束时间，以此框定分析问题的范围。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/hN2ljST2T6-y_9kCEPUkRA/zh-cn_image_0000002628555060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=75593B481A93780A185271963211870732C5EC6F433A875DAC2E5697728A2A7F)
2. 在render_service线程中根据H:PreferredFrameRate获取当前屏幕刷新率为90Hz，根据背景知识中【屏幕刷新率】换算得平均单次刷新耗时11.11ms。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/3Ss33b1BS-m8f_WYOujy0g/zh-cn_image_0000002628395156.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=23E37C3CC2E2032D10D67BDFAAF3B6D1111B4BC2312EDE98140D42857C1F8EF8)
3. 查看Frame泳道应用包名线程是否有标红的掉帧点。
  - 有标红掉帧点，查看对应时间范围应用包名泳道的应用包名子线程Trace，可以看到单次ReceiveVsync（接收Vsync信号）耗时70ms左右，远超步骤1中换算得出的11.11ms，说明此时在多次屏幕刷新时页面信息没有更新，在视觉上体现为卡顿丢帧。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/l6pypq9hQSqhWopPCP5bag/zh-cn_image_0000002658914383.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=6152E63DAD153A50433DAFFF0BDF600D6BBDB71CAEB28CB89D7E365C3CA7B23A)
    根据H:ViewPU.viewPropertyHasChanged xxx isValidate 0耗时53.8ms可以判断具体原因为状态变量更新时执行耗时操作导致此次ReceiveVsync（接收Vsync信号）耗时过长。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/3Es4jAuqRaC4bT1OelfBsA/zh-cn_image_0000002658794425.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=03224E3D379D1A4A9D129870EDF80F3ADF1F6E790B95D7BB5704DD46ABEFF054)
  - 没有标红掉帧点，需要对相关组件绘制渲染的频率进行分析。通过ArkUI Inspector抓取对应页面布局，得知使用的是Canvas组件。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/illcWmYdR1WnuwUSB6LMwQ/zh-cn_image_0000002628555062.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1B60D5C81D320205E8095BBE761972B3B2BC2FE8A4BED023CA88F7795847745)
    在Frame模板分析结果的上方搜索框中根据关键字H:FrameNode[Canvas][id:组件ID]::RenderTask搜索Canvas组件渲染的频率，可以看到每次渲染间隔在25ms左右，通过计算可得出应用侧渲染该组件的频率为40Hz左右，不到当前屏幕刷新率90Hz的一半，因此在双指缩放过程中有明显抖动卡顿现象。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/69RFXLzZRV-U-CsR-iASLA/zh-cn_image_0000002628395158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=B05681FEBBE643D3E2C57F966C9AAD879AD3F3D186987B3DDFC6F105F96E4D0F)

#### 分析结论

- 状态变量更新时执行耗时操作导致单次接收Vsync信号耗时超过一帧绘制时间，因此双指缩放时卡顿丢帧。
- 应用组件渲染的频率远低于屏幕刷新率导致双指缩放时抖动卡顿。

#### 修改建议

- 优化状态变量更新逻辑，避免在更新时执行耗时操作。
- 参考GPU后端Canvas的创建与显示，创建GPU后端Canvas，提高绘制性能，减少卡顿。

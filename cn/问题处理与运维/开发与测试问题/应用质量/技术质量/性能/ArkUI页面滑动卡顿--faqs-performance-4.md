---
title: "ArkUI页面滑动卡顿"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-4
fileName: faqs-performance-4
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 性能"
updated: "2026-10-27 03:19:51"
---
# ArkUI页面滑动卡顿

#### 问题现象

用户通常会滑动应用页面来查看当前不可见的内容，比如视频类、新闻类应用。为了保证有良好的用户体验，在滑动页面时期望看到页面流畅滑动，然而实际会存在滑动卡顿的现象，导致用户对应用程序的整体评价下降。

#### 背景知识

- 屏幕刷新率：显示设备每秒钟更新屏幕内容的次数，其决定了Vsync信号周期，120Hz对应8.33ms，90Hz对应11.11ms，60Hz对应16.67ms。
- Vsync信号：垂直同步信号，设备的屏幕通过固定频率发送Vsync信号来控制每一帧绘制操作的时机。
- 在HarmonyOS中，图形系统采用统一渲染模式，遵循典型流水线模式。在渲染流程中，应用侧首先响应消费者的屏幕点击等输入事件，处理完成后提交给Render Service。Render Service协调GPU等资源处理，最终将图像送到屏幕上显示，整个流程应用侧和Render Service侧都可能出现卡顿，导致最终用户观察到丢帧，具体可看渲染流程。
- Trace：一种用于追踪应用程序在运行时的性能和行为的文件，它是通过调用系统提供的Trace类的方法来记录应用程序的操作。通过Trace文件能够分析应用程序运行时各阶段的耗时情况，查看Trace文件可使用Smartperf_Host。
  页面滑动相关Trace关键字如下：
  | 关键字 | 说明 |
  | --- | --- |
  | H:APP_LIST_FLING | 手指按下开始拖动到抬手后的惯性滚动及最后尾动效的抛滑全过程，用于标记应用页面滑动。 |
  | H:PreferredFrameRate | 屏幕刷新率，在render_service泳道中。 |
  | H:ReceiveVsync | 接收Vsync信号。 |
  | H:FlushDirtyNodeUpdate | 刷新标脏的组件，当状态变量变化时，比如宽度和高度，组件需要重新布局刷新。 |
  | H:CustomNodeUpdate 组件名 | 组件刷新，当状态变量变化时触发。 |
  | H:CreateTaskMeasure[组件名][self:组件ID][parent:父组件ID] | 创建组件的测量任务，确定组件的宽、高。 |
  | H:CreateTaskLayout[组件名][self:组件ID][parent:父组件ID] | 创建组件的布局任务，确定组件的位置。 |
  | H:SendCommands | 发送指令，通知图形侧进行渲染。下方H:MarshRSTransactionData表示提交渲染数据给渲染服务。 |
  | H:HandleOnAreaChangeEvent | 处理组件区域变化事件，组件的大小、位置发生时触发。 |
  | H:HandleVisibleAreaChangeEvent | 处理可见区域变化事件，组件可见面积（即组件在屏幕显示区的面积，只计算父组件内的面积，超出父组件部分不会计算）与组件自身面积的比值与设置的阈值接近时触发。 |
  | H:LazyForEach predict | LazyForEach预处理。 |
  | H:List predict | List预处理。 |
  | H:Builder:BuildLazyItem | 构建LazyItem。 |
  | H:CustomNode:BuildItem[组件名][self:组件ID][parent:父组件ID] | 构建自定义组件。 |
  | H:ExecuteJS | 运行ArkTS业务逻辑 |
  | H:ViewPU.viewPropertyHasChanged 组件名 状态变量名 N | 状态变量更新，N表示该状态变量更新后影响的组件数量。该Trace关键字需要运行hdc shell param set persist.ace.debug.enabled 1命令然后重启应用才能生效。 |
- DevEco Profiler提供实时监控（Realtime Monitor）能力，提供全方位的设备资源监测，覆盖系统事件、异常报告、CPU占用、内存占用、实时帧率、GPU使用率、能耗以及网络流量消耗等多个维度的数据，帮助识别性能瓶颈，定界问题所在，提高解决问题的效率，相关内容可看性能调优工具简介。

#### 问题定位

1. 使用SmartPerf抓取或打开问题场景Trace文件，通过滑动Trace点H:APP_LIST_FLING确定应用滑动操作区间。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/j8FKBV53RlmCHc58-g61LQ/zh-cn_image_0000002658914265.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE8B8FC0268332B7A5FA8D65F840EB93DF29558A9C411EC30172F3E5C8ED8445)
2. 确定滑动区域内卡顿点。
  针对不同屏幕刷新率，Vsync信号的周期不同，120Hz对应8.33ms，90Hz对应11.11ms，60Hz对应16.67ms，滑动卡顿问题需要先确定Vsync信号的周期。
  查看滑动操作区间内的屏幕刷新率（找到render_service泳道中H:PreferredFrameRate对应的位置），如下图为120Hz，则在滑动区间内应用主线程接收Vsync信号周期（两个Vsync信号的起始点之间的间隔时间）为8.3ms，超出8.3ms的地方为卡顿点，需要分析排查其中耗时部分。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/GDiR8P3oQj-DFDSDFiddHA/zh-cn_image_0000002658794313.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=6526EE64E6D2A257AB3F5F3DCDAA96A2ECA0EDEFA8EE8724A00837E8351EBEDC)
3. 卡顿点可能存在以下情况：
  - 应用执行耗时操作：
    应用在两侧接收Vsync信号处理存在长时间的Running，如下图所示，此处应用在执行耗时操作，会导致卡顿。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/x1rp2NGyRaydL91W5ONMrw/zh-cn_image_0000002628554948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=87F842DD1D5DCBDD20A182A7ECBBCE561853F6181B14FC8127E258E4AEC410B8)
  - 应用执行耗时的ArkTS业务逻辑：
    如下图所示，应用在接收Vsync信号处理时耗时20.1ms，远远超出了8.3ms，耗时主要在H:ExecuteJS，运行ArkTS业务逻辑。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/d9CXACs8QZOZRN5bdBrbMg/zh-cn_image_0000002628395048.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=69793F366BFF5071C31BDE08EAB55C8994657DE0CD0AEFE0F199BD7175403258)
  - 应用组件复杂，测量、布局耗时：
    如下图所示，应用在接收Vsync信号处理时耗时10ms，超出了预期时间8.3ms，耗时主要集中在组件ListItem测量部分。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/yPt4p-N0R-CweV1oV6-10g/zh-cn_image_0000002658914267.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D85BD33F585883582347C5365C0B1A32BD121D43345D054D18893A1B6C510BF)
    使用ArkUI Inspector工具查看该组件的层级，可看到该组件层级达到了10+，组件层级较多。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/WkHu18qQTYi7jEu2TSPqDQ/zh-cn_image_0000002658794315.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1AC89017CB5DC124A119F84F54E1076BF923E863392DF5CFF98CE289C6779F3)
  - 应用以独立的帧率绘制更新UI页面：
    如下图所示，应用在接收Vsync信号处理时耗时14.3ms，超出了预期时间8.3ms，耗时主要集中在H:DispatchDisplaySync，推测应用进行了降帧率。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/klRcWwG4RLuVHS0mc0B20Q/zh-cn_image_0000002628554950.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C618A6A3CA5C77C2CD11AF0DB2141B8A4ED0AB314795FB2CC8D28DD9F60358F)
    可以使用DevEco Profiler [Frame分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-frame)工具抓取该过程Trace信息，查看DispatchDisplaySync部分应用的调用栈，如下图可看到耗时集中在应用so文件的帧回调函数，应用有[请求自绘制内容绘制频率](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/displaysync-xcomponent)，该频率较低导致滑动卡顿问题。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/04XZxW9HR2yF9Idae0GeDQ/zh-cn_image_0000002628395050.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=61408B97A9AA0BBF5617F3E1851EF8752FB1E2FC797A8229B8613F0C72F349D3)
  - 滑动期间binder调用过多：
    如下图所示，应用接收Vsync信号的周期超过90ms，远大于预期的11.11ms，耗时主要集中在大量binder调用。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/gW9mHp6AS1Sq_muwAgPvGA/zh-cn_image_0000002658914269.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C2F4E5775F2BA6B800F060EDB9065F8AD683C327864CDBE11150E093FAF72E6)
  - 状态变量变化，组件更新耗时多：
    如下图所示，应用在接收Vsync信号处理时耗时10.1ms，超出了预期时间8.3ms，耗时主要集中在H:FlushDirtyNodeUpdate，状态变量变化，组件更新耗时多。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/-KbW_-cWQrmTUxIST0f40A/zh-cn_image_0000002658794317.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=41F672B28AFCB158898702EB44751FE38D6F6D0771043DF0C8FB20B2C4C89454)
    查看滑动过程中Trace信息，发现有大量状态变量更新、节点刷新，同时在日志中可以看到有大量State variable 'xxx' has changed during render日志打印，这是由于组件渲染绘制时有更新状态变量，一直触发节点刷新，导致滑动卡顿丢帧问题。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/QOzTwCiEQvKAIJsNlymPZg/zh-cn_image_0000002628554952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E94380EE899224304A4207E3DDCBE4909370F136188EE0606982864BEB17703)
    ```
    11889-11889  C03947/com.exam...AceStateMgmt com.examp...lication  E     [(100000:100000:scope)] FIX THIS APPLICATION ERROR:  @Component 'XXXXXX'[11248]: State variable 'XXXXXX' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
    11889-11889  C03947/com.exam...AceStateMgmt com.examp...lication  E     [(100000:100000:scope)] FIX THIS APPLICATION ERROR:  @Component 'XXXXXX'[11248]: State variable 'XXXXXX' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
    11889-11889  C03947/com.exam...AceStateMgmt com.examp...lication  E     [(100000:100000:scope)] FIX THIS APPLICATION ERROR:  @Component 'XXXXXX'[11248]: State variable 'XXXXXX' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
    11889-11889  C03947/com.exam...AceStateMgmt com.examp...lication  E     [(100000:100000:scope)] FIX THIS APPLICATION ERROR:  @Component 'XXXXXX'[11248]: State variable 'XXXXXX' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
    11889-11889  C03947/com.exam...AceStateMgmt com.examp...lication  E     [(100000:100000:scope)] FIX THIS APPLICATION ERROR:  @Component 'XXXXXX'[11248]: State variable 'XXXXXX' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
    11889-11889  C03947/com.exam...AceStateMgmt com.examp...lication  E     [(100000:100000:scope)] FIX THIS APPLICATION ERROR:  @Component 'XXXXXX'[11248]: State variable 'XXXXXX' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
    11889-11889  C03947/com.exam...AceStateMgmt com.examp...lication  E     [(100000:100000:scope)] FIX THIS APPLICATION ERROR:  @Component 'XXXXXX'[11248]: State variable 'XXXXXX' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
    11889-11889  C03947/com.exam...AceStateMgmt com.examp...lication  E     [(100000:100000:scope)] FIX THIS APPLICATION ERROR:  @Component 'XXXXXX'[11248]: State variable 'XXXXXX' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
    ```
  - List组件多次测量布局：
    如下图所示，在滑动过程List组件有多次进行测量布局，测量布局耗时较多导致滑动卡顿。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/V4aLzgJjRXOCWPYnn1E5cg/zh-cn_image_0000002628395052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=5348F63863205F5C04CE927D0526B424869B19EDADEF98A49074480DA7CF53CC)

#### 分析结论

ArkUI页面滑动卡顿的原因有：

- 应用执行耗时操作。
- 应用接收Vsync信号处理时执行耗时的ArkTS业务逻辑。
- 应用组件复杂，在测量、布局时耗时较多。
- 应用请求自绘制内容绘制频率，该频率远低于120Hz。
- 应用滑动期间binder调用过多导致长时间sleeping。
- 应用在组件渲染绘制时更新状态变量，一直触发节点刷新。
- List组件有多次进行测量布局，测量布局耗时较多。

#### 修改建议

- 优化处理逻辑，减少不必要的流程，或者使用多线程能力将该耗时操作迁移到子线程中。
- 在接收Vsync信号处理时减少其中耗时逻辑或移到其他流程中处理。
- 组件嵌套优化，避免冗余的嵌套或者使用扁平化布局来优化嵌套层次。
- 提高自绘制内容绘制频率。
- 减少binder调用或将相关调用迁移到子线程中。
- 在组件渲染绘制时不更新状态变量。
- 在滑动过程尽量避免多次更新List组件的数据，采用LazyForEach：数据懒加载，定义合理的键值生成函数，数据更新时才刷新页面，使用自定义组件复用避免重复创建和销毁。

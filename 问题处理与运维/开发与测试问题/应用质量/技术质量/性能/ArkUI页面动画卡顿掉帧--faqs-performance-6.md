---
title: "ArkUI页面动画卡顿掉帧"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-6
fileName: faqs-performance-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 性能"
updated: "2026-10-27 03:19:53"
---
# ArkUI页面动画卡顿掉帧

#### 问题现象

动画运行时存在不流畅、掉帧的现象。

#### 背景知识

- 屏幕刷新率：显示设备每秒钟更新屏幕内容的次数，其决定了Vsync信号周期，120Hz对应8.33ms，90Hz对应11.11ms，60Hz对应16.67ms。
- Vsync信号：垂直同步信号，设备的屏幕通过固定频率发送Vsync信号来控制每一帧绘制操作的时机。
- 下图为90Hz刷新率的渲染流程，首先应用侧在收到Vsync信号后会响应用户的屏幕点击等输入事件，确定UI元素的位置、大小、资源、动效属性等，提交绘制指令给渲染服务(Render Service)，渲染服务会根据绘制指令进行相应的图形计算和渲染操作，将渲染结果写入到帧缓冲区（存储用于显示器输出的图像数据）中，将数据送到屏幕上显示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/MOth_26kTFiM8mXp8u944A/zh-cn_image_0000002628554956.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=402CE87386B3176BEA82B2311C3907DDAF46F5F0681F7A09730422823E329A84)
  按上述流程中，应用侧和Render Service侧都可能因为处理时间较长，超过了Vsync信号周期，导致界面送显的频率低于屏幕刷新率，出现卡顿丢帧的情况。前者可能是应用业务逻辑、组件复杂，执行耗时逻辑等导致，后者可能是界面结构过于复杂、GPU负载过大等导致。
  1. 应用卡顿导致丢帧的故障模型：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/Z0pG22YqR_GgmmyKZdNHsg/zh-cn_image_0000002628395056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E07CCDDDE32A75348E47E3EA3F41BB3489D1A68EA2AC67215A1A909684E18D6)
  2. Render Service卡顿导致丢帧的故障模型：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/5FRZ_F7yS3OCYiEXfvn3Yg/zh-cn_image_0000002658914277.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE7C3692E83DF2879B1D87B47E2E7C287CE71BBD5E1B00863C57FF7BDC2255E4)
- Canvas组件可以用于绘制静态图形，还可以通过不断更新图形来创建动画效果。通常可以通过以下步骤实现动画效果：
  1. 设置定时器：使用定时器（如setTimeout或setInterval）来定期更新画布的内容。
  2. 更新图像：在定时器的回调函数中，更改画布上的图像或图形元素的位置或其他属性，以反映动画的变化。
  3. 重新绘制：每次更新属性后，重新绘制整个场景或仅更新部分图像，显示新的状态。
- XComponent组件是一种渲染组件，可用于EGL/OpenGLES和媒体数据写入，其在独立线程中完成绘制，避免影响应用主线程性能，通常用于在开发中满足较为复杂的自定义渲染需求，例如地图、相机预览流的显示和游戏画面的渲染。
- Trace文件是一种用于追踪应用程序在运行时的性能和行为的文件，它是通过调用系统提供的Trace类的方法来记录应用程序的操作。通过Trace文件能够分析应用程序运行时各阶段的耗时情况，查看Trace文件可使用Smartperf_Host。
  动画、绘制相关的Trace关键字如下：
  | Trace关键字 | 说明 |
  | --- | --- |
  | H:ReceiveVsync | 接收Vsync信号。 |
  | H:RSModifierManager Draw num | 组件属性变更产生的绘制，如果num不变，持续绘制可能和动画组件的属性变更有关。 |
  | H:RSModifier::Draw | 单个组件由于属性变更产生的绘制。 |
  | H:SendCommands | 发送指令，通知图形侧进行渲染，该Trace信息下方存在H:MarshRSTransactionData表示应用有推送绘制指令相关的数据给图形侧。 |
  | H:FlushDirtyNodeUpdate | 刷新标脏的组件，当状态变量变化时，比如宽度和高度，组件需要重新布局刷新。 |
  | H:HandleOnAreaChangeEvent | 处理组件区域变化事件，组件的大小、位置发生时触发。 |
  | H:JSAnimateTo | 应用调用[animateTo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto)触发ArkUI动效。 |
  | H:FrameNode[组件名][id:组件Id号]::RenderTask | 执行组件的渲染任务。 |
  在Trace中可以通过框选渲染服务（render_service）主线程Trace信息查看被框选的这段时间内的平均帧率，如下图所示，平均帧率为120fps。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/3-ziXx-oSbOvAclXZSDfpA/zh-cn_image_0000002658794323.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BDC9ABAE07B2B142D11207AF516AAB5695A858ECDF9198E7A50E7CFFAF7AEBF)
- DevEco Profiler目前是集成在DevEco Studio中的性能调优工具，提供场景化的性能调优功能体验，目前版本提供六大特性解决快速定界、效率提升、内存分析、内核分析和卡顿分析相关问题，帮助应用开发者定位到问题代码，更多详细内容可查看使用Profiler进行性能调优。
  [Time分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-time)是DevEco Profiler提供的应用基础耗时分析工具，可以查看应用执行的ArkTS代码以及相应耗时。

- ArkUI Inspector是DevEco Studio提供的布局分析工具，可用于查看应用在真机上的UI显示效果，能够快速分析定位状态变量、组件嵌套层次、UI界面布局存在的问题等。

#### 问题定位

1. 使用Smartperf抓取动画卡顿场景的Trace信息，找到查看render_service泳道中的H:PreferredFrameRate子泳道确认问题场景屏幕刷新率，如下图中屏幕刷新率为120Hz，则Vsync信号周期为8.3ms。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/GflNl7dkT6KSqPisR93AyA/zh-cn_image_0000002628554958.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBB99B8C72F212FD3AB253BF007D625674C076F991CE88394C389260D4DDC599)
2. 找到render_service泳道中的render_service子泳道，框选问题场景中的Trace信息确认该过程绘制帧率，如下图为25.6fps，绘制帧率远小于屏幕刷新率。根据H:ReceiveVsync关键字在Slices页中查看相关Trace信息，发现render_service线程在接收Vsync信号处理时耗时最多为7.6ms，未超出8.3ms，因此render_service未出现卡顿，推测是应用进程问题导致卡顿丢帧。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/_tqy62f2Qvm6JSdbU5pICg/zh-cn_image_0000002628395058.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=50B197DB6B012354FCA47B6F22DD04BF53E003701BBCE97BADA5506E1EC243EE)
3. 找到应用主线程泳道，根据H:MarshRSTransactionData关键字查看应用发送绘制相关数据给图形服务进程的频率，如果发送绘制指令相关数据的周期大于Vsync信号周期，则是应用进程发送绘制指令较慢导致动画卡顿。如下图中发送绘制指令相关数据周期为42.9ms左右，远大于8.3ms，需要排查应用进程发送绘制指令较慢的原因。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/cXID8w4FRw-6DigBlDGPZA/zh-cn_image_0000002658914279.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=936573021FF2B8EA6C277520700CBB16F27807B6A3B814C849A87181C84F30B6)
4. 分析H:MarshRSTransactionData关键字间应用进程Trace信息和运行状态确定应用进程发送绘制指令较慢的原因，具体如下：
  - 情况一：
    1. 如果在应用主线程两次发送绘制指令间，主线程大多数时间处于sleeping状态、应用接收Vsync信号处理耗时未大于8.3ms，如下图所示，该情况下可能是应用进程中执行动画的组件渲染周期较长，应用送帧较少导致动画卡顿丢帧。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/VFjeFa3DTjeZ1C-OWbnjPQ/zh-cn_image_0000002658794325.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E2C1B9468488F5A7F8E9DA868F695488B1BC81F9C2101553F61C86004C61E68)
    2. 使用ArkUI Inspector确认执行动画的组件的id为317，在Trace中搜索执行该组件渲染任务的Trace关键字H:FrameNode[Canvas][id:317]::RenderTask，可看到执行该组件渲染任务的周期为42.9ms左右，远大于8.3ms，可知应用动画本身帧率较低，送帧较少导致卡顿丢帧现象。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/bSZ41LmQRj-wQs0bDWx0JA/zh-cn_image_0000002628554960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AE525609F6765565BB692FDAB5CD7BC452DB8250647286E294F05C63A8C754E)
  - 情况二：
    1. 如果在应用主线程两次发送绘制指令间，应用有执行耗时操作，如下图所示中在Napi complete部分耗时长（达到44ms），该部分是由于complete回调函数或await之后业务逻辑耗时较多导致，需要排查JsGetComponent执行后的业务代码。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/IsA_4rwcSVCOWrTa0T-Yrg/zh-cn_image_0000002628395060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=70741392F58C08F8C362494DF25245D9E54B66C1EE51F64409539885803C6908)
    2. 使用DevEco Profiler Time分析Napi complete耗时原因，从Callstack泳道中的应用主线程泳道中可看到该部分耗时主要集中在应用so文件业务代码部分。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/qYU72s5SSsGOjfcSjLoRoQ/zh-cn_image_0000002658914281.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B4EC918F19BD7A864C708AE87784D64A723F0778F64C9C4DC7D4FF06D76338C)
  - 情况三：
    1. 如果在应用主线程两次发送绘制指令间，主线程大多数时间处于running状态、应用接收Vsync信号处理耗时大于8.3ms，如下图所示，该情况下是应用进程执行耗时操作导致动画卡顿丢帧。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/JeCUW9j5RJib4ArKpG8aFw/zh-cn_image_0000002658794327.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=05D1AAABF9B39C9EAE674E64F87CF4303A0601512D5829AD4A7448D96A57B0FD)
    2. 排查上图中Trace点H:ReceiveVsync下Trace信息，发现耗时较长为H:RSModifier::Draw，推测该应用是通过不断修改组件的属性值，触发绘制来实现动画效果，但没有看到组件相关的Trace关键字，因此使用Ark Inspector查看应用当前页面的组件树，发现该页面通过XComponent组件渲染显示。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/oreJx39rRzeY4Gh8rcUaLQ/zh-cn_image_0000002628554962.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6D4D1A907C641C473E754189D39AAE7D3C9CB60143236314DA79B1E0E7ACB82)
    3. 使用DevEco Profiler Time分析应用绘制时的大致流程，得知其在动画启动时首先执行了onDrawChild函数，在Canvas上绘制显示的内容，然后调用flush2Surface函数，从Canvas中读取数据传递到XComponent组件渲染，之后则不断在Canvas上绘制当前页面，从Canvas中读取数据传递给XComponent组件更新当前页面的翻页过程状态。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/8GqdJXavR5GIl2V60kJtjA/zh-cn_image_0000002628395062.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0BB259FAD82AEF6DB3B6E5B0CC8B7ECB0B776032F7F74086FC7F8DA324FDB4F)
      从上图中可看到在动画执行过程中，耗时主要在从Canvas中读取数据（12ms），超出了Vsync信号周期（8.3ms），导致动画卡顿丢帧。

#### 分析结论

ArkUI页面动画卡顿丢帧的原因有：

- 应用动画本身帧率较低，送帧较少，导致动画卡顿丢帧。
- 应用在动画期间有调用Napi接口，同时在Napi complete回调函数或await之后有耗时操作，阻塞绘制，导致动画卡顿丢帧。
- 应用在接收Vsync信号处理时执行耗时操作，发送参与动画的组件的相关渲染指令和数据给render_service较慢，导致动画卡顿丢帧。

#### 修改建议

- 提高动画帧率，增加组件的绘制频率。
- 优化Napi接口调用之后的耗时操作，可以使用多线程能力将耗时任务移到子线程执行。
- 优化耗时处理逻辑，可参考主线程耗时操作优化。对于应用使用Canvas实现动画效果，从显存中读取Canvas数据耗时较多导致无法达到动画流畅性要求的问题，在API16中提供了接口OH_Drawing_SurfaceCreateOnScreen()，能够将surface对象上的画布绘制内容直接提交给GPU处理，完成绘制内容上屏显示。

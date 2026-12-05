---
title: "视频播放页面退出时声音暂停有延迟"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-16
fileName: faqs-performance-16
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 性能"
updated: "2026-10-27 03:19:57"
---
# 视频播放页面退出时声音暂停有延迟

#### 问题现象

用户在退出视频播放页面时，视频声音会继续播放一段时间才停止。

#### 背景知识

- ArkUI Inspector：DevEco Studio提供的布局分析工具，开发者可以借助它预览真机或模拟器中的UI效果，快速定位布局层级问题，也可以观察组件属性、不同组件之间的关系等。
- DevEco Profiler：集成在DevEco Studio中的性能调优工具，提供场景化的性能调优功能体验，可以检测应用的性能指标、录制Trace信息，通过分析Trace数据能够发现代码中的性能瓶颈，进而优化性能，更多详细内容可看使用Profiler进行性能调优。

#### 问题定位

1. 首先使用ArkUI Inspector抓取视频播放页面确认当前播放页面是ArkUI页面还是Web页面。
  - ArkUI页面（如下图示例应用使用Video组件播放视频）：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/h0r3IeAYTX6r8mUZMU2xSg/zh-cn_image_0000002628395118.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=35DB905715FF994E869AE32E4C75AF0219B5ECA5AD82AF910B91B4F6DDDFA884)
  - Web页面（如下图示例应用使用Web组件显示视频页）：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/JJwluDo_TLmKYNud7KmISw/zh-cn_image_0000002658914339.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=F62CA9D41A0E5E50BAB5BFA2C71E70F4CBD4C69F6D5488447AE72B81A46B94F6)

1. 使用DevEco Profiler Frame分析工具抓取视频播放页退出时的Trace信息，根据步骤1确认的结果按以下步骤分析。
  - 视频播放页是ArkUI页面：
    展开应用主线程泳道，通过其中的子泳道H:ABILITY_OR_PAGE_SWITCH找到页面退出的部分。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/bmvJ8kObT82OOJf0iCeG1A/zh-cn_image_0000002658794387.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=3532F797413F95DA6E09290A86528ABBEA8DB5EF86C67FA1171CCBDB8138FCC7)
    在上方搜索框中输入H:AudioRenderer::Pause关键字，找到停止音频播放的部分，如果有多个H:AudioRenderer::Pause搜索结果，可通过点击搜索框右侧的箭头来找到靠近H:ABILITY_OR_PAGE_SWITCH的那一个。如下图所示可看到停止音频播放是在页面切换完成之后执行的，而应用停止音频播放时，系统侧需要时间处理，因此会有延迟。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/FSbvssvfRniNsyMgwR8WAQ/zh-cn_image_0000002628555024.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E74F611A853C10DEAEA8088B196A85A4A5C24F6D2B9F6C588A8F16C7AD43C32)
    从停止音频播放操作处看不出来是由什么触发的，但通常音频播放和停止是由应用控制的，因此可以通过查看线程的唤醒关系来确定。点击应用线程状态中的Runnable状态、查看其中WakeUp From Tid，从下图中可看到是由PlayerRequest线程唤醒的。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/6me2AVIvQVWxBHeb__qUOw/zh-cn_image_0000002628395120.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=2ECAE4033D965434041DBF4CF660AC29E296CD118794229E690531D399168D9C)
    PlayerRequest线程是属于音频服务media_service的子线程，不属于应用部分，因此继续查看该线程的唤醒线程。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/lkA--mG-SwK8-K-yhLnZJA/zh-cn_image_0000002658914341.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7CB254A31592418EEBC10D5F1434C13B319FF25F7BD749929630638DEB54063)
    通过不断查看线程的唤醒关系，最终找到唤醒线程为主线程，从下图中可看到停止音频播放时在视频页面退出过渡完成之后才执行的，而暂停音频播放需要时间，因此会出现页面退出后声音延迟暂停的问题。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/mRr2SEHHTI6t1PZvGNFnlA/zh-cn_image_0000002658794389.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=256810BC67C2ED397190414401B0C3E028E2E03E1BEF9D1375C52854BE6428AE)
  - 视频播放页面是Web页面：
    首先展开应用主线程泳道，通过其中的子泳道H:ABILITY_OR_PAGE_SWITCH找到页面退出的部分。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/rEVSwKgbS3mMRKYfotWpdQ/zh-cn_image_0000002628555026.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=625C896CFE8F3A72A5A8E3FB3C909C4FF3954017FE74F1B9E6EDCB45331AD582)
    然后确定停止音频播放的地方，Web页面音频开始播放、发送数据、停止播放时由AudioThread线程完成的，因此在应用泳道中找到AudioThread，同时通过H:RendererInClientInner::StopAudioStream关键字来确定停止音频播放的部分。从下图中可看到停止音频播放是在页面切换完成后执行的，而暂停音频播放需要时间，因此会出现页面退出后声音延迟暂停的问题。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/hUgQUP9NRUWFH-pU5T4nBg/zh-cn_image_0000002628395122.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=39ABBD3A512FB601DD2A8317F9ACF84B6CBC316B86C60E74072070290164B6FC)
    Web页面音频播放和暂停是由Web相关的线程控制，可搜索H:AudioOutputDevice::Stop关键字确认Web侧触发音频停止的地方，然后通过该线程的Runnable线程状态查看该线程的唤醒线程，可看到Web侧音频停止是由应用Web渲染线程在执行SetPageLifecycleState时触发。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/OfOxMC8lQbO8ABbDR35ZKg/zh-cn_image_0000002658914343.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=56A0DA69B6010ED03C0137BBE509F14412B5CB75A1512B405F580A71234F1A9A)
    对比SetPageLifecycleState和H:ABILITY_OR_PAGE_SWITCH，可看到SetPageLifecycleState执行在页面切换完成，由此可知页面退出后，应用Web渲染线程会更新Web页面生命周期状态，同时停止音频播放，停止音频播放是在页面切换完成后执行的，导致页面退出后声音延迟暂停的问题。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/SnylbXSbS-GSRKSQGaLjqg/zh-cn_image_0000002658794391.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A10D9B93334CC1E883B0227F4040CBE9A4D3FE5FC21B9C1E35E5C5504FC757E)

#### 分析结论

视频播放页面退出过程中，暂停音频播放是在页面退出完成后执行的，导致声音暂停有延迟。

#### 修改建议

可重写[onBackPress](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#onbackpress)，在开始退出时就停止音频播放。

- 采用Video组件播放视频：
  ```
  @Entry
  @Component
  struct VideoPage {
    controller: VideoController = new VideoController();
  
    onBackPress(): boolean | void {
      this.controller.stop();
    }
  
    build() {
      Column() {
        Video({
          src: $rawfile('sample.mp4'), // 测试需要替换成可引用到的资源
          controller: this.controller
        })
          .size({
            width: '100%',
            height: '100%'
          })
          .autoPlay(true)
      }
      .height('100%')
      .width('100%')
    }
  }
  ```
- 视频播放页面是Web页面：
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct VideoPage {
    controller: webview.WebviewController = new webview.WebviewController();
  
    onBackPress(): boolean | void {
      try {
        this.controller.stopAllMedia();
      } catch (error) {
        console.error('error: ', error);
      }
    }
  
    build() {
      Column() {
        Web({
          src: 'https://developer.huawei.com/consumer/cn/design/', // 测试需要替换成可引用到的资源
          controller: this.controller
        })
      }
      .height('100%')
      .width('100%')
    }
  }
  ```

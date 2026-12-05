---
title: "Seamless Transition of Online Short Videos"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-smooth-switching
fileName: bpta-smooth-switching
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:15"
---
# Seamless Transition of Online Short Videos

#### Overview

In short video apps, users often encounter long delays when quickly switching between videos. To solve this problem, the following solution is provided:

- The AVPlayer and the Swiper container are used for smooth switchover between short videos.
- The XComponent of the surface type is used to dynamically render video streams.
- LazyForEach is used for lazy loading, with the cachedCount attribute set to specify the cache size, and the component reuse feature is enabled for higher performance. Create and initialize the AVPlayer to the prepared phase during cold start. When a user switches short videos, a player is created asynchronously each time to prepare for the next video.

Use a pre-initialized player to begin playback when the animation starts, ensuring that the start-up delay does not exceed 230 ms.

If you use a custom playback engine instead of the AVPlayer, you can refer to this solution to achieve the best practice.

#### Final Effect

**Figure 1****Seamless transition of online short videos**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/Q8ch_UCSSOCAyd4A5i6F1Q/en-us_image_0000002824004977.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=F42324CF38A5D1459A25D63E6997387B34A4EC6A8868EDA3AA0DF195C23A4EA0)

#### Solution Overview

#### Usage Scope

This solution is applicable to scenarios where playback delay occurs during quick switching between online short videos.

#### Indicators

Timekeeping standards of playback delay

1. The delay is measured from the moment the user releases their finger from the screen after swiping until the second frame of the video appears.

2. Generally, the duration of the transition animation is set to 300 ms.

3. A prepared player is used at the start of the animation, ensuring that the playback delay is within 230 ms.

|  |  |
| --- | --- |
| Description | During video transition within an app, the video playback delay is no more than 230 ms. |
| Type | Rule |
| Applicable devices | Smartphones, foldable phones, and tablets |
| Remarks | None |

#### Scenario Analysis

#### Typical Scenarios and Solutions

**Typical scenarios**

Short video: Videos shorter than 5 minutes are used as an example.

1. During in-app swiping of videos, the video playback delay is no more than 230 ms (excluding the duration of the sliding animation).
2. The start time is when the user's finger lifts after swiping on the screen.
3. The end time is when the video content starts playing and the content changes.

**Solution**

AVPlayer

1. Lazy load
  During cold start, the first player is created, and the next video is pre-loaded when the current video is playing. (Pre-loading will increase data usage. Determine whether to develop this feature.) Use the surface type of the **XComponent** to dynamically render the video stream, and use **LazyForEach** for lazy loading. Set the **cachedCount** attribute to the specified number of cached data records, and enable the component reuse feature to achieve high performance.
2. Asynchronous online video pre-loading
  During in-turn playback, the AVPlayer enters the prepared state in advance for the next video.
3. Online video playback pre-handoff
  During the sliding process, when the finger leaves the screen, the sliding animation begins to play, and the video can be played by calling the **play** method of the AVPlayer.

Third-party player

1. Lazy load
  The solution is the same as that of the AVPlayer.
2. Asynchronous online video pre-loading
  During in-turn playback, the player is initialized in advance for the next video (such as video source download, AudioRender initialization, and decoder initialization), and the first frame of the next video is pre-parsed in advance.
3. Online video playback pre-handoff
  During the sliding process, when the finger leaves the screen, the sliding animation begins to play, and the playback engine can be invoked to play the video. To ensure a smooth user experience, the first few frames of the video should be displayed in priority rather than waiting for the AudioRender to write audio data. This is because the audio hardware latency is longer than the display latency. Use a slow frame-catch-up policy for synchronization instead of strict audio-video synchronization for the first few frames during playback. Slightly increase the display interval of video frames until audio and video synchronization is achieved.

#### Implementation

#### Introduction to the Scenario

Use the AVPlayer to implement smooth playback and control of online short videos. **Swiper** is used to implement scrolling switch between short videos during in-turn playback, the surface type of the **XComponent** is used to dynamically render video streams, and lazy load is adopted. In this way, short videos can be quickly switched, and the playback delay is no more than 230 ms. You can use this solution for similar problems.

**Figure 2****Sequence diagram**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/cIWoHMdMR_ah0GwwwpGW_w/en-us_image_0000002795404998.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=45D25DFA40C38F874DABC4F26F7E9AA6AB4B7946C8CCDD37DE99A4F839C34A27)

#### Swift Transition of Online Short Videos

**Figure 3****Implementation process**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/6eGMvhFrQgaJrdskrkSolQ/en-us_image_0000002823964989.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A90BC26A7D50499890B5E9F17954F5B5876E22A746B49B5FE87367D0C3AA8FC)

**Key points**

**AVPlayer**

The AVPlayer transcodes audio and video media assets (such as MP4, MP3, MKV, and MPEG-TS files) into renderable images and audible audio signals, and plays the audio and video through output devices.

**LazyForEach**

**LazyForEach** implements lazy loading, allowing you to specify the number of cached data records by setting **cachedCount**. In addition, the component reuse feature can be enabled to achieve high performance.

The surface ID and AVPlayer are created each time rather than being shared. Videos pre-loaded (in the prepared phase) are stored in a cache pool.

When **Swiper** is used for switching, the corresponding video (in the prepared phase) is retrieved from the cache pool based on the current window index and is played immediately, improving the efficiency of video switching.

**Figure 4****Video lazy loading** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/M7IjfyeDTYqPtYKO-EY6PA/en-us_image_0000002795405004.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6321FD6FC54ADDBEC1DB45DED8820AF6ABB0243D4050E6754954812AE87A9D22)

**Asynchronous video pre-loading**

During in-turn playback using **Swiper**, the next video is pre-loaded when the current video is playing. Multiple player instances exist in the cache. The player to use is determined based on the current video index for smooth switching.

(1) Play a short video locally.

**Figure 5****Single-video loading** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/dIHLqP02RN-BwKDQA9sAmQ/en-us_image_0000002824004973.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=85AADCF0A11D39F60AB62B9B095ECE23389D63AC63F293602FB36BE06D8166B5)

(2) When video A is played, video B is pre-loaded. During video switching, video B can be played immediately, thereby reducing the switch duration and improving the switch performance.

**Figure 6****Asynchronous video pre-loading** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/AKadGUZyQ_2hRH73VmnJ-g/en-us_image_0000002795564938.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=48490DC1176871C72CF822F3F09627EAB13714152A8D88CC0F7B5128B7AD1A5C)

**Video playback pre-handoff**

To further improve the swipe-to-play experience, the playback starts once the animation begins. In this way, the animation and video playback are performed in parallel.

(1) The playback starts when the **AnimationStart** event is received, instead of waiting until the animation ends.

(2) Do not use the default spring curve. (The spring animation takes 560 ms, but the video window is fully expanded in about 400 ms, with minimal displacement change in the final 150 ms.) You can set the curve to **Curve.Ease** and its duration to 300 ms (depending on the UX design of your app).

This preloading mechanism operates like a relay race. While the first runner is still a few strides from the exchange zone, the second runner accelerates to match speed, ensuring the baton is transferred smoothly and minimizing the overall relay time. This concept mirrors short video switching, as shown in the following figure.

**Figure 7****Pre-handoff for video playback** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/1wpYqQ1_RgSN-ysLhdSNbQ/en-us_image_0000002795564944.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=46D95EADD96551D7617EB6B4977FB6004890D0B6994B500C689F5CC6AC68D90E)

**How to Develop**

1. Implement the custom component VideoPlayView for individual video playback through component reuse.
  ```
  // Key point: Reuse custom video playback components by using the @Reusable decorator.
  @Reusable
  @Component
  export struct VideoPlayView {
    @Prop @Watch('onIndexChange') curIndex: number = -1;
    // ...
  }
  ```
  In **VideoPlayView**, use the **XComponent** for video stream rendering, and obtain a surface ID to set the display surface. When **onLoad** is called, create an AVPlayer instance asynchronously and initialize it to enter the prepared state for asynchronous video pre-loading.
  ```
  XComponent({
    id: 'player',
    type: XComponentType.SURFACE,
    controller: this.xComponentController
  })
    .width(this.XComponentWidth)
    .height(this.XComponentHeight)
    .onLoad(async () => {
      this.surfaceID = this.xComponentController.getXComponentSurfaceId();
      hilog.info(0x0000, TAG,
        `surfaceID: ${this.surfaceID}, curIndex: ${this.curIndex}, index: ${this.index}.`);
      // Key point: Initialize the AVPlayer asynchronously so that the AVPlayer enters the prepared state in advance to implement asynchronous video preloading.
      this.initAVPlayer();
    })
  ```
2. In the Swiper component, use LazyForEach to lazy-load the custom component VideoPlayView for video swiping.
  This ensures that each video in **VideoPlayView** has an independent surface ID and AVPlayer.
  By setting the **cachedCount** attribute and asynchronously initializing the AVPlayer in the preceding step, the player enters the prepared state, implementing asynchronous video pre-loading.
  During video switching, the current window index **curIndex** is updated in the phase of **onAnimationStart** to start playing the next video, implementing pre-handoff for video playback.
  Set the spring curve to **.curve(Curve.Ease)**.
  ```
  Swiper(this.swiperController) {
    // Key point: Use LazyForEach to create an independent SurfaceID in the VideoPlayView component. (The AVPlayer is created in the VideoPlayView and does not share the AVPlayer.)
    LazyForEach(new AVDataSource(Const.VIDEO_SOURCE), (item: string, index: number) => {
      VideoPlayView({
        curSource: item,
        curIndex: this.curIndex,
        index: index,
        firstFlag: this.firstFlag,
        isPageShow: this.isPageShow,
        foldStatus: this.foldStatus
      })
    }, (item: string, index: number) => JSON.stringify(item) + index)
  }
  // Key point: Set cachedCount to implement preloading.
  .cachedCount(this.firstFlag ? 0 : 2)
  .width('100%')
  .height('100%')
  .vertical(true)
  .loop(true)
  // Key point: Change the spring curve to Curve.Ease.
  .curve(Curve.Ease)
  .duration(300)
  .indicator(false)
  .backgroundColor(Color.Black)
  .onGestureSwipe((index: number, extraInfo: SwiperAnimationEvent) => {
    hilog.info(0x0000, TAG, `onGestureSwipe index: ${index}, extraInfo: ${extraInfo}.`);
  })
  .onAnimationStart((index: number, targetIndex: number, extraInfo: SwiperAnimationEvent) => {
    hilog.info(0x0000, TAG,
      `onAnimationStart index: ${index}, targetIndex: ${targetIndex}, extraInfo: ${extraInfo}.`);
    // Key point: The curIndex is updated at AnimationStart and the next video starts to be played.
    this.curIndex = targetIndex;
  })
  ```
3. Prepare for the pre-handoff for video playback.
  In **VideoPlayView**, use the @Watch decorator to listen for the value of **curIndex** of the **Swiper** component.
  ```
  @Prop @Watch('onIndexChange') curIndex: number = -1;
  ```
  Compare the values of **index** and **curIndex** in the video cache stream to determine the video to be played preferentially. Pause other videos.
  ```
  onIndexChange() {
    hilog.info(0x0000, TAG,
      `enter onIndexChange. curIndex: ${this.curIndex}, index: ${this.index}, isPageShow: ${this.isPageShow}.`);
    if (this.curIndex !== this.index) {
      pauseVideo(this.avPlayer, this.curIndex, this.index);
      this.isPlaying = false;
      this.trackThicknessSize = Const.TRACK_SIZE_MIN;
    } else {
      hilog.info(0x0000, TAG,
        `enter indexChange play. curIndex: ${this.curIndex}, index: ${this.index}, isPageShow: ${this.isPageShow}.`);
      // Key point: When the index(curIndex) of the current window is the same as the index of the this, the playback starts.
      if (this.flag === true) {
        playVideo(this.avPlayer, this.curIndex, this.index);
        this.isPlaying = true;
        this.trackThicknessSize = Const.TRACK_SIZE_MIN;
      } else {
        let countNum = 0;
        let intervalFlag = setInterval(() => {
          countNum++;
          if (this.curIndex !== this.index) {
            hilog.info(0x0000, TAG, `enter indexChange play error, clearIntreval. flag: ${this.flag},
          curIndex: ${this.curIndex}, index: ${this.index}.`);
            clearInterval(intervalFlag);
          }
          // Start playing when the video is prepared and the page is visible.
          if (this.flag === true && this.isPageShow) {
            countNum = 0;
            playVideo(this.avPlayer, this.curIndex, this.index);
            this.isPlaying = true;
            this.trackThicknessSize = Const.TRACK_SIZE_MIN;
            clearInterval(intervalFlag);
          } else {
            hilog.info(0x0000, TAG, `enter indexChange play error, clearIntreval. countNum: ${countNum},
           flag: ${this.flag}, curIndex: ${this.curIndex}, index: ${this.index}.`);
            if (countNum > 15) {
              hilog.info(0x0000, TAG,
                `enter indexChange play error, reinit initAVPlayer. countNum: ${countNum}, flag: ${this.flag},
              curIndex: ${this.curIndex}, index: ${this.index}.`);
              countNum = 0;
              this.initAVPlayer();
            }
          }
        }, 100);
      }
    }
  }
  ```

#### Summary

This section describes optimization solutions such as lazy load, asynchronous online video pre-loading, and online video playback pre-handoff, which help you tackle playback delay issues during fast video switching. By using the [SwipePlayer](https://gitcode.com/HarmonyOS_Samples/SwipePlayer/blob/master/README.en.md#main-module-structure-of-the-project) library, you can quickly implement smooth swiping of short videos and focus on tailoring solutions to meet the needs of specific service scenarios.

#### Sample Code

- Smooth Switching of Short Videos

---
title: "Short-Form Video Playback with AVPlayer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avplayer-short-video
fileName: avplayer-short-video
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Media Development Practices"
updated: "2026-12-02 11:48:02"
---
# Short-Form Video Playback with AVPlayer

#### Overview

Short-form video is now a primary format for content consumption, with users expecting instant start-up, seamless switching, and a fully immersive experience. This guide leverages **AVPlayer** to achieve fluid video transitions and provides a reusable solution, enabling you to deliver fast and smooth playback.

[AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) is used to load, play, pause, stop, and exit video resources, including muted playback, speed setting, and subtitle mounting. For details about the implementation principles, see the [Basic Playback Controls with AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-avplayer-basic-control). For details about the implementation of scenarios such as focus management, foreground/background perception, and landscape/portrait mode switching and rotation perception, see [Long-Form Video Playback with AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avplayer-long-video).

#### Smooth Switching of Short-Form Videos

#### Scenario

Videos shorter than 5 minutes are used as an example.

1. When users swipe between videos within the app, the start-up delay for a new video should be no more than 230 ms (excluding the duration of the swipe animation).
2. Start point: The moment the user's finger lifts off the screen.
3. End point: The moment the video content begins playing, indicated by the first frame change.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/WN4SayUCSPaomMd8JBP88w/en-us_image_0000002828669911.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=4932B6FC2F91569AC05C9D2FC94914890FC26F50AE6FE4795E7AAF2090155766)

#### Performance Metrics

Start-up delay measurement standard

1. The timer starts when the user lifts their finger after a swipe gesture and stops when the second frame of the video is displayed.
2. Generally, the duration of the transition animation is set to 300 ms.
3. Use a pre-initialized player to begin playback when the animation starts, ensuring that the start-up delay does not exceed 230 ms.

#### How to Implement

1. Lazy loading
  During cold start, the first player is created, and the next video is preloaded while the current video is playing. (Preloading consumes user data traffic. You need to determine whether to develop this feature.) Use the surface of the **XComponent** to dynamically render video streams, and use **LazyForEach** to implement lazy data loading.
2. Asynchronous online video preloading
  During the carousel process, the next video is preloaded to the prepared state in AVPlayer.
3. Online video playback preloading
  When the finger leaves the screen during a swipe, the swipe animation begins. At this moment, call the **AVPlayer.play()** API to start playback.

**Figure 1** **Flowchart**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/nit0qU1YTCex2HKltkDF1A/en-us_image_0000002800270026.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=86D3E6655E97BC9F34D48EA884EDA08B1B99E04CE92FD3A752E7EADE52B21222)

1. **AVPlayer** transcodes audio and video assets (such as MP4, MP3, MKV, and MPEG-TS files) into renderable images and audible audio signals, and plays the audio and video through output devices.
2. **LazyForEach** is used for lazy loading, with the **cachedCount** property set to specify the cache size, and the component reuse feature is enabled for higher performance. During cold start, an **AVPlayer** instance is created and initialized to the prepared stage.
  When LazyForEach is used in a **Scroll** container, the framework creates components as required within the visible area of the **Scroll** container. When a component is out of the visible area, the framework destroys the component to release memory. For details, see [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach).
3. Within the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component used for short video carousel, the system uses the current window index to find the corresponding preloaded video (in the prepared state) from the cache pool for immediate playback, significantly improving switching performance.

**Figure 2** **Asynchronous loading**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/d7A8GhKgRci9uRjbny6wLg/en-us_image_0000002800110090.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=8114B19973CD151E830F2666AF940E3EFC48B28080A562F5FCAA12698D1BDEB2)

There are multiple player instances in the cache pool. While video A is playing, video B is preloaded and advanced to the prepared state. When users switch videos, the preloaded video B can begin playback immediately, significantly reducing switching time. During a vertical swipe gesture, the current index is updated as soon as the animation begins. This combination of techniques achieves a fast video switch, with the total start-up time within 230 ms.

#### How to Develop

1. Implement lazy loading for the **AVPlayerView** component inside the **Swiper** component, ensuring that each video has its own **Xcomponent**, surface ID, and **AVPlayer** instance.
2. Use the **cachedCount** attribute of the **Swiper** component to define the size of the cache pool. Videos in the cache pool are preloaded to the prepared state. Update the current index (**curIndex**) in the **onAnimationStart()** callback function when the animation starts, instead of after the animation ends. Replace the default spring animation (560 ms) with **Curve.Ease** and a duration of 300 ms duration.
  ```
  Swiper(this.swiperController) {
    LazyForEach(new AVDataSource(SOURCES), (item: VideoData, index: number) => {
      AVPlayerView({
        curSource: item,
        curIndex: this.curIndex,
        index: index,
        isPageShow: this.isPageShow
      })
    })
  }
  .cachedCount(3)
  .vertical(true)
  .loop(true)
  .curve(Curve.Ease)
  .duration(300)
  .indicator(false)
  .onAnimationStart((index: number, targetIndex: number, extraInfo: SwiperAnimationEvent) => {
    Logger.info(TAG, `onAnimationStart index:${index} , targetIndex: ${targetIndex},extraInfo: ${extraInfo}`);
    this.curIndex = targetIndex;
  })
  ```
3. Use @Watch to observe changes to **curIndex**. Compare **curIndex** with the carousel index, and play only the video where the indices match and pause all others in the cache pool.
  ```
  async onIndexChange() {
    if (this.curIndex !== this.index) {
      this.avPlayerController.videoPause();
    } else {
      if (this.avPlayerController.isReady === true) {
        this.avPlayerController.languageChange(AppStorage.get('currentLanguageType'))
        this.avPlayerController.videoPlay();
      }
    }
  }
  ```

#### Sample Code

- Short-Form Video Playback with AVPlayer

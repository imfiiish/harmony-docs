---
title: "Embedded Short-Form Video Playback with AVPlayer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avplayer-embedded-short-video
fileName: avplayer-embedded-short-video
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Media Development Practices"
updated: "2026-12-02 11:48:04"
---
# Embedded Short-Form Video Playback with AVPlayer

#### Overview

This document is applicable to the development of video playback applications. It describes how to implement embedded short video playback based on the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) system player in common scenarios of mainstream video playback applications in the market. This guide walks you through implementing the following scenarios:

- Autoplay of Embedded Videos
- Seamless Video Transition

[AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) is used to load, play, pause, stop, and exit video resources, including muted playback, speed setting, and subtitle mounting. For details about the implementation principles, see the [Basic Playback Controls with AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-avplayer-basic-control). For details about the implementation of scenarios such as focus management, foreground/background perception, landscape/portrait mode switching and rotation perception, picture-in-picture (PiP), and first-frame video display, see [Long-Form Video Playback with AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avplayer-long-video).

#### Autoplay of Embedded Videos

#### Scenario

Automatically play videos when users browse through a video list. As users scroll through the list, automatically switch playback to the first fully visible video.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/5B4GZbgmQl6i1WR9N5TYGA/en-us_image_0000002828549985.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=C24B2A5B69F6333CC4AD7E12B15F81871DF602A16E42CBB2A1C243C8939D6B85)

#### How to Implement

Use the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) API to implement the video playlist page. By listening to the [onScrollStop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollstop) event of the playlist, obtain the scrolling offset when the scrolling stops, calculate the index of the first video that can be completely displayed, and switch to the video for playback. In this way, the first visible video in the video list is automatically played.

The logic is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/4E_vrsTCSQih1_OfBKfE3w/en-us_image_0000002828669913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB8F8EFDA46B12326A07370406AFEE9DC01F691935A041E54D7BD237159D8275)

#### How to Develop

1. Prepare mock data for the video list.
  ```
  export const VIDEO_DATA: VideoItemData[] =
    [
      new VideoItemData($r('app.string.info_detail'), 0, '1.mp4', $r(`app.media.preview1`)),
      new VideoItemData($r('app.string.info_detail'), 0, '2.mp4', $r(`app.media.preview2`)),
      new VideoItemData($r('app.string.info_detail'), 0, '3.mp4', $r(`app.media.preview3`)),
      // ...
    ];
  ```
2. Declare **initAVPlayer()** to initialize the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) instance.
  ```
  public async initAVPlayer(source: VideoData, surfaceId: string) {
    // ...
      this.avPlayer = await media.createAVPlayer();
      this.setAVPlayerCallback();
      // ...
  }
  ```
3. Create the **setStateChangeCallback()** state callback. When [AVPlayerState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#avplayerstate9) is **prepared**, use [emitter.emit()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter#emitteremit) to transfer the height and width of the current [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) instance.
  ```
  private setStateChangeCallback() {
    // ...
    this.avPlayer.on('stateChange', async (state) => {
      // ...
      switch (state) {
        // ...
        case 'prepared':
          // ...
          let eventData: emitter.EventData = {
            data: {
              'percent': this.avPlayer.width / this.avPlayer.height
            }
          };
          emitter.emit(CommonConstants.AVPLAYER_PREPARED, eventData);
          // ...
          break;
        // ...
      }
    });
  }
  ```
4. Use [getDefaultDisplaySync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetdefaultdisplaysync9) to obtain the current screen width. Based on the default 16:9 screen ratio, calculate the height and width of the [RelativeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-relativecontainer) component and the height required by the [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem) component based on the screen width. Subscribe to the event indicating that [AVPlayerState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#avplayerstate9) is **prepared** to obtain the height and width of the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) instance.
  ```
  aboutToAppear() {
    try {
      this.windowClass.setWindowSystemBarProperties({
        statusBarColor: '#1A1A1A'
      }).catch((error: BusinessError) => {
        hilog.error(Constants.DOMAIN, TAG,
          `setWindowSystemBarProperties failed, Code:${error.code}, message:${error.message}`);
      });
  
      let winWidth = this.getUIContext().px2vp(display.getDefaultDisplaySync().width);
      this.frameWidth = winWidth - Constants.LIST_ITEM_LEFT_PADDING - Constants.LIST_ITEM_RIGHT_PADDING;
      this.frameHeight = Math.floor(this.frameWidth / Constants.WH_RADIO);
      this.listItemHeight =
        this.frameHeight + Constants.TITLE_HEIGHT + Constants.LIST_ITEM_TOP_PADDING + Constants.INFO_AREA_HEIGHT;
      emitter.on('prepared', (eventData: emitter.EventData) => {
        let vWidth: number = eventData.data!.width;
        let vHeight: number = eventData.data!.height;
        let surfaceID: string = eventData.data!.surfaceID;
        if (this.playIdx < this.dataSource.totalCount()) {
          let playSurfaceID = this.dataSource.getData(this.playIdx).surfaceID;
          if (playSurfaceID === surfaceID) {
            this.setXComponentWH(vWidth, vHeight);
          }
        }
      });
    } catch (error) {
      if (error.code !== null && error.message !== null) {
        hilog.error(Constants.DOMAIN, TAG, `aboutToAppear failed, code is ${error.code}, message is ${error.message}`);
      }
    }
  }
  ```
5. Calculate and set the height and width of the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) based on the height and width of the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) instance.
  ```
  setXComponentWH(vWidth: number, vHeight: number) {
    let radio = vWidth / vHeight;
    if (radio > 1) {
      this.xWidth = this.frameWidth;
      this.xHeight = Math.floor(this.xWidth / radio);
      if (this.xHeight > this.frameHeight) {
        this.xHeight = this.frameHeight;
        this.xWidth = Math.floor(this.xHeight * radio);
      }
    } else {
      this.xHeight = this.frameHeight;
      this.xWidth = Math.floor(this.xHeight * radio);
      if (this.xWidth > this.frameWidth) {
        this.xWidth = this.frameWidth;
        this.xHeight = Math.floor(this.xWidth / radio);
      }
    }
  }
  ```
6. // Declare an AvPlayerController instance.
  ```
  private avPlayerController: AvPlayerController = new AvPlayerController();
  ```
7. Load the simulated video data in [onDidBuild()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#ondidbuild12) of the page and initialize the first video data.
  ```
  onDidBuild(): void {
    this.dataSource.loadData();
    this.play(this.playIdx);
  }
  ```
8. Obtain the video information based on the index of the video to be played, use **videoReset()** to reset the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) instance, and then use the obtained video information to call **initAVPlayer()** in step 2 of this section to reinitialize the instance. Set the surface ID of the instance to ensure that the video is played on the component with the specified surface ID.
  ```
  play(index: number) {
    this.startRender = false;
    this.avPlayerController.videoReset().then(() => {
      // ...
          this.isMuted = true;
          this.avPlayerController.initAVPlayer({
            type: VideoDataType.RAW_FILE,
            videoSrc: this.dataSource.getData(index).src!,
            name: $r("app.string.app_name"),
            description: '',
            caption: '',
            index: 0,
            seekTime: stopTime,
            isMuted: true,
            head: $r("app.media.preview1")
          }, surfaceID);
          // ...
    });
  }
  ```
9. Use [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to display the video list and use [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach) to perform lazy loading on the list data.
  ```
  List({ scroller: this.listScroller }) {
    LazyForEach(this.dataSource, (info: VideoInfo, index: number) => {
      ListItem() {
        this.videoItemBuilder(info, index)
      }
      // ...
    }, (info: VideoInfo) => info.id)
  }
  ```
10. Create an [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) component to provide a surface for drawing graphics or embedding video images into the view.
  ```
  XComponent({
    type: XComponentType.SURFACE,
    controller: info.xController
  })
  ```
11. In the [onLoad()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#onload) event of the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) component, use [getXComponentSurfaceId()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#getxcomponentsurfaceid9) to obtain the ID of the playback component and set the ID to the surface ID of [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) to play the video on the component.
  ```
  .onLoad(() => {
    let surfaceID = info.xController!.getXComponentSurfaceId();
    info.surfaceID = surfaceID;
    if (info.id === this.unloadID) {
      this.play(index);
    }
  })
  ```
12. Set the [onScrollStop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollstop) event of the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component. This event is triggered when the list scrolling stops. Calculate the index of the first video that can be completely displayed on the current screen based on the scrolling offset and the height of a single [list item](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem). If the calculated video index is different from the index of the video that is being played, use **play()** to reinitialize [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) and switch to the calculated video for playback.
  ```
   .onScrollStop(() => {
     let yOffset = this.listScroller.currentOffset().yOffset;
     let curIndex = Math.floor(yOffset / (this.listItemHeight + Constants.LIST_DIVIDER_WIDTH));
     let offsetInItem = yOffset - curIndex * (this.listItemHeight + Constants.LIST_DIVIDER_WIDTH);
     if (offsetInItem > Constants.LIST_ITEM_TOP_PADDING + 34) {
       curIndex += 1;
     }
     this.curIndex = curIndex;
     if (curIndex !== this.playIdx && curIndex < this.dataSource.totalCount()) {
       setTimeout(() => {
         if (this.curIndex === curIndex && this.curIndex !== this.playIdx) {
           this.play(curIndex);
         }
       }, Constants.DELAY_MS);
     }
   })
  ```

#### Seamless Video Transition

#### Scenario

Enable users to seamlessly continue watching a video by tapping on it from a list and navigating to its detail page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/kMB345FcTbqkBH4m7oM5VA/en-us_image_0000002800270028.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FAC49658AB621B85D7F33551508B22204D2D7F59FEB2F60E1B51F454808523C)

#### How to Implement

Video playback is implemented based on [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) and [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent). The surface ID of AVPlayer is switched to control different XComponents to play videos, achieving the transition effect. [seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9) is used to seek to a specified position for playback. The implementation is divided into two parts:

**Switching from the list page to the details page**: When a user taps a video that is being played, the index, play progress, total duration, and surface ID of the video are recorded, and the video information is passed to the [pushPathByName()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pushpathbyname10) API for page switching. On the video playback details page, use [getParamByIndex()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#getparambyindex10) to receive the input information, use **initAVPlayer()** to initialize the AVPlayer instance based on the received video information, initialize the new XComponent component and surface ID, bind them to the AVPlayer, and use **seek()** to start playing from the recorded play progress.

**Returning from the details page to the list page**: When users tap the back button on the details page, the index, play progress, total duration, and original surface ID of the current video are recorded. In the [onBackPressed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onbackpressed10) callback of the page, use [pop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-multinavigation#pop) to pass the video information, use **play(index)** to initialize the AVPlayer based on the received information, set the surface ID to the original surface ID, and use **seek()** to play from the recorded playback progress.

The logic is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/-_UD0zFsTlauv8_Y0FKDlg/en-us_image_0000002800110092.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F8ED9B4048A8CB6203546ED9B0ADECC4652BD66CA0775E9A54B84DA1248AEED)

#### How to Develop

1. Create the **route_map.json** file and configure the parameters for routing to the details page.
  ```
  {
    "routerMap": [
      {
        "name": "DetailPage",
        "pageSourceFile": "src/main/ets/pages/DetailPage.ets",
        "buildFunction": "detailPageBuilder"
      }
    ]
  }
  ```
2. Create the **AppRouter.ets** file and declare APIs related to page routing operations.
  ```
  public getPathStack(): NavPathStack {
    return this.pathStack;
  }
  ```
3. Use [getPathStack()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#getpathstack19) in the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component on the home page to obtain the page route information.
  ```
  build() {
    Navigation(AppRouter.getInstance().getPathStack()) {
      // ...
    }
    .hideTitleBar(true)
    .width('100%')
    .height('100%')
    .mode(NavigationMode.Stack)
  }
  ```
4. Encapsulate the **pushByName()** method based on [pushPathByName()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pushpathbyname10) to transfer parameters during page redirection.
  ```
  public static pushByName(name: string, param: Object, onPop: Callback<PopInfo>): void {
    AppRouter.instance.pushPathByName(name, param, onPop);
  }
  ```
5. Set the tap event of the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent). When users tap the playing video, save the current playback progress. Then use the **pushByName()** method in the previous step to navigate and pass the video information to the detail page.
  ```
  .onClick(() => {
    AppStorage.setOrCreate(Constants.SURFACE_ID_KEY, info.surfaceID);
    this.avPlayerController.videoPause();
  
    info.stopTime = this.avPlayerController.currentTime;
    info.duration = this.avPlayerController.duration;
    AppRouter.pushByName(Constants.DETAIL_PAGE_NAME,
      new VideoParams(info, this.playIdx, index), () => {
        let param: VideoParams = AppStorage.get("BackParam") as VideoParams;
        let _index = param.index;
        this.dataSource.getData(_index).stopTime = param.videoInfo.stopTime;
        this.play(param.playIdx);
      })
  })
  ```
6. Encapsulate the **getLastParams()** method based on [getParamByIndex()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#getparambyindex10) to obtain the passed parameters after page redirection.
  ```
  public static getLastParams(): Object {
    return AppRouter.instance.pathStack.getParamByIndex(AppRouter.instance.pathStack.size() - 1) as Object;
  }
  ```
7. In the [aboutToAppear()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear) event on the video details page, use the **getLastParams()** method obtained in the previous step to obtain the passed parameter information and cancel the mute setting of the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) instance.
  ```
  aboutToAppear(): void {
    try {
      this.mainWin = this.windowStage.getMainWindowSync();
      this.windowClass = this.context.windowStage.getMainWindowSync();
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(Constants.DOMAIN, TAG, `getMainWindowSync error, code: ${err.code};message: ${err.message};`);
    }
  
  
    this.setOrientation();
    // ...
  
    let params = AppRouter.getLastParams() as VideoParams;
    this.info = params.videoInfo;
    this.playIdx = params.playIdx;
    this.index = params.index;
    this.src = params.videoInfo.src as string;
    this.currentTime = this.info.stopTime as number;
    this.duration = this.info.duration;
    this.avPlayerController.videoMuted(false);
    // ...
  }
  ```
8. Create an [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#xcomponent19) component on the video details page.
  ```
  XComponent({
    type: XComponentType.SURFACE,
    controller: this.xComponentController
  })
    .id(`videoXComponent_${this.info?.id}`)
  ```
9. In the [onLoad()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#onload) event of the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#xcomponent19), reinitialize the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) instance, pass the current playback time (**currentTime**) to [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer), and use [seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9) to seek to the frame at **currentTime** for playback.
  ```
  .onLoad(() => {
    this.surfaceId = this.xComponentController.getXComponentSurfaceId();
    if (this.avPlayerController !== undefined) {
      this.avPlayerController.initAVPlayer({
        type: VideoDataType.RAW_FILE,
        videoSrc: this.src,
        name: $r("app.string.app_name"),
        description: '',
        caption: 'captions.srt',
        index: 0,
        seekTime: this.currentTime,
        head: $r("app.media.preview1")
      }, this.surfaceId);
    }
  })
  ```
10. Declare the **handleBackAction()** API, which is used to record the video information when the back button is tapped on the details page. The information includes the current playback progress, total duration, and index.
  ```
   handleBackAction() {
     if (this.isLayoutFullScreen) {
       this.isLayoutFullScreen = false;
       this.setWindowDirection(window.Orientation.PORTRAIT);
     }
   
     this.isPIPShow = false;
     this.windowClass?.setWindowSystemBarProperties({
       statusBarColor: '#1A1A1A'
     }).catch((error: BusinessError) => {
       hilog.error(Constants.DOMAIN, TAG,
         `setWindowSystemBarProperties: Failed. code: ${error.code} ;message: ${error.message}`);
     });
   
     this.avPlayerController.videoPause();
     this.isPlaying = false;
     if (this.info !== undefined) {
       this.info.stopTime = this.avPlayerController.currentTime;
     }
     let param: VideoParams = new VideoParams(
       this.info as VideoInfo,
       this.playIdx,
       this.index
     )
     AppStorage.setOrCreate("BackParam", param);
     AppRouter.popWithParam(Object({ result: true }));
   }
  ```
11. In the **pushByName()** method of the tap-to-redirection event of the video list page, use the callback function to receive the parameters returned by the details page, call the **play()** method (for details, see step 8 in the development procedure for automatic playback of an embedded video list), and set [seekTime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9) to **currentTime** to continue the playback.
  ```
  .onClick(() => {
    AppStorage.setOrCreate(Constants.SURFACE_ID_KEY, info.surfaceID);
    this.avPlayerController.videoPause();
  
    info.stopTime = this.avPlayerController.currentTime;
    info.duration = this.avPlayerController.duration;
    AppRouter.pushByName(Constants.DETAIL_PAGE_NAME,
      new VideoParams(info, this.playIdx, index), () => {
        let param: VideoParams = AppStorage.get("BackParam") as VideoParams;
        let _index = param.index;
        this.dataSource.getData(_index).stopTime = param.videoInfo.stopTime;
        this.play(param.playIdx);
      })
  })
  ```

#### Sample Code

- Embedded Short Video Playback with AVPlayer

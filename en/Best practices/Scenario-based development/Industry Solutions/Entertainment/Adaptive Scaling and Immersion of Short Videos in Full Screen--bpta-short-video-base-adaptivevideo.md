---
title: "Adaptive Scaling and Immersion of Short Videos in Full Screen"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-short-video-base-adaptivevideo
fileName: bpta-short-video-base-adaptivevideo
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:25"
---
# Adaptive Scaling and Immersion of Short Videos in Full Screen

#### Overview

Short videos are intuitive video content with a short duration (usually lasting from seconds to several minutes). To improve user experience, the short video page often uses the immersive mode to display video content. Due to differences in device types and screen sizes, the immersive effects and rotation policies of short video pages may vary on different devices, requiring additional adaptation.

To address this issue, [multidevicelibrary](https://gitcode.com/HarmonyOS_Samples/MultiDeviceLibrary/blob/master/README.en.md) provides a complete adaptation solution, helping you deliver a consistent visual experience on multiple devices while following the current mainstream immersion and rotation rules, simplifying short video page development. The following describes the short video page development and adaptation supported by the **multidevicelibrary**. The main content is as follows:

1. Adaptive Immersion: describes the rule logic of the short video layout scenario layer and video adaptation layer.
2. Adaptive Rotation: describes the rotation policies for two scenarios when a user changes the device orientation: common playback of short videos and full-screen playback of landscape videos.
3. How to Develop: describes how to use the multidevicelibrary to implement multi-device adaptive scaling and immersive display of short videos.
4. Sample Code: provides the multidevicelibrary for you to download and use, which can be used together with this document.

#### Adaptive Immersion

#### When to Use

Short video immersive mode allows users to focus on video content by displaying videos in full screen and minimizing UI interference. During development, technologies such as screen adaptation and video cropping are usually used to enhance visual immersion. In the mainstream immersion policies, the presentation mode of short videos is adjusted based on the device screen size. Generally, large-screen devices display the entire video content, whereas small-screen devices crop the videos based on the window aspect ratio to improve user experience. Based on the preceding policies, the implementation effects of short videos on various devices are shown in the following table.

|  |  |  |
| --- | --- | --- |
| Device | Bar-type phone | Bi-fold phone in unfolded state |
| Final Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/lBBw0e1pS7eV9nuiBwwt6w/en-us_image_0000002795565266.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=4835E76FBA8A8EBB3583994B384456301801B6695DF53EFE957BB0C9ED99A087) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/C4CwIcZgQWGnpJwc93ecig/en-us_image_0000002795565270.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=7742EB3D14CA498F446672EB5136ED9898AA855E3E09D3AB088265D5281C5270) |
| Device | Tablet | PC |
| Final Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/COouTkX8T6SNzNRZcD6LtQ/en-us_image_0000002823965313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=83D81806F6E560160FECEE59633EF3643FEB3D56D1FDA8BC5CD6073D8266414E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/KJoCNJYqT92e74Oxz7Kelw/en-us_image_0000002795565258.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=107D3B2A45B2703BE150951D21268C4E84C51AF7D5AE98AA8EFAD0C4F2E561E8) |

#### Design Principles

A typical short video app UI consists of elements such as the video area, top status bar, bottom tab bar, and right operation bar. The video content is usually in 9:16 portrait format. The current immersive rules apply to videos of all aspect ratios, with special adaptive and cropping processing for videos in the 9:16 range (9:16.1 to 9:15.9).

The immersive layout of short videos complies with the following two principles:

1. Prefer up-and-down immersion first 9:16 portrait videos: For a standard 9:16 portrait video, extend the video to the screen edges in both the upward and downward directions to maximize the use of screen space and avoid wasting display area by leaving black bars at the top and bottom.
2. Keep the video cropping rate below 13%: During adaptive filling, ensure that the image cropping rate does not exceed 13% to retain the main content of the video and prevent excessive cropping from affecting the viewing experience.

When determining whether a video is a 9:16 portrait video, the rule does not use a strict 9:16 aspect ratio. Instead, it uses a tolerance range of [9:16.1, 9:15.9].

During video encoding, transcoding, and cropping, the aspect ratio often has a slight error. Range matching can be used to accommodate these fluctuations in aspect ratios during production. The range is controlled within a ±0.1 deviation to ensure that non-9:16 videos are not mistakenly identified as standard portrait videos, thereby ensuring the accuracy of the immersion rules.

The **multidevicelibrary** comprehensively considers information such as video sizes and page container sizes. It calculates immersive layout solutions based on immersion rules and generates suggestions for video sizes and positions. The implementation is divided into two layers of calculation:

- Short video layout scene layer (AdaptiveShortVideoScene): processes immersion decision-making for the top status bar and bottom tab bar, and calculates the video area. In short video scenarios, the page usually contains UI elements such as the top status bar and bottom tab bar. Whether the video area extends to these areas needs to be dynamically determined based on the screen size of the device.
- Adaptive video layer (AdaptiveVideoSurface): During video rendering, how to adapt a video with any aspect ratio to a display area with a specified size is a common basic problem. For short videos, long videos, and video calls, the scaling and cropping policies need to be determined based on the difference between the video aspect ratio and the area aspect ratio. This problem does not depend on specific service scenarios. Therefore, it can be extracted as an independent reusable module for unified invoking in various video scenarios.

The following describes the specific rules for the two layers of calculation.

#### Adaptive Short Video Layout Scene Layer

The immersive mode of the video in the window is determined based on the window size. Currently, the adaptive short video layout scene layer supports the following three immersive modes.

| Immersive Mode | Description | Result |
| --- | --- | --- |
| FULL_IMMERSION | Full-screen immersive | The video area covers the entire window. |
| TOP_IMMERSION_ONLY | Top immersive only | The video area is immersed to the top, but the tab area is retained at the bottom. |
| SAFE_AREA | Neither top nor bottom immersive | The video area avoids the top status bar and bottom tab bar. |

The specific immersion rules are as follows.

| Window Aspect Ratio (x) | Immersive Mode |
| --- | --- |
| x >= 9:18 | FULL_IMMERSION (full-screen immersive) |
| 9:20 <= x < 9:18 | TOP_IMMERSION_ONLY (top immersive only) |
| x < 9:20 | SAFE_AREA (neither top nor bottom immersive) |

After adaptation based on the preceding immersion rules, the immersive effect of the video is as follows (the red part is the available area of the video).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/uzg-vtw4TD6O-USfs6ZR5w/en-us_image_0000002824005299.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B86DA14CBF12961B728A38DCF11FA091BE1932D83F533E18BA6DBD948C9725A)

#### Adaptive Video Layer

The layout scene layer solves the problem of "how large should the video area be", while the adaptive video layer solves the problem of "how should the video be displayed in this area". Currently, the adaptive video layer supports the following filling modes.

| Filling Mode | Description | Description |
| --- | --- | --- |
| CONTAIN | Equal ratio with black | Maintains the aspect ratio and scales down or up to fit within the display boundaries. In this mode, the video is displayed completely without cropping. |
| COVER | Fill and crop | Maintains the aspect ratio and scales down or up to ensure that both sides of the video are greater than or equal to the display boundaries. The excess part is adaptively cropped. |
| OVERSCAN | Cropping for slight overflow | Scales the video proportionally to fit a 9:17.8 display area, and displays the video in the center of the remaining area. The excess parts on the left and right are adaptively cropped. |

The **OVERSCAN** mode uses a fixed width scaling factor to limit the horizontal scaling of the video, ensuring that the overall cropping rate remains within an acceptable range (13%).

The default scaling rules for short videos are as follows.

| Video Aspect Ratio (r) | Available Area Width (w) (vp) | Available Area Aspect Ratio (x) | Filling Mode |
| --- | --- | --- | --- |
| 9:16.1 <= r <= 9:15.9 | 320 <= w < 600 | x >= 9:14.4 | CONTAIN (equal ratio with black) |
| 9:18 <= x < 9:14.4 | COVER (fill and crop) |  |  |
| x < 9:18 | OVERSCAN (cropping for slight overflow) |  |  |
| w >= 600 | - | CONTAIN (equal ratio with black) |  |
| r > 9:15.9 or r < 9:16.1 (videos with a non-9:16 aspect ratio) | - | - | CONTAIN (equal ratio with black) |

For videos with a non-9:16 aspect ratio, the aspect ratio of the available area is not considered at the adaptive layer. **CONTAIN** is used to ensure the integrity of the video content.

The following figure shows the display effect of short videos with a 9:16 aspect ratio in different available aspect ratio areas. (The red part is the video display area. If the video exceeds the available area (gray area), cropping occurs.)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/QQz8NIv4RXeLooXIFUHynQ/en-us_image_0000002795405330.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=937ECA4AF6D291E29FE606C17828F4BA3D692D5E546EC0C37AA47174BE2F65F7)

#### Adaptive Rotation

#### When to Use

Adaptive rotation of short videos means that when a user changes the orientation of the device, the video content and page layout automatically adapt to the orientation change, achieving seamless and continuous rotation and playback of the video. The rotation effects of short videos on various devices are shown in the following table.

| Device | Portrait | Landscape |
| --- | --- | --- |
| Bar-type phone | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/Q0KsV4gvSyGdffZwJjQfjg/en-us_image_0000002795565272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC71955C734B1D16FAD8D0661A08D0E5317EEBBECFD1B2DAF9539F4EF0D0F202) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/6HImvF9SRo22Tl0Lq3f0wg/en-us_image_0000002795405322.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=602B441E57DD819ECEEBCB0FF5BD9F7AA08FFE10AF80F6000CFA8FEC102C9A22) Non-full-screen playback ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/ntc0kshtR1m4CP0nv_mLfg/en-us_image_0000002795565264.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FB335448BBC5B420AFC55BDA80188F0B3ED63A66D79A94C650546E0BADBB8BE) Full-screen playback |
| Bi-fold phone in unfolded state | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/vIxy6LyLT3KBPlgnWgfTxA/en-us_image_0000002795565262.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=94B6999ED4EAF8BE28F645ED4595BAF006405F2477280500D755A857D5030C07) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/YPRu1OpYTcSuVYIe4niFyA/en-us_image_0000002824005303.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6840FECA9D88395C1AFBCB9DBBF28D1458BBD8596289D47BBC68B46F00966761) |
| Tablet | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/-bvoyXGgRoidJtD8h4icLg/en-us_image_0000002824005293.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD212B5BF2FADEA2C0FD422141B95C32D413FEFBE4C419FF94C3978221845905) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/30AbOeixT66fDmV5A5cU1A/en-us_image_0000002824005297.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F2CB97B79EB488F53DE2742399EDB64CA469A9F70C5D7FE907034EA7BD5F1DD) |
| PC | N/A | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/8E00r1hjR1yQb5OFA-aWzA/en-us_image_0000002823965305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=9885CD06973D069505ADCD198D913AA8E3485FEF805066E58FA5D9BEBA3A5D68) |

#### Rule Description

Generally, the short video page should be consistent with the desktop orientation. When the video enters the landscape mode, the rotation policy is switched to a new one. The [multidevicelibrary](https://gitcode.com/HarmonyOS_Samples/MultiDeviceLibrary/blob/master/README.en.md) presets the corresponding rotation policies for the preceding two scenarios.

- Common playback of short videos (SHORT_VIDEO): Use follow_desktop, which means following the home screen rotation policies
- Full-screen playback of landscape videos (LANDSCAPE_VIDEO_FULLSCREEN): The rotation policy is determined based on the size of the long edge of the screen (displayLongEdgeVp) and the ratio of the long edge to the short edge (displayLongShortRatio).
  | displayLongEdgeVp | displayLongShortRatio | Rotation Policy | Description |
  | --- | --- | --- | --- |
  | 600 <= displayLongEdgeVp < 840 | displayLongShortRatio >= 9:7.2 | AUTO_ROTATION_LANDSCAPE_RESTRICTED | Automatically rotates with the sensor to two orientations: landscape and reverse landscape. This rotation is controlled by the rotation switch in the control panel. |
  | 840 <= displayLongEdgeVp < 1440 | displayLongShortRatio >= 9:4.5 |  |  |
  | Others | AUTO_ROTATION_UNSPECIFIED | Automatically rotates with the sensor, under the restriction of the rotation switch in the control panel. The orientation that can be rotated to is determined by the system. |  |

**displayLongEdgeVp**: size of the long edge of the device screen (fixed as the edge with larger size), in vp. The value does not change with the device rotation.

**displayLongShortRatio**: ratio of the long edge to the short edge of the screen.

#### How to Develop

#### When to Use

The [multidevicelibrary](https://gitcode.com/HarmonyOS_Samples/MultiDeviceLibrary/blob/master/README.en.md) encapsulates the implementation details of the preceding two layers and provides the advanced components **AdaptiveShortVideoScene** and **AdaptiveVideoSurface** to help you efficiently build video playback scenarios.

#### How to Develop

1. Import the multidevicelibrary module and initialize the scenario controller.
  ```
  // Wire SceneController + OrientationController.
  if (this.responsiveContext) {
    const orientation: OrientationController = new OrientationController(data, this.responsiveContext);
    this.scene = new SceneController(orientation);
    AppStorage.setOrCreate('multidevicelibrary.scene', this.scene);
  }
  ```
2. The immersive mode requires that the content of the video page be extended to the status bar and navigation bar. You are advised to use the component-level immersive solution (component setting page immersion) in Implementing the Immersive Effect. For details, see Immersive Window. In this case, the component layout will extend to the entire window.
  ```
  NavDestination() {
    // ...
  }
  // Expands the layout safe area of a component.
  .ignoreLayoutSafeArea()
  .height(LayoutPolicy.matchParent)
  ```
3. Introduce the layout scene layer component: Use AdaptiveShortVideoScene to wrap the short video content area and pass the placeholder heights of the top status bar and bottom tab bar.
  **AdaptiveShortVideoScene** is a short video scene layer component that manages the scene lifecycle and configures immersion rules. The component automatically pushes **SHORT_VIDEO** (preset short video scene) and installs the immersion parser. You only need to provide the two placeholder heights.
  ```
  AdaptiveShortVideoScene({
    overlayTop: this.statusBarHeightVp, // Top safe-area inset (status bar).
    overlayBottom: this.bottomTabHeight // Bottom tab-bar height.
  }) {
    VideoSwiper(); // Video area laid out within the region resolved by the scene.
  }
  ```
4. Integrate the adaptive video container AdaptiveVideoSurface.
  Render the video player as the subcontent of **AdaptiveVideoSurface** and pass the original width and height of the video.
  ```
  AdaptiveVideoSurface({
    videoWidth: this.oriSurfaceWidth,
    videoHeight: this.oriSurfaceHeight,
    // ...
  }) {
    this.videoContent(); // Video player.
  }
  ```
  The component automatically calculates and applies the final width, height, and offset of the video based on the original aspect ratio of the video and the available display area. You do not need to handle the layout, and only need to set the width and height of the subcontent to 100%.
  ```
  XComponent({
    // ...
  })
    .width('100%')
    .height('100%')
  ```
5. Play a video in landscape mode in full-screen mode as required:
  1. If your service needs to support full-screen video playback in landscape mode, you can change the scene to ScenePresets in the player as required.
    ```
    this.capLayerFullScreenId = this.scene.push(ScenePresets.LANDSCAPE_VIDEO_FULLSCREEN);
    ```
  2. When exiting full-screen mode, release the scene.
    ```
    this.scene?.release(this.capLayerFullScreenId);
    ```

#### Sample Code

[Multi-Device Scene Library](https://gitcode.com/HarmonyOS_Samples/MultiDeviceLibrary/blob/master/README.en.md)

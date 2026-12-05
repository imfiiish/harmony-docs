---
title: "LTPO-based Low-Power Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-ltpo-description
fileName: bpta-ltpo-description
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks"
updated: "2026-11-23 13:53:24"
---
# LTPO-based Low-Power Design

#### Overview

#### LTPO

Low Temperature Polycrystalline Oxide (LTPO) is a drive technology for the OLED screen backplane. By replacing the TFT in the OLED drive circuit with an IGZO TFT, the display power consumption is reduced. LTPO screens support an adaptive refresh rate ranging from 1 Hz to 120 Hz, allowing applications to improve smoothness in scenarios requiring a high refresh rate, while using a low refresh rate in scenarios such as video playback and static UIs to reduce display power consumption and extend battery life. Generally, LTPO refers to the adaptive refresh rate technology.

#### Features

LTPO is an adaptive refresh rate technology that adjusts the display refresh rate on demand to optimize performance and lower power consumption.

LTPO adaptation helps refine frame rate control, reduce computational loads, minimize occasional stuttering, and lower power consumption based on scenarios.

#### Scenario-based Strategies

Implement component-level frame rate management to mitigate stuttering caused by sudden spikes in system load. In scenarios requiring a high refresh rate, proactive adaptation ensures a smooth user experience.

**Avoiding Maximum Frame Rate During Running**

You are not advised to set **expected**, **min**, and **max** in **ExpectedFrameRateRange** all to **120**, as this will interfere with the system's variable frame rate mechanism, increase the load, and affect overall device performance and power consumption.

The main reasons are as follows:

1. The key parameter in ExpectedFrameRateRange is expected (expected frame rate). The system prioritizes executing the frame rate set by expected. If the system struggles to meet the expected frame rate, it will select a more suitable rate between min and max for the application.
2. If the screen resolution of an application is fixed at 120 Hz, the system will prioritize this setting and run at 120 fps, which significantly increases the power consumption. Prolonged use will cause overheating, severely degrading user experience. Unnecessary high frame rates consume more computing power, potentially causing response delays in other scenarios.
3. If the system keeps running at 120 Hz, the variable frame rate capability of the system is invalid in a sense.

**Strategy Suggestions**

|  |  |  |
| --- | --- | --- |
| **Scenario** | **Description** | **Recommended Frame Rate (Case)** |
| High frame rate | Non-continuous animation effect in almost full screen mode | Application launch, exit, window transition animation, and window movement animation: 90 Hz to 120 Hz |
| Medium frame rate | Continuous animations with large change areas, non-full-screen gesture animations, and transition animations | Live video comments and automatic page turning effect: 60 Hz Animation effect of swiping left on the QQ home page: 60 Hz Animation effect when a user touches the plus sign (+) in the upper right corner of WeChat: 60 Hz to 120 Hz Swipe within TikTok to switch between videos, and swipe in Gallery to switch between images: 60 Hz |
| Low frame rate | Small-area animation and micro animation | Turntable animation in the lower right corner of a short video: 15 Hz to 30 Hz Page refresh loading animation: 20 Hz to 30 Hz Animation when the drag bar on the right of the sliding list disappears: 15 Hz to 30 Hz As for the complex micro animation effect, adjust the frame rate based on the actual effect. |
| Following the source frame rate | Illustration animation and fixed source frame rate animation | The frame rate is the same as that of the content source. You are not advised to use a high frame rate for a long time. Icon animation on the shopping application home page Chat emoticons Navigation main page |

#### Power Consumption Measurement Tool

#### Displaying the Real-time Refresh Rate of a Mobile Phone

Toggle on **Show refresh rate**: Choose **Settings** > **Developer options** > **Show refresh rate**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/8f1efuaATWupJBwVKv0jZQ/en-us_image_0000002795404228.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D7583AD6835FE6CF896A9A33CDF24AAFF249C341C02BA3EDF80588313069608)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/4any1OwCSFi1G3B2gF_WmA/en-us_image_0000002823964223.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=502D300785C7530A4B5CE26C446AC8AF77B051627500ED0624AFD5C94AFE49BA)

#### Testing the Power Consumption of a Mobile Phone using the Profiler

1. Start the program and deploy it on a real mobile phone.

2. Open the Profiler and select the device, application, and process to be monitored. If the application is not started, the device and application options are empty. In this case, the Profiler cannot start performance analysis.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/uiohdfUUTj2fq5ozAk6XHA/en-us_image_0000002823964217.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF6BE2C45C3C9277F87909D7FA537B9363D49DAA51C3EF45FF882196A5ABD335)

The yellow polyline in the figure shows the power consumption of the entire device. A positive slope indicates that the device is consuming power, and a negative slope indicates that the device is charging.

3. Click the launch icon on the **Realtime Monitor** page to control the session recording status.

4. When you hover the mouse pointer over a lane, a vertical time marker will appear at the corresponding time point on the timeline, and a tooltip will display detailed metrics for the lane. When you hover the pointer over the timeline, all lanes will simultaneously display vertical time markers and tooltips at the selected time point, allowing users to compare metrics across all monitored parameters in real-time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/OGr2tkDTS3etWII0R7ijnQ/en-us_image_0000002795404234.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCC82605C49E55AB32BE7E923B5DAF60EA81F845E2F55858E0A94AB3BD26CF18)

The testing approach employed in this document involves running the application for 30 seconds, recording power consumption data every 3 seconds, and calculating the average power consumption from the 6th to the 21st second at five nodes. This is because the device runs stably and power consumption is stable during this period

#### Application Scenarios

#### Scenario Description

On a device with an LTPO screen, the variable frame rate capability based on the display content can achieve a balance between performance experience and power consumption. HarmonyOS supports this capability. You can use the variable frame rate APIs to develop related services.

The variable frame rate capability allows you to specify the frame rate in different scenarios. Typical use scenarios are as follows:

- Configure the frame rate parameter for property animations or explicit animations. For details, see Requesting Frame Rates for Animations.
- Request an independent frame rate for UI components. For details, see Requesting Frame Rates for UI Components.
- Request an independent frame rate for custom content (such as gaming) through XComponent on the native side. For details, see Requesting Frame Rates for Custom Content.

Based on the preceding application scenarios and actual development, this topic describes two typical cases.

The expected frame rate may not be fully realized, as it is constrained by system capabilities and screen refresh rate limitations.

#### LTPO-based Loop Animation

For an animation that runs in an infinite loop, such as a turntable animation, special attention should be paid to setting the variable frame rate of the animation. Maintaining a high frame rate for a long time may cause the phone to overheat.

**Demo**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/yGCwBha5Q56rWSYhJLqfNQ/en-us_image_0000002795564174.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6CA95FD3DC781C22F8D75DE33A0171E2C426B0FD5BC95DD773243DB1EBC4BAA)

**Power Consumption Comparison**

Use **DisplaySync** to implement the turntable animation. You can obtain the power consumption difference by setting the variable frame rate.

For details about the power consumption test method, see Chapter 2.

Open the screen refresh rate settings on the phone to view changes in the refresh rate. Use the Profile to view the power consumption changes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/YV2Ry0LgT3Gj1OWIewuqDQ/en-us_image_0000002824004205.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3720DEA996B6D7347E06B69C0C3FABF54B1888EEF6466258A58E88AAD10B732)

It can be learned from the figure that power consumption decreases with the screen refresh rate.

By passing the **ExpectedFrameRateRange** parameter, the screen leverages the LTPO technology to dynamically reduce power consumption. Since the screen does not maintain the highest refresh rate constantly, overall power consumption stays at a relatively low level.

**Description**

Import the module.

```
import { displaySync } from '@kit.ArkGraphics2D';
import { NUM_1, NUM_25, NUM_40 } from '../constant/Constant';
```

Define and build the **DisplaySync** object.

```
private backDisplaySyncSlow?: displaySync.DisplaySync = undefined;
private backDisplaySyncFast?: displaySync.DisplaySync = undefined;
```

Define the image component and add the rotation method.

```
Row() {
  Image($r('app.media.avatar'))
    .height(NUM_40)
    .width(NUM_40);
}
.rotate({
  x: 0,
  y: 0,
  z: 1,
  centerX: '50%',
  centerY: '50%',
  angle: this.rotateAngle
});
```

Sets the frame rate and registers the subscription function using **DisplaySync** instances.

```
let range: ExpectedFrameRateRange = {
  expected: 30,
  min: 0,
  max: 120
};
this.backDisplaySyncSlow.setExpectedFrameRateRange(range); // Setting the frame rate
```

The code implementation is as follows:

```
import { displaySync } from '@kit.ArkGraphics2D';
import { NUM_1, NUM_25, NUM_40 } from '../constant/Constant';

@Entry
@Component
struct Index {
  @State drawFirstSize: number = NUM_25;
  @State rotateAngle: number = NUM_1;
  @State drawSecondSize: number = NUM_25;
  private backDisplaySyncSlow?: displaySync.DisplaySync = undefined;
  private backDisplaySyncFast?: displaySync.DisplaySync = undefined;
  private isBigger30: boolean = true;

  aboutToDisappear() {
    if (this.backDisplaySyncSlow) {
      this.backDisplaySyncSlow.stop(); // DisplaySync enable off
      this.backDisplaySyncSlow = undefined; // Empty the instance
    }
    if (this.backDisplaySyncFast) {
      this.backDisplaySyncFast.stop(); // DisplaySync enable off
      this.backDisplaySyncFast = undefined; // Empty the instance
    }
  }

  CreateDisplaySyncSlow(): void {
    // Defining the Desired Drawing Frame Rate
    this.backDisplaySyncSlow = displaySync.create(); // Creating a DisplaySync Instance
    let range: ExpectedFrameRateRange = {
      expected: 30,
      min: 0,
      max: 120
    };
    this.backDisplaySyncSlow.setExpectedFrameRateRange(range); // Setting the frame rate

    let draw30 = (intervalInfo: displaySync.IntervalInfo): void => {
      if (this.isBigger30) {
        this.rotateAngle += 1;
      } else {
        this.rotateAngle -= 1;
        if (this.rotateAngle < NUM_25) {
          this.isBigger30 = true;
        }
      }
    };

    this.backDisplaySyncSlow.on('frame', draw30); // Subscribing to frame events and registering subscription functions
  }

  build() {
    Column() {
      Row() {
        Image($r('app.media.avatar'))
          .height(NUM_40)
          .width(NUM_40);
      }
      .rotate({
        x: 0,
        y: 0,
        z: 1,
        centerX: '50%',
        centerY: '50%',
        angle: this.rotateAngle
      });

      Row() {
        Button('Start')
          .onClick(() => {
            if (this.backDisplaySyncSlow === undefined) {
              this.CreateDisplaySyncSlow();
            }
            if (this.backDisplaySyncSlow) {
              this.backDisplaySyncSlow.start(); // DisplaySync enable off
            }
          });
      };
    };
  }
}
```

In the preceding code, you can set **ExpectedFrameRateRange** for **DisplaySync** so that the system can adjust the screen refresh rate based on the setting. To cancel the setting of **ExpectedFrameRateRange**, comment out the following code:

```
let range: ExpectedFrameRateRange = {
  expected: 30,
  min: 0,
  max: 120
};
this.backDisplaySyncSlow.setExpectedFrameRateRange(range); // Setting the frame rate
```

You are not advised to set **expected**, **min**, and **max** in **ExpectedFrameRateRange** all to **120**, as this will interfere with the system's variable frame rate mechanism, increase the load, and affect overall device performance and power consumption.

For example, setExpectedFrameRateRange({ expected: 120, min: 120, max: 120 }).

#### LTPO-based Slider

**Demo**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/AMNdzWctS8Sjiz29GJ1ZUA/en-us_image_0000002795564178.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=E845A54EED8024A12DFB748CB2ECE8FCCE0F51C566A6B4A913AEADACEFB3166F)

**Power Consumption Comparison**

To implement scrolling animation using **animateTo**, variable frame rate settings can be used to observe power consumption differences.

For details about the power consumption test method, see Chapter 2.

Enable the frame rate monitoring feature on the phone to view frame rate changes, and use the Profile to monitor changes in power consumption.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/6nNX6TA7QoWXV7dCB8pkqQ/en-us_image_0000002823964219.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=075CBC24209F31CD0DB0C05897413F2E51655418BDB8DAA20A9A3A871B1AACE0)

It can be learned from the figure that power consumption decreases with the screen refresh rate.

By passing the **ExpectedFrameRateRange** parameter, the screen leverages the LTPO technology to dynamically reduce power consumption. Since the screen does not maintain the highest refresh rate constantly, overall power consumption stays at a relatively low level.

**Code Implementation**

Add the **onVisibleAreaChange** event to the slider and increase the current value of the slider to **100** in the callback.

```
Slider({ value: this.curTime, min: 0, max: 100 })
  .enabled(false)
  .height(NUM_4)
  .width(NUM_320)
  .trackThickness(NUM_3)
  .blockColor(Color.Red)
  .blockSize({ width: 4, height: 4 })
  .onVisibleAreaChange([NUM_0_0, NUM_1_0], (isVisible: boolean, currentRatio: number) => {
    if (isVisible) {
      this.getUIContext().animateTo({
        duration: DURATION,
        iterations: -1,
        expectedFrameRateRange: {
          expected: 30,
          min: 0,
          max: 120,
        },
      }, () => {
        if (this.curTime >= NUM_100) {
          this.curTime = 0;
        }
        for (let i = 0; i < NUM_101; i++) {
          // eslint-disable-next-line @performance/hp-arkui-no-state-var-access-in-loop
          this.curTime += 1;
        }
      });
    }
  });
```

#### Summary

In summary, the LTPO technology enables dynamic control of animation refresh rates, reduces screen power consumption, extends battery life, and enhances user experience. During development, you are advised to use the variable frame rate APIs to leverage these power optimization benefits.

#### Sample Code

- Implementing Smooth Browsing

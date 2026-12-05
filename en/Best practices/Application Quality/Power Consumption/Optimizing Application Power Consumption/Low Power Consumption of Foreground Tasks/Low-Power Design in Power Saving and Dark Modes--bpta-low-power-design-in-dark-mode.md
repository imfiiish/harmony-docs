---
title: "Low-Power Design in Power Saving and Dark Modes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-low-power-design-in-dark-mode
fileName: bpta-low-power-design-in-dark-mode
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks"
updated: "2026-11-23 13:53:23"
---
# Low-Power Design in Power Saving and Dark Modes

#### Overview

Low-power design refers to the use of a series of technologies and policies to reduce device power consumption during task execution, thereby extending battery life and operational time. For portable mobile devices like smartphones, battery life directly impacts user experience and brand satisfaction. Longer battery life reduces the charging frequency, improving outdoor use experience. To enhance battery endurance, various technologies and methods can be adopted to reduce power consumption and optimize battery management—such as refining software algorithms, adjusting screen brightness, and optimizing display settings. Among these, power saving mode and dark mode are commonly used power optimization techniques:

- Power saving mode: reduces system power consumption by adjusting device settings such as lowering the screen brightness and reducing the CPU performance.
- Dark mode: adjusts the background color of applications to dark tones like black or dark gray.

To effectively measure the power consumption of your phone when it is running, DevEco Profiler provides the real-time monitoring capability to help you monitor the usage of device resources (such as CPU, memory, FPS, GPU, and energy). The energy data is updated every 3 seconds, displaying the total power consumption and the power consumption of each power-consuming component (including CPU, Display, GPU, Location, and Other) in a statistical period. Based on the industry indicators and actual user experience, the experiment mainly compares the power consumption of screen display, CPU, and GPU, and final total power consumption. The key indicators are as follows:

- Display power consumption: Screen display is one of the main reasons of power consumption. Key factors that affect display power consumption include screen brightness, display content, and refresh rate.

- CPU power consumption: A high-performance task usually requires more CPU computing capabilities, resulting in relatively high CPU power consumption. Key factors that affect the CPU power consumption include CPU working frequency, power consumption management policy, and task scheduling and allocation.
- GPU power consumption: It is similar to CPU power consumption. A high-performance graphics task causes relatively high GPU power consumption. Key factors that affect GPU power consumption include working frequency, workload, content drawing, resolution, and drawing frame rate.
- Total power consumption: Refers to the total power consumption of a device in a specific usage scenario, including screen display, CPU computing, GPU graphics processing, and others. It reflects the overall power consumption of a device.

This topic uses the HMOS World app as an example to verify the impact of power saving mode and dark mode on smartphone power consumption, and observe changes in power consumption. In addition, two measures of actively reducing the application brightness and stopping redundant animations are discussed to test the power consumption under different conditions. Below shows experimental results:

- Active power saving mode: After this mode is enabled, the system automatically adjusts configuration items such as screen brightness and screen-off time, thereby significantly reducing the power consumption of the display module. The total power consumption is reduced by approximately 12%.
- Active dark mode: After this mode is enabled, the OLED screen uses fewer pixels and less backlight to achieve lower brightness and contrast. Compared with the normal mode, the total power consumption is reduced by approximately 24.5%.
- Active screen brightness adjustment: The application reduces the screen brightness, lowers the power consumption of the display, and extends the device's battery life. Compared with the normal mode, the total power consumption is reduced by approximately 36.9%.
- Redundant animation suspension: Redundant animation rendering refers to drawing unnecessary or repeated animation effects on the screen. By stopping redundant animations, the workload of the GPU can be reduced, thereby reducing the power consumption of the GPU. Compared with the normal mode, the total power consumption is reduced by approximately 40.2%.

The final comparison of total power consumption, measured under conditions of enabling power saving mode, dark mode, screen brightness adjustment, and redundant animation suspension, is shown in the following figure.

**Figure 1**Total power consumption comparison (compared with the normal mode) 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/xYQrICIhTCeJQn8uJwv--g/en-us_image_0000002824004671.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=426A4D5AEE25F814C53BA656B25C047B2232794CF88C6E9B39A0ED2E8164458C)

#### Power Consumption Measurement Tool

#### DevEco Profiler

Integrated in DevEco Studio, DevEco Profiler (Profiler for short) is a powerful performance profiling tool, offering a visualized picture of your application/service's resource usage and allows you to efficiently locate faults and navigate to problematic code. To use Profiler to test the power consumption of an application, perform the following steps:

1. Open Profiler in DevEco Studio in any of the following ways:
  - On the top menu bar of DevEco Studio, choose View > Tool Windows > Profiler.
  - Click Profiler on the bottom toolbar of DevEco Studio.
  - Double-press Shift or press Ctrl+Shift+A to enable search and search for Profiler.
2. Connect the device to the computer using a USB cable.
3. In Profiler, select the application to be tested and enable Realtime Monitor.
4. Perform application operations on the device, such as browsing web pages and playing videos.
5. View the result. The real-time usage of energy resources in the time window is displayed in the right pane. Hover the mouse cursor over any position in the chart to open the timeline and move the cursor to view the real-time information at different points of time.

The following figure shows the power consumption of Profiler. For details, see [Real-Time Monitoring for Problem Demarcating](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/realtime-monitor).

**Figure 2**ProfilerEnergy module 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/UO_OBq6JQz2SK8vT0mM00g/en-us_image_0000002795564626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C7242415DC991DF2B4026FF3AC8E7251A1F7297E956DEDF2C2F2CFE65C000F5)

- The preceding figure displays the real-time usage of the CPU, memory, FPS, GPU, and energy resources in the time window. Hover the mouse cursor over any position in the chart to open the timeline and move the cursor to view the real-time information at different points of time.
- The energy data is updated every 3 seconds, displaying the total power consumption and the power consumption of each power-consuming component (including CPU, Display, GPU, Location, and Other) in a statistical period.

#### Programmable Power Supply

The programmable power supply is a device that can control parameters such as the voltage, current, power, and resistance. It can output the corresponding voltage and current according to the specified parameters to meet different test requirements. The programmable power supply can simulate different load conditions through programming control to test the power consumption of applications under different loads. You can leverage the test results to understand application energy consumption characteristics and perform optimizations.

To test the power consumption of an application by using the programmable power supply, perform the following steps:

1. Connect to a device: Connect the programmable power supply to the power input end of the device to be tested and ensure that the connection is correct.
2. Set test conditions: Set test conditions on the programmable power supply, including the voltage, current, and power.
3. Perform application operations: Run the application to be tested on the device, and perform application operations, for example, browsing web pages and playing videos.
4. Collect data: During the test, the programmable power supply records the power consumption data of a device in real time, including the voltage, current, and power.

#### Power Saving Mode

#### Principles

By default, HarmonyOS provides three power modes:

- Normal mode: Default power mode, in which the system brightness, screen-off time, and sleep time meet the requirements of most users.
- Performance mode: Power mode that emphasizes the performance, such as increasing the system brightness, disabling the screen-off time, and preventing the system from entering the sleep mode.
- Power saving mode: Power mode that emphasizes power saving performance, such as reducing the system brightness and shortening the time to enter screen-off.
  After the power mode is switched, the following configuration items are modified:

- Screen-off time: You can set the time to enter screen-off or disable the screen-off function. The display module is involved.
- Auto brightness adjustment: You can enable or disable the auto brightness adjustment function. The sensor and display modules are involved.
- Auto screen rotation: You can enable or disable the auto screen rotation function. The sensor and display modules are involved.
- System brightness: The value ranges from 0 to 255. The display module is involved.
- Vibration switch: You can enable or disable the vibration function. The motor module is involved.

In terms of power management, HarmonyOS automatically switches the power mode by changing the configuration items. For example, in normal mode, the system automatically adjusts screen orientation to ensure that the user can obtain an optimal visual effect in both landscape and portrait modes. In power saving mode, the system disables autorotation to reduce power consumption caused by orientation changes.

#### Scenario Case

When the battery level of a device is low, the system can switch to the power saving mode to reduce power consumption and extend battery life. Applications collaborate with the system's power saving mode to intelligently adjust power consumption policies, adapting to low-battery conditions to prolong battery life and provide a stable and lasting user experience.

Perform the following steps to obtain the current power mode of the device:

1. Import the system power management module **power**, which provides APIs for restarting and shutting down the system and querying the screen status.
2. Call the **getPowerMode** method of **power** to obtain the power mode of the current device.

In power saving mode, the code for obtaining the current power mode of the system is as follows:

```
// Introduction of power module
import { power } from '@kit.BasicServicesKit';
import { LearningResource } from '../model/LearningResource';
import { ActionButtonView } from './ActionButtonView';
import { ArticleCardButtonView } from './ArticleCardButtonView';

@Component
export struct ArticleCardView {
  @Prop isLiked: boolean = false;
  @Prop isCollected: boolean = false;
  @ObjectLink articleItem: LearningResource;
  onCollected?: () => void;
  onLiked?: () => void;

  build() {
    Row({ space: 16 }) {
      Column() {
        Row() {
          ActionButtonView({
            imgResource: $r('app.media.ic_eye_open'),
            count: this.articleItem.viewsCount,
            textWidth: $r('app.float.view_count_icon_width')
          })
          // Use getPowerMode to get the power mode of the current system and determine whether it is currently a power-saving mode.
          if (power.getPowerMode() == power.DevicePowerMode.MODE_POWER_SAVE) {
            ActionButtonView({
              imgResource: this.isLiked ? $r('app.media.btn_good_on') : $r('app.media.btn_good_normal'),
              count: this.articleItem.likesCount,
              textWidth: $r('app.float.like_icon_width')
            })
              .onClick(() => {
                this.onLiked?.();
              })
          } else {
            ArticleCardButtonView({
              clickAnimationPath: 'common/lottie/liked_lottie.json',
              cancelAnimationPath: 'common/lottie/cancel_liked_lottie.json',
              isClicked: this.isLiked,
              count: this.articleItem.likesCount,
              articleId: this.articleItem.id,
              textWidth: $r('app.float.like_icon_width'),
              type: 'like',
              onClicked: this.onLiked,
              normalImage: $r('app.media.btn_like_normal'),
              onImage: $r('app.media.btn_like_on')
            })
          }
        }
        .width('100%')
        .justifyContent(FlexAlign.SpaceBetween)
      }
      .layoutWeight(1)
      .height('100%')
      .justifyContent(FlexAlign.SpaceAround)
    }
  }
}
```

#### Power Consumption Analysis

You can compare power consumption of the normal mode and power saving mode in terms of the total power consumption and the power consumption of the CPU, GPU, and display modules. The data measured by Profiler of DevEco Studio is as follows.

**Figure 3**Power consumption comparison before and after enabling the power saving mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/kyBXDzHCSoGmtjylrAoLTg/en-us_image_0000002795564634.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D82B51ABCFC985AD257448D2944BA15C2ED0FD36B8303D85C1A35F53CC8C650)

The test data shows that:

1. The power consumption of the CPU and GPU modules remains unchanged. This indicates that the power consumption of the two modules is relatively stable under the test conditions and is not affected by the power saving mode.
2. The power consumption of the display module decreases by 13.2%. This indicates that the power saving mode has a significant impact on power consumption of the display module.
3. The total power consumption decreases by about 12.0%.

This indicates that the power saving mode has a significant effect on power saving. By decreasing brightness and enabling auto brightness, the power consumption of the display module is reduced, thus lowering the total power consumption.

#### Dark Mode

#### Principles

Enabling the dark mode can further reduce power consumption. First, the dark mode uses fewer pixels and backlights, thereby reducing power consumption. Besides, this mode can turn off pixels on the OLED screen, which further reduces power consumption. During actual development, the application needs to adapt to the dark mode based on the current device status. You can set hierarchical parameters to implement this function.

1. Create a resource directory and read data by layer based on the color mode.
2. In the **color.json** file, design the data to be read by the corresponding component.

#### Scenario Case

After the power saving mode is enabled, further enabling the dark mode in the "My" page can bring significant benefits to the display module. The steps to apply the dark mode are as follows:

1. Create a dark mode resource folder: In the **resources** file of the project, create a dark mode resource folder, as shown in Figure 1.
  **Figure 4**Creating a dark mode resource folder 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/60L7FK5fS6m73nFsga9V7g/en-us_image_0000002795404688.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FE0E33C3485478AE3DE7C72691C1AC8D21763093DA4798CEB6651A3EFC39FBF)
2. Adapt resource files: Design color and icon resource files for the GUI in dark mode.
3. Set the dark mode style in the theme: Define the dark mode style in the theme of the application, including the background color, text color, and icon color.
4. Implement dynamic mode switching: Implement the function of dynamically switching between dark mode and light mode in the application, allowing users to switch the interface mode at any time based on their preferences.
5. Test and optimize: After the dark mode is implemented, carry out a thorough test to ensure that the display effect and user experience in dark mode meet the expectation and provide friendly prompts and guidance for users.

**Figure 5**Dark mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/nWjxaJjtRO-D4rjoCGkDgg/en-us_image_0000002824004665.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E5F18A7C311D3663268ADFD95D52B5968C162D961FA69A795FAACF2B81236A9)

#### Power Consumption Analysis

You can compare the power consumption before and after enabling the dark mode for the same GUI, including the total power consumption and the specific power consumption of the CPU, GPU, and display modules. The data measured by Profiler of DevEco Studio is as follows.

**Figure 6**Power consumption comparison before and after enabling the dark mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/qIYYRXkXTrq-0sb1xNFqmg/en-us_image_0000002823964679.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=D56AE6A19A4D1E49044BB61FDEFD6AAF0788013E3C37202151DFE7FC395C9F36)

Based on the test data analysis, the following conclusions are drawn:

1. The power consumption of the CPU and GPU modules remains stable. This indicates that the power consumption of the CPU and GPU is not affected by the dark mode under the current test conditions.
2. The power consumption of the display module decreases by 21.9%.
3. Based on the preceding data, the total power consumption decreases by 12.5%.

The results show that the use of the dark mode effectively reduces the overall power consumption of the device. In the dark mode, a quantity of pixels that need to be lit up is reduced, thereby effectively reducing power consumption of the display module.

#### Other Optimization Measures

#### Introduction

In power saving mode and dark mode, the following optimization methods are commonly used based on different application scenarios:

- Decrease auto brightness: You can decrease auto brightness of an application to reduce the power consumption of the display and prolong the battery life of the device.
- Lower the auto volume: Lowering the device volume can reduce power consumption, especially when you are using a headset or speaker. This optimization method can reduce the power consumption of the device to some extent and prolong the battery life.
- Remove redundant animations: Removing excessive page switching animations and icon animations can reduce the system power consumption.
- Cache and download videos in aggregation mode: It is recommended that a large amount of video content be downloaded at a time over Wi-Fi, instead of being downloaded at a low traffic rate continuously (for example, the download is performed every 20s and each download takes 3s to 5s).

By adopting the above optimization methods, device power consumption can be reduced in both power saving mode and dark mode, extending battery life and enhancing user experience. Based on the test data, you can clearly understand the impact of different optimization methods on the power consumption of the device, thus providing better guidance for the actual optimization.

#### Scenario Case

During application design and development, you can take various optimization methods to reduce power consumption in different application scenarios. For example, for video applications, lowering screen brightness, adjusting screen refresh rate, and disabling unnecessary backlight can effectively reduce the power consumption. For audio applications, disabling unnecessary sensors and minimizing CPU load can reduce power consumption. It is important to select proper optimization methods based on scenarios to help devices minimize power consumption and provide optimal performance and user experience in different application scenarios.

- Decrease auto brightness.

Steps to actively reduce application brightness:

1. Check whether the dark mode is used based on the context configuration of UIAbility.
2. Call [getMainWindowSync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage#getmainwindowsync9) of **WindowStage** to obtain the **Window** object of the current main window.
3. Call [setWindowBrightness()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbrightness9) of the **Window** object to set the screen brightness of the current application.

The code implementation for enabling the application to actively reduce screen brightness in dark mode is as follows:

```
export default class EntryAbility extends UIAbility {
  // ...
  onWindowStageCreate(windowStage: window.WindowStage): void {
    // ...
    // Determine whether it is currently in dark mode.
    if (this.context?.config?.colorMode == ConfigurationConstant.ColorMode.COLOR_MODE_DARK) {
      try {
        let windowClass = windowStage.getMainWindowSync();
        // Set the brightness of the current application window
        windowClass.setWindowBrightness(0.2, (err) => {
          if (err.code) {
            console.error('Failed to set the brightness. Cause: ' + JSON.stringify(err));
            return;
          }
          console.info('Succeeded in setting the brightness.');
        });
      } catch (exception) {
        console.error('Failed to set the brightness. Cause: ' + JSON.stringify(exception));
      }
    }
  }

  // ...
}
```

- Remove redundant animations.

In the HMOS World application, animations for likes and favorites consume more resources in power saving mode and dark mode. These redundant animations can be disabled using the following steps:

1. Import the power management module.
2. Obtain the current power mode of the device through [getPowerMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-power#powergetpowermode9) of the power module, and determine whether the current mode is a power saving mode.
3. Remove or replace redundant animations based on the actual scenario.

**Figure 7**Removing redundant animations in power saving and dark modes 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/qe5Hs-0XQ2eQ3VDwhe-lKA/en-us_image_0000002795404682.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5467BF774CDB0547204969D79AD1CD2F7526A3D33D982773A1EEFC66DDAA100)

The code implementation for removing like and favorite animations in power saving mode is as follows:

```
import { power } from '@kit.BasicServicesKit';
import { ArticleCardButtonView } from './ArticleCardButtonView';
import { ActionButtonView } from './ActionButtonView';
import { LearningResource } from '../model/LearningResource';

@Component
export struct ArticleCardView {
  @Prop isLiked: boolean = false;
  @Prop isCollected: boolean = false;
  @ObjectLink articleItem: LearningResource;
  onCollected?: () => void;
  onLiked?: () => void;

  build() {
    Row({ space: 16 }) {
      Column() {
        Row() {
          ActionButtonView({
            imgResource: $r('app.media.ic_eye_open'),
            count: this.articleItem.viewsCount,
            textWidth: $r('app.float.view_count_icon_width')
          })
          // Determine whether it is a power-saving mode
          if (power.getPowerMode() == power.DevicePowerMode.MODE_EXTREME_POWER_SAVE) {
            // Set up likes and favorite pictures
            ActionButtonView({
              imgResource: this.isLiked ? $r('app.media.btn_good_on') : $r('app.media.btn_good_normal'),
              count: this.articleItem.likesCount,
              textWidth: $r('app.float.like_icon_width')
            })
              .onClick(() => {
                this.onLiked?.();
              })

            ActionButtonView({
              imgResource: this.isCollected ? $r('app.media.btn_favorites_on') : $r('app.media.btn_favorites_normal'),
              count: this.articleItem.collectionCount,
              textWidth: $r('app.float.star_icon_width')
            })
              .onClick(() => {
                this.onCollected?.()
              })
          } else {
            // Set the lottie animation of likes and collections
            ArticleCardButtonView({
              clickAnimationPath: 'common/lottie/liked_lottie.json',
              cancelAnimationPath: 'common/lottie/cancel_liked_lottie.json',
              isClicked: this.isLiked,
              count: this.articleItem.likesCount,
              articleId: this.articleItem.id,
              textWidth: $r('app.float.like_icon_width'),
              type: 'like',
              onClicked: this.onLiked,
              normalImage: $r('app.media.btn_like_normal'),
              onImage: $r('app.media.btn_like_on')
            })

            ArticleCardButtonView({
              clickAnimationPath: 'common/lottie/collected_lottie.json',
              cancelAnimationPath: 'common/lottie/cancel_collect_lottie.json',
              isClicked: this.isCollected,
              count: this.articleItem.collectionCount,
              articleId: this.articleItem.id,
              textWidth: $r('app.float.star_icon_width'),
              type: 'collect',
              onClicked: this.onCollected,
              normalImage: $r('app.media.btn_collect_normal'),
              onImage: $r('app.media.btn_collect_on')
            })
          }
        }
        .width('100%')
        .justifyContent(FlexAlign.SpaceBetween)
      }
      .layoutWeight(1)
      .height('100%')
      .justifyContent(FlexAlign.SpaceAround)
    }
  }
}
```

#### Power Consumption Analysis

For the same UI, after the power saving mode and dark mode are set, test the power consumption of CPU, GPU, and display modules—along with total power consumption—before and after implementing active application brightness reduction and removing redundant animations. The data measured by Profiler of DevEco Studio is as follows.

**Figure 8**Power consumption comparison before and after decreasing auto brightness

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/wUmaIJdOSJuWsfhBGY_xiw/en-us_image_0000002824004659.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=D20FDF3A6768843640681B87189A6865EC3B9966992D4390E83783B6B88A0B27)

**Figure 9**Power consumption comparison before and after removing redundant animations

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/Oc1PhF3jQzaSa2ICcrlv0w/en-us_image_0000002795564632.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AE1C95BDE1F36F621B034578CD0BBA0DD6CB81BF04C415275866247503B8A26)

Test data shows that:

1. Active app brightness reduction primarily impacts the display module, reducing power consumption by about 15.4%.
2. Disabling redundant animations primarily impacts the GPU module, reducing power consumption by about 17.7%.
3. After active brightness reduction is implemented, total power consumption decreases by approximately 12.4%. After like and favorite animations are disabled, total power consumption decreases by approximately 3.3%.

#### Summary

As for power consumption optimization of HMOS World, both the power saving mode and dark mode are used, and other optional optimization items are added to test the power consumption of the corresponding GPU and display modules. The test results show that the power consumption significantly decreases after the power saving mode and dark mode are enabled. After the application brightness is reduced and redundant animations are removed, the power consumption of the corresponding module continuously decreases. Below shows the comparison data.

| Performance Metrics | Enable Power Saving Mode | Enable Dark Mode (with Power Saving Mode Enabled) | Active Brightness Reduction (with Power Saving Mode and Dark Color Mode Enabled) |
| --- | --- | --- | --- |
| Module power consumption decrease rate | 13.2% | 21.9% | 15.4% |
| Total power consumption decrease rate | 12.0% | 12.5% | 12.4% |

The following table lists the comparison data of removing redundant animations on the basis that the power saving mode and dark mode are enabled and the app brightness is proactively reduced.

|  | GPU Power Consumption Decrease Rate | Total Power Consumption Decrease Rate |
| --- | --- | --- |
| Redundant animations removed | 17.7% | 3.3% |

Based on the above data, enabling power saving mode and dark mode can significantly reduce device power consumption.

- The power saving mode effectively extends battery life, reduces power consumption, and minimizes heat generation, extending the usable duration of the device for users.
- Compared with UIs with bright colors, the dark mode can significantly reduce power consumption on the OLED and AMOLED screens because the corresponding pixels are turned off when the screen is black. Additionally, it reduces glare in nighttime or low-light environments, improving visual comfort.
- In addition to the power saving mode and dark mode, the optimization measures customized for specific scenarios can further reduce the power consumption of devices. These measures precisely meet user needs, offering personalized and efficient power-saving solutions.

During application development, you can adopt specific technical measures to reduce application power consumption, delivering energy-efficient experiences for users and addressing their needs for extended battery life.

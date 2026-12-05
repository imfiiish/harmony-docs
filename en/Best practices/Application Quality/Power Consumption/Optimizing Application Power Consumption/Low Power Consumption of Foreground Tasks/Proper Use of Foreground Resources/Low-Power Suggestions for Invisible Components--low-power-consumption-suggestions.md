---
title: "Low-Power Suggestions for Invisible Components"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/low-power-consumption-suggestions
fileName: low-power-consumption-suggestions
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks > Proper Use of Foreground Resources"
updated: "2026-11-23 13:53:29"
---
# Low-Power Suggestions for Invisible Components

#### Overview

To display a component on the screen, at least the following **four elements** must be met:

- The component is successfully mounted to the ArkUI tree.
- The component is located within the screen.
- The component is not blocked by sibling nodes, and its parent component is not blocked by other parent components.
- The developer does not set visibility to Hidden.

When you develop application pages with complex layers and deep structures, the display and hiding of components are often affected by multiple factors. In HarmonyOS, some common issues about the invisible component refresh are handled. For example, in lifecycle events such as [onBackground](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-lifecycle#onbackground)() and [aboutToDisappear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttodisappear)(), the system stops various behaviors of components to ensure power consumption. However, in some other cases, after a component is not displayed on the screen, the component may still generate drawing tasks, causing refresh issues of different degrees and redundant drawing issues. The following lists some scenarios where third-party adaptation is required:

- The drawing effect of components such as ImageAnimator, Canvas, XComponent, and Video is usually controlled by the controller configured by the developer. When the system detects that the component is invisible, the custom controller implemented by the third party and the custom drawing process tasks related to the component cannot be stopped by the system.
- After a normal animation component is invisible but still mounted to the component tree, the component is not destructed. For example, in a long list scrolling scenario, when an animation component is briefly scrolled out of the screen, there is a possibility that the component will be redrawn and refreshed at the next opportunity. The build status and playback progress before the component is scrolled out need to be inherited. In this case, the system does not suppress the refresh of the component.
- The component is within the screen, but due to its special structure, it is completely obscured by another page or component. Considering the user's actual operational needs, as well as factors such as transparency and blur effects of the upper-layer components, the system will not terminate the behavior of the obscured component. Instead, it relies on third-party developers to detect this obscuration event and control the obscured component to stop refreshing.
- Animation components such as Video and Web, even after being unmounted from the ArkUI tree, continue to execute tasks like decoding and web rendering, causing the buffer to continuously idle. You need to ensure that the rendering controller does not play when the component is built in offline mode, and stop the rendering controller when the component is unmounted.

To help developers locate components where idle running occurs, the [self-check tool for invisible animations](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-frontend-invisible-animation-analysis) is available in the current system. This document focuses on the UI refresh issues among the three types of issues: Vsync redundant signals, UI refresh, and buffer self-drawing. You can use [ArkUI Inspector](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-inspector) to conveniently and intuitively view the ArkUI component tree structure and key variable information. You can select **Show Hidden Components** to find more hidden components that are not destructed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/KJHrMqjHShKsH3J7azaaFw/en-us_image_0000002823965093.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBF31438A09CA5EBB3FC4A8EF524E770437303E288857DC4043F4996843A8930)

The following are some common causes of idle running.

| Category | Possible Situation |
| --- | --- |
| Visibility properties | Position: The animation is located outside the screen.Visibility: The animation enters the hidden state.zIndex: The animation is blocked by the Z axis. |
| Page structure | Page redirection: When navigating using Tab and Navigation, the components of the original page do not stop their activities.Refresh: custom refresh animationPop-up window: dialog animation |
| Offline node | If/Else: conditional renderingOffline node build: lazy loading and preloading |

#### Visibility Properties

#### Overview

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/FbuCcfrfQ2Gv6K4P-ET3lg/en-us_image_0000002795405110.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=484D2BB47A3019B468C8DB807B1D122FFC46D484CCBCD8E509958B01CE327D3A)

The following properties affect the visibility of an animation component:

1. Component position: indicates whether the component is located within the screen. As shown in the preceding figure, 2 indicates that the Button component corresponding to 1 is located within the screen.
2. Visibility: indicates whether the component can actively control its hidden state. Enter vis in the Attributes area of ArkUI Inspector. The visibility property of the component is Visible.
3. zIndex: indicates the stacking order of the component relative to its sibling components in a container. A larger zIndex value indicates a higher display level. Search for zIndex in the Attributes area of ArkUI Inspector.

#### Invisible Component Example

**Component position**: As shown in the following figure, the Button component in area 1 is the like component (in hidden state) when the video is played vertically. When the user taps the video to play it in full-screen mode, the page is switched to the landscape mode, and the like component within the screen becomes out of the screen. In this case, the component is still located in the foreground of the page, you may still have a service to run, and the component may still be displayed again at a next moment. Therefore, the system does not block an ongoing behavior of the component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/GX0KSZvkSLaBZT7utMfQow/en-us_image_0000002795405118.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=147B36B7666FE90035E8DFFA6D615D07272812BECFF1011757E8A32201530984)

**visibility**: When the visibility property of a component or its root page is set to **Hidden**, the component is considered invisible. As shown in the preceding figure, the component at 1 is located on the home page (not the current page) of the application. In this case, ArkUI displays a message indicating that the component is not displayed on the screen. After entering the hidden state, most system components stop refreshing due to system restrictions. However, components with independent animation controllers still need to be proactively controlled by third parties.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/d2baFh_XSG2Q_k4FqrYQvQ/en-us_image_0000002824005085.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=68BCFA6F5318ECBF03E96E24DD855B2F0ADC7185B12B45894B3143D5684D8081)

Check the NavDestination corresponding to the component. It is found that the visibility property of the page has been set to **Hidden**. This is because the page that is not at the stack head is regarded as invisible after redirection using Navigation. When all components on the page are traversed, you can detect that the root page has entered the hidden state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/CXdshqcQQVaYGAwKO7_A7g/en-us_image_0000002824005079.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E1A9FC266796C85C161BCEF00B02F30B2FC4DB0A1115D978AA89527D559F25F)

#### Development References

- With the visibility callback, the animation component can perceive its visibility. This method is applicable to visibility detection in most page redirection and in-page sliding scenarios. You can bind variables such as the controller and playback status of an animation component to the visibility callback. When the visibility of the component reaches the threshold, the component is played when it is completely visible and stopped when it is completely invisible. The returned visible area value currentRatio of the callback can be regarded as the area ratio of the current component displayed on the screen. When the properties such as position and visibility of the component change, this API can be used to detect the change. The following is a development example:
  ```
  @Component
  struct MyImageAnimator {
    @State running: boolean = false;
    @State animState: AnimationStatus = AnimationStatus.Initial;
  
    build() {
      ImageAnimator()
        .images([
          {
            src: $r('app.media.background')
          },
          {
            src: $r('app.media.foreground')
          }
        ])
        .width('60%')
        .height('60%')
        .fillMode(FillMode.None)
        .iterations(-1)
        .duration(1000)
        .state(this.running ? AnimationStatus.Running : AnimationStatus.Paused)
        .onVisibleAreaChange([0.0, 1.0], (isExpanding: boolean, currentRatio: number) => {
          if (isExpanding && currentRatio >= 1.0) {
              hilog.info(0x0000, 'Sample', `Component is fully visible. currentRatio: ${currentRatio}`);
              this.running = true;
          }
          if (!isExpanding && currentRatio <= 0.0) {
              hilog.info(0x0000, 'Sample', `Component is fully invisible. currentRatio: ${currentRatio}`);
              this.running = false;
          }
        });
    }
  }
  ```
  **onVisibleAreaChange()** is widely used. Among the four key elements of screen display, it can fully respond to the following events: when a component slides into or out of the screen; when pages are switched using Navigation or Tab where the component resides; when the component is uninstalled. This API needs to calculate the overlapping area between the component and its parent component frame by frame. Therefore, it is recommended that **onVisibleAreaApproximateChange()** be used to reduce the calculation frequency when there are many animation components and the component hierarchy is deep. Generally, if this API is registered with list items in a simple list structure, the visibility calculation of 100 APIs takes less than 500 μs. If you find that the time consumed by H:HandleVisibleAreaChangeEvent in the trace is too long, optimize the load caused by visibility calculation as follows:
  1. Bind the API to the parent component to reduce the number of registrations: You can register the API on the parent component, so that multiple animation components within the parent component can uniformly respond to the callback results of the parent component.
  2. Check whether the component encapsulation structure is too deep. Reduce the use of empty containers, and consider using Builder or other methods to simplify the component structure.
  3. onVisibleAreaApproximateChange(): Compared with onVisibleAreaChange() that calculates the visibility of each frame, this API allows you to set expectedUpdateInterval to trigger the callback at a specified interval, reducing the number of visibility calculations.

- The visibility property is mainly controlled by ArkUI during page redirection. In some scenarios, you need to control it. A component in the hidden state is not removed from the ArkUI tree or destructed. It is skipped when being displayed. Therefore, hidden components can still perform various animations and respond to component refresh events. If you have set the visibility property, ensure that the component does not perform continuous animation after being hidden. You can control it by transferring variables to ensure that the hidden state and the pause state occur at the same time to avoid idle running. The reference is as follows:
  ```
  @Component
  struct VisibilityExample {
    // State to control animation visibility
    @State isHidden: boolean = false
  
    build() {
      Column() {
        // Image animation component with visibility control
        ImageAnimator()
          .images([
            { src: $r('app.media.background') },
            { src: $r('app.media.foreground') }
          ])
          .width('100%')
          .height('30%')
          .duration(600)
          .visibility(this.isHidden ? Visibility.Hidden : Visibility.Visible)
          .state(this.isHidden ? AnimationStatus.Paused : AnimationStatus.Running)
          .iterations(-1) // Infinite loop
  
          // Toggle button for visibility
          Button(this.isHidden ? 'Show' : 'Hide')
            .width('90%')
            .onClick(() => {
              this.isHidden = !this.isHidden
            })
      }
    }
  }
  ```

- zIndex is mainly controlled by third-party developers and is seldom used. Even if the visibility callback is connected, the component does not detect that it is blocked by the Z axis during visibility calculation. The component blocked by the Z axis may still have some content displayed on the screen, or needs to perform its behavior. Therefore, the system does not suppress its refresh behaviors. If the Z-order control is used, you need to pay attention to whether the blocking lasts for a long time and whether the blocked component has continuous animation behavior. You can control the component behavior based on the actual requirements to avoid idle running.

#### Page Structure

#### Overview

ArkUI Inspector not only helps developers analyze component details, but also helps them understand the page structure and lifecycle. For common page redirection structures like Navigation and Tab, you can connect the invisible callback to the component to avoid idle running. However, the visibility callback method does not apply to Refresh and Dialog. If you use custom animations and effects, you can control them based on the structure characteristics. The following describes the characteristics and possible causes of each situation based on the actual pages of the ArkUI Inspector.

#### Navigation

[Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) is the most popular page redirection method in HarmonyOS. Each time a user accesses a new page, the page is pushed to the stack in the NavDestination page structure. When the user returns from the page, the page on the top of the stack is destroyed and exited first. You can find the parallel NavDestination subpage under NavigationContent in the component structure to view the stack relationship. As shown in the following figure, NavBarContent at 1 corresponds to the home page, 2 is the level-2 page entered after the recommendation is tapped on the home page, and 3 indicates the current page. When navigating to a new page, the previous page does not get destructed, instead, its visibility changes to **Hidden**. Components on the page can detect invisible behaviors through invisible callback. As users may return to the previous page to continue the logic execution, the system allows the logic of the previous page to continue. However, you need to stop the refresh behavior of the animation component through visibility detection.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/ztz6513nTzqHF_tacyBX6Q/en-us_image_0000002823965101.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=75FCE302D2C469EF7AE526B39386496F46464CE426804E8B69986BB453A42168)

#### Tabs

Unlike the stack structure of Navigation, the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component is a tiled list structure in which the TabContent components of the same level are connected by a Swiper. By default, the Tabs component builds only the first TabContent instance. As shown in the following figure, the components under TabContent at 1 have been successfully built, but the other three TabContent components are empty, with no ArkUI component instance mounted.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/tpcYnCXDTtezAVI1z2FgPA/en-us_image_0000002795405114.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE80A3691EDBBE25DB4CA56E9787C5549FCEF05F69197026B1FD92505884A39A)

When you click through the tabs to switch to the "yellow" page, you'll notice that the component instances for the first two TabContent pages have already been created. The previous TabContent component remains mounted on the side of the screen due to the default sliding animation of the tabs. It should be noted that the switching animation enabled by default for tabs constructs all TabContent components along the path. For example, when you tap from the first tab to the last tab, the two intermediate TabContent components will also be constructed. Additionally, tabs can preload the specified **TabContent** using [preloadItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#preloaditems12). You should ensure that when building the preloaded **TabContent**, any animations or effects are set to their initial, non-playing states.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/CZUrXR19QQCko-G6xomToQ/en-us_image_0000002795565044.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=027A15E0AAD5352950EBB66336B388B1E38DC359121DC78BE02F5E94B7BE5327)

#### Refresh

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/q6ZE91XTSw2395jm2d0EZw/en-us_image_0000002795405108.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=75E1EE1F021B2D37E1F6486F2D3E6B2DB771C31D6A9FD8C2CC5EEDE4DC95507F)

Refresh is a special page structure. Many developers use [custom Refresh Builder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh#示例3自定义刷新区域显示内容-builder) to customize the refresh display effect. Generally, the size of a created animation component may be greater than that of its parent component. As shown in the preceding figure, the outer container of the apng animation created using Builder does not intersect with the Canvas. The Canvas instance is obscured by the underlying list component and only becomes visible after pulling down the list. In this scenario, using visibility methods like invisible callback may not accurately determine the state. It is recommended that developers use [onStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh#onstatechange) provided by Refresh. When the [RefreshStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh#refreshstatus枚举说明) is 1, 2, or 3, it indicates that the Refresh is in the process of being pulled down or rebounding. During these states, the animation should play, otherwise, the animation should be stopped. The following provides a common control method, which ensures that the custom animation controller status is bound to RefreshStatus and the initial status is not playing.

```
.onStateChange((refreshStatus: RefreshStatus) => {
    // status = 0: not pulled down by default
    // status = 1 or 2: pulling down
    // status = 3: pulling down completed, bouncing back
    // status = 4: refresh completed, returning to the initial state
  if (refreshStatus >= 1 && refreshStatus < 4) {
    this.controller.play();
  } else {
    this.controller.stop();
  }
  hilog.info(0x0000, 'testTag', 'Refresh onStatueChange state is ' + refreshStatus);
})
```

#### Dialog

In HarmonyOS, pop-up windows can be implemented in multiple modes. For example, the [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog) component provided by ArkUI can be used to start a new page in Builder mode to overlay the original page. In this case, the two pages form a sibling node relationship. If the component of the pop-up window blocks the component of the original page, the component of the original page cannot detect the blocking change through visibility callback. If you have used a dialog page with a large area for a long time, you can pause the blocked animation component when the dialog is triggered. If an animation is contained in a dialog, ensure that the creation and destruction lifecycles of the animation component are complete in the Builder to prevent component leakage.

#### Offline Node

#### Overview

When an ArkUI component is in the offline node state, some behaviors can still be executed, but behaviors related to component refreshing and animation will be terminated. However, behaviors such as decoding and self-drawing rendering cannot be interrupted by the system. In addition, the visibility of the component cannot be defined after it is offline. Therefore, if you completely rely on invisible callbacks to control the animation, you need to set the initial status of the animation to not playing when the node is offline. The following are some common offline node application scenarios:

1. if/else conditional rendering: You can control the unloading and mounting of components to the ArkUI tree.
2. Preloading and lazy loading: You can use preloading and lazy loading to load components in advance to optimize the browsing latency. However, you need to manage the status of the components loaded in advance.

#### if/else

Components in the if/else branches execute the Build instruction again each time they are mounted, and are destructed when unmounted. In this case, no rendering is caused by dirty region refreshing on ArkUI. However, if you have registered tasks such as implicit animation, decoding, and self-rendering that need to be displayed on the component, you are advised to leave the task controller empty in the **aboutToDisappear()** callback during component destruction to avoid idle running and memory leaks.

#### Lazy Loading

[Lazy loading](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-lazyforeach-optimization) is widely used in list structures such as List, WaterFlow, and Grid. Components displayed through lazy loading do not need to be fully built at a time. Instead, they are dynamically built on demand within a certain visible range. Combined with the component reuse optimization method, lazy loading optimizes browsing latency and significantly reduces power consumption. However, you need to handle the animation state control of offline effect components carefully to prevent additional load from offline components generated through lazy loading. As shown in the following figure, in a list structure that uses **LazyForEach** to implement lazy loading, if **CacheCount** is not **0**, some ListItem items are created offline for loading in addition to the current ListItem. These offline-loaded list items will not be displayed in ArkUI Inspector, but will be mounted to the tree when they need to be displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/H0KntjF1TGOqeUIRfGL66Q/en-us_image_0000002824005089.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2A0580D63E4FE921D78D44CA5C39F4388FFD31FEFCB8D27D9943F494B3C5051)

On the page shown in the preceding figure, set **CacheCount** of **LazyForEach** to **10**. At this time, there are seven list items on the screen. Listen to **aboutToAppear()**, **onDidBuild()**, and **onVisibleAreaChange()** of each list item and output logs. The results are shown in the following figure.

- The information in area 1 indicates that aboutToAppear() and onDidBuild() are first performed on the seven list items on the screen during page loading.
- The information in area 2 indicates that onVisibleAreaChange() is registered for the seven list items after they are built. The returned result is that the component is visible on the screen.
- The information in area 3 indicates that aboutToAppear() and onDidBuild() are performed for the ten offline list items in CacheCount. However, the nodes are not mounted to the ArkUI tree, thus no visibility callback is generated.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/3S-Cr3M7SCiTYDGn0KhoIQ/en-us_image_0000002823965095.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=491B47C81DC963348C60F0EECB3ACB6921DC5C8451846FE36364EB05A17432A6)

This result indicates that **onVisibleAreaChange()** does not return any result when the offline component is built because there is no related parent-child relationship for reference. You need to use other methods to start or stop the animation of the offline component. You are advised to set the initial state of animations in the lazy loading component to not playing. When the component is mounted to a tree and enters the visible state, the animations can be played using visibility callbacks.

#### Preloading

[Loading resources in advance](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-preloading-resources) significantly improves performance. However, you need to ensure that preloading does not cause power consumption issues. In most cases, you can also add visibility callbacks to components to control animations and rendering services. For scenarios that have high requirements on the first-frame rendering latency, such as web and map, you can listen to the time when the component completes the first-frame rendering and then stop the rendering immediately to ensure that no power consumption issue occurs. If the self-rendering service still runs in idle mode, you can locate and optimize the service by referring to [Buffer Low-Power Optimization](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-buffer-power-optimization).

#### Summary

For all types of rendering and drawing components, you can follow the principle of **initially static, animating on visibility**. That is, you can set the initial status to not playing based on the visibility of the component. When a component is mounted to a tree and a visible event is detected, the playback is started, which can prevent most idle running issues. In addition, you are advised to add logs in the lifecycle events of some components that generate continuous loads during early development to fully verify that the components respond properly and no redundant services that cannot be stopped are generated.

From the perspective of optimization methods, you need to pay attention to the following two points when developing animations:

1. Preferentially consider accessing the visibility callback API. This method can cover the animation control issues of most components. Additionally, the system has already implemented native visibility callback APIs for components such as Image, Text, Swiper, LoadingProgress, SymbolGlyph, Marquee, Progress, and Web. Therefore, you do not need to set up these callbacks.
  You can also use [monitorInvisibleArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imageanimator#monitorinvisiblearea17) to quickly enable the invisible callback API for the commonly-used component **ImageAnimator**. Third-party animation libraries such as [lottie](https://gitcode.com/CPF-ApplicationTPC/lottieArkTS/blob/master/README.md), [lottie-turbo](https://gitcode.com/CPF-ApplicationTPC/lottie_turbo/blob/master/README.md), and [APNG](https://gitcode.com/CPF-ApplicationTPC/ohos_apng/blob/master/README.md) have also integrated invisible callbacks in their latest versions. You need to ensure that the Lottie library version is 2.0.14 or later and the apng library version is 1.1.2 or later, and use the latest versions. Additionally, lottie-turbo uses declarative callbacks that are more concise, supporting features such as parallel loading, memory caching, and sub-thread rendering. These optimizations result in a performance improvement of over 30%, making the UI more fluent in scenarios with multiple or complex animations. You are advised to use lottie-turbo.
2. For cases where visibility callbacks cannot be relied upon, as mentioned earlier, you can listen to specific events of container components with distinct characteristics to trigger callbacks and modify state variables or animation controllers. For example, onHidden() of Navigation, onChange() of Tab, and onStateChange() of Refresh. When these callbacks are triggered, you can change state variables to play or stop the animated image or animation components.

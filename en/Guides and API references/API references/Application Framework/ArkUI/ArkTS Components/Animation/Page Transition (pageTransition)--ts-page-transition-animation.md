---
title: "Page Transition (pageTransition)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation
fileName: ts-page-transition-animation
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Animation"
updated: "2026-12-02 11:57:07"
---
# Page Transition (pageTransition)

When performing route switching using the [router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-router), you can customize entrance and exit transition animations between pages by implementing the [pageTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#pagetransition9) API. For details, see [Page Transition Animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation).

This feature is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

To achieve a better transition effect, you are advised to use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture) component and [modal transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-modal-transition).

#### PageTransitionEnter

PageTransitionEnter(value: PageTransitionOptions)

Sets the page entrance animation. Inherits from [CommonTransition](#commontransition).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [PageTransitionOptions](#pagetransitionoptions) | Yes | Page entrance animation. |

#### onEnter

onEnter(event: PageTransitionCallback): PageTransitionEnterInterface

Invoked on a per-frame basis until the entrance animation is complete, with the **progress** parameter changing from 0 to 1.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [PageTransitionCallback](#pagetransitioncallback18) | Yes | Callback invoked on a per-frame basis until the entrance animation is complete, with the **progress** parameter changing from 0 to 1. |

**Example**

```
  pageTransition() {
    PageTransitionEnter({ duration: 1200, curve: Curve.Linear })
      // During the transition animation, the entrance animation has a type that represents the route type, and a progress that increases from 0 to 1.
      .onEnter((type: RouteType, progress: number) => {
        // Service logic
      })
  }
```

#### PageTransitionExit

PageTransitionExit(value: PageTransitionOptions)

Sets the page exit animation. Inherits from [CommonTransition](#commontransition).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [PageTransitionOptions](#pagetransitionoptions) | Yes | Page exit animation. |

#### onExit

onExit(event: PageTransitionCallback): PageTransitionExitInterface

Invoked on a per-frame basis until the exit animation is complete, with the **progress** parameter changing from 0 to 1.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Atomic service API**: This API can be used in atomic services since API version 11.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [PageTransitionCallback](#pagetransitioncallback18) | Yes | Callback invoked on a per-frame basis until the exit animation is complete, with the **progress** parameter changing from 0 to 1. |

**Example**

```
  pageTransition() {
    PageTransitionExit({ duration: 1200, curve: Curve.Linear })
      // During the transition animation, the exit animation has a type that represents the route type, and a progress that increases from 0 to 1.
      .onExit((type: RouteType, progress: number) => {
        // Service logic
      })
  }
```

#### PageTransitionOptions

Parameters of the exit or entrance animation.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [RouteType](#routetype) | No | Yes | Route type for the page transition effect to take effect. Default value: **RouteType.None** |
| duration | number | No | Yes | Animation duration. Unit: ms Default value: **1000** Value range: [0, +∞) |
| curve | [Curve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#curve) \| string \| [ICurve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-curve#icurve9)10+ | No | Yes | Animation curve. You are advised to specify the curve using the **Curve** or **ICurve** type. For the string type, this parameter indicates an animation interpolation curve. For available values, see the **curve** parameter in [AnimateParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation#animateparam). Default value: **Curve.Linear** |
| delay | number | No | Yes | Animation delay. Unit: ms Default value: **0** **NOTE** If no match is found, the default page transition effect is used (which may vary according to the device). To disable the default page transition effect, set **duration** to **0**. |

#### CommonTransition

Defines a common transition animation for page transitions.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### constructor

constructor()

A constructor used to create a common transition animation.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### slide

slide(value: SlideEffect): T

Sets the slide-in and slide-out effects for page transitions.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [SlideEffect](#slideeffect) | Yes | Slide-in and slide-out effects for page transitions. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### translate

translate(value: TranslateOptions): T

Sets the translation effect for page transitions.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [TranslateOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#translateoptions) | Yes | Translation effect for page transitions, specifying the start value for entrance and the end value for exit. When this parameter is set together with **slide**, the latter takes effect by default. - **x**: translation distance along the x-axis. - **y**: translation distance along the y-axis. - **z**: translation distance along the y-axis. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### scale

scale(value: ScaleOptions): T

Sets the scaling effect for page transitions.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ScaleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#scaleoptions) | Yes | Scaling effect for page transitions, specifying the start value for entrance and the end value for exit. - **x**: scale factor along the x-axis. - **y**: scale factor along the y-axis. - **z**: scale factor along the z-axis. - **centerX** and **centerY**: scaling center. The default values are both **"50%"**, meaning the center of the page is used as the scaling center by default. - If the center point is (0, 0), it refers to the upper left corner of the component. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### opacity

opacity(value: number): T

Sets the starting opacity value for entrance or the ending opacity value for exit.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Starting opacity value for entrance or the ending opacity value for exit. Value range: [0, 1] |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### PageTransitionCallback18+

type PageTransitionCallback = (type: RouteType, progress: number) => void

Represents the callback for page transition events.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [RouteType](#routetype) | Yes | Type of page transition. |
| progress | number | Yes | Transition progress, ranging from 0 to 1. |

#### RouteType

Sets the type of page transition.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Atomic service API**: This API can be used in atomic services since API version 11.

| Name | Value | Description |
| --- | --- | --- |
| None | 0 | The page is not redirected. The animation specified by **PageTransitionEnter** takes effect for page entrance, and the animation specified by **PageTransitionExit** takes effect for page exit. |
| Push | 1 | Redirects to the next page. To redirect the user from page A to page B, set **RouteType** of **PageTransitionExit** to **None** or **Push** for page A and set **RouteType** of **PageTransitionEnter** to **None** or **Push** for page B. |
| Pop | 2 | Redirects to a specified page. To redirect the user from page B back to page A, set **RouteType** of **PageTransitionExit** to **None** or **Pop** for page B and set **RouteType** of **PageTransitionEnter** to **None** or **Pop** for page A. |

#### SlideEffect

Slide-in and slide-out effects for page transitions.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Left | 1 | When set to Enter, slides in from the left. When set to Exit, slides out to the left. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Right | 2 | When set to Enter, slides in from the right. When set to Exit, slides out to the right. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Top | 3 | When set to Enter, slides in from the top. When set to Exit, slides out to the top. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Bottom | 4 | When set to Enter, slides in from the bottom. When set to Exit, slides out to the bottom. **Atomic service API**: This API can be used in atomic services since API version 11. |
| START12+ | 5 | Left-to-right scripts: When set to Enter, slides in from the left; when set to Exit, slides out to the left. Right-to-left scripts: When set to Enter, slides in from the right; when set to Exit, slides out to the right. **Atomic service API**: This API can be used in atomic services since API version 12. |
| END12+ | 6 | Left-to-right scripts: When set to Enter, slides in from the right; when set to Exit, slides out to the right. Right-to-left scripts: When set to Enter, slides in from the left; when set to Exit, slides out to the left. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### Example

#### Example 1: Configuring Entrance and Exit Animations

Method 1: Configure different entrance and exit animations based on different transition types.

```
// Index.ets
@Entry
@Component
struct Index {
  @State scale1: number = 1;
  @State opacity1: number = 1;

  build() {
    Column() {
      // Replace $r("app.media.transition_image1") with the image resource file you use.
      Image($r("app.media.transition_image1")).width('100%').height('100%')
    }
    .width('100%')
    .height('100%')
    .scale({ x: this.scale1 })
    .opacity(this.opacity1)
    .onClick(() => {
      this.getUIContext().getRouter().pushUrl({ url: 'pages/Page1' });
    })
  }

  pageTransition() {
    PageTransitionEnter({ duration: 1200, curve: Curve.Linear })
      .onEnter((type: RouteType, progress: number) => {
        if (type == RouteType.Push || type == RouteType.Pop) {
          this.scale1 = progress;
          this.opacity1 = progress;
        }
      })
    PageTransitionExit({ duration: 1200, curve: Curve.Ease })
      .onExit((type: RouteType, progress: number) => {
        if (type == RouteType.Push) {
          this.scale1 = 1 - progress;
          this.opacity1 = 1 - progress;
        }
      })
  }
}
```

```
// Page1.ets
@Entry
@Component
struct Page1 {
  @State scale2: number = 1;
  @State opacity2: number = 1;

  build() {
    Column() {
      // Replace $r("app.media.transition_image2") with the image resource file you use.
      Image($r("app.media.transition_image2")).width('100%').height('100%') // Store the image in the media folder.
    }
    .width('100%')
    .height('100%')
    .scale({ x: this.scale2 })
    .opacity(this.opacity2)
    .onClick(() => {
      this.getUIContext().getRouter().pushUrl({ url: 'pages/Index' });
    })
  }

  pageTransition() {
    PageTransitionEnter({ duration: 1200, curve: Curve.Linear })
      .onEnter((type: RouteType, progress: number) => {
        if (type == RouteType.Push || type == RouteType.Pop) {
          this.scale2 = progress;
        }
        this.opacity2 = progress;
      })
    PageTransitionExit({ duration: 1200, curve: Curve.Ease })
      .onExit((type: RouteType, progress: number) => {
        if (type == RouteType.Pop) {
          this.scale2 = 1 - progress;
          this.opacity2 = 1 - progress;
        }
      })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/kmHExc_RQQGVNIJXH5BlGQ/en-us_image_0000002800111490.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA94A24C769D3A2CCBD6ACC618EC53BA7C7B70E3AFAD3B7E27BFB2CB11D76A62)

Method 2: The entrance animation of the current page is configured to slide in from the left, and the exit animation is configured to translate with opacity change.

```
// Index.ets
@Entry
@Component
struct Index {
  build() {
    Column() {
      // Replace $r('app.media.bg1') with the image resource file you use.
      Image($r('app.media.bg1')).width('100%').height('100%') // The image is stored in the media folder.
    }
    .onClick(() => {
      this.getUIContext().getRouter().pushUrl({ url: 'pages/Page1' });
    })
  }

  // Use the default effects provided by the system, such as translation, scaling, and opacity.
  pageTransition() {
    // Set the duration of the entrance animation to 1200 ms, in the purpose of matching the duration of the exit animation of the other page.
    PageTransitionEnter({ duration: 1200 })
      .slide(SlideEffect.Left)
    // Set the duration of the exit animation to 1000 ms, in the purpose of matching the duration of the entrance animation of the other page.
    PageTransitionExit({ duration: 1000 })
      .translate({ x: 100.0, y: 100.0 })
      .opacity(0)
  }
}
```

```
// Page1.ets
@Entry
@Component
struct Page1 {
  build() {
    Column() {
      // Replace $r('app.media.bg2') with the image resource file you use.
      Image($r('app.media.bg2')).width('100%').height('100%') // The image is stored in the media folder.
    }
    .onClick(() => {
      this.getUIContext().getRouter().pushUrl({ url: 'pages/Index' });
    })
  }

  // Use the default effects provided by the system, such as translation, scaling, and opacity.
  pageTransition() {
    // Set the duration of the entrance animation to 1000 ms, in the purpose of matching the duration of the exit animation of the other page.
    PageTransitionEnter({ duration: 1000 })
      .slide(SlideEffect.Left)
    // Set the duration of the exit animation to 1200 ms, in the purpose of matching the duration of the entrance animation of the other page.
    PageTransitionExit({ duration: 1200 })
      .translate({ x: 100.0, y: 100.0 })
      .opacity(0)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/XWWUstWSSsCyyo-PzXJ7Gg/en-us_image_0000002828551379.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=D72E930713046B746A28CDA89D7D55E41D31C2AEAC1B83A9A2EA646910543F85)

#### Example 2: Setting Translation Effects for Entrance and Exit

Method 1: Configure the various entrance and exit translation effects provided, with the system language layout mode set to right-to-left (RTL).

```
// Index.ets
@Entry
@Component
struct Index {
  @State scale1: number = 1;
  @State opacity1: number = 1;

  build() {
    Column() {
      Button("Page 1").onClick(() => {
        this.getUIContext().getRouter().pushUrl({
          url: "pages/Page1"
        })
      })
        .width(200)
        .height(60)
        .fontSize(36)
      Text("START")
        .fontSize(36)
        .textAlign(TextAlign.Center)
    }
    .scale({ x: this.scale1 })
    .opacity(this.opacity1)
    .height("100%")
    .width("100%")
    .justifyContent(FlexAlign.Center)
  }

  // Method 2: Use the default effects provided by the system, such as translation, scaling, and opacity.
  pageTransition() {
    // Set the entrance animation.
    PageTransitionEnter({ duration: 200 })
      .slide(SlideEffect.START)
    // Set the exit animation.
    PageTransitionExit({ delay: 100 })
      .slide(SlideEffect.START) //Left
  }
}
```

```
// Page1.ets
@Entry
@Component
struct Page1 {
  @State scale1: number = 1;
  @State opacity1: number = 1;

  build() {
    Column() {
      Button("Page 2").onClick(() => {
        this.getUIContext().getRouter().pushUrl({
          url: "pages/Index"
        });
      })
        .width(200)
        .height(60)
        .fontSize(36)
      Text("END")
        .fontSize(36)
        .textAlign(TextAlign.Center)
    }
    .scale({ x: this.scale1 })
    .opacity(this.opacity1)
    .height("100%")
    .width("100%")
    .justifyContent(FlexAlign.Center)
  }

  // Method 2: Use the default effects provided by the system, such as translation, scaling, and opacity.
  pageTransition() {
    PageTransitionEnter({ duration: 200 })
      .slide(SlideEffect.END) //Right
    PageTransitionExit({ delay: 100 })
      .slide(SlideEffect.END) //Right
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/d2P-2wvPRAOhzdYDGl8ZLw/en-us_image_0000002828671315.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=AECABBB826FAE02C9E5B7AD1638A7A2B8AADCBDEA2FCCFB82C3C4BDDB8E47FD2)

Customization method 2: Use the system's default entrance and exit effects, with the system language layout mode set to right-to-left (RTL).

```
// Index.ets
@Entry
@Component
struct Index {
  @State scale1: number = 1;
  @State opacity1: number = 1;

  build() {
    Column() {
      Button("Page 1").onClick(() => {
        this.getUIContext().getRouter().pushUrl({
          url: "pages/Page1"
        });
      })
        .width(200)
        .height(60)
        .fontSize(36)
    }
    .scale({ x: this.scale1 })
    .opacity(this.opacity1)
    .height("100%")
    .width("100%")
    .justifyContent(FlexAlign.Center)
  }
}
```

```
// Page1.ets
@Entry
@Component
struct Page1 {
  @State scale1: number = 1;
  @State opacity1: number = 1;

  build() {
    Column() {
      Button("Page 2").onClick(() => {
        this.getUIContext().getRouter().pushUrl({
          url: "pages/Index"
        });
      })
        .width(200)
        .height(60)
        .fontSize(36)
    }
    .scale({ x: this.scale1 })
    .opacity(this.opacity1)
    .height("100%")
    .width("100%")
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/eiHehT7TRrO1Xg0GMe4bWA/en-us_image_0000002800271426.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=554DA73F4F1077D3889CA5153973452CF284E5FF2615BACFE6DEEF01C02D4093)

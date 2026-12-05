---
title: "Animation Styles"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-components-common-animation
fileName: js-lite-components-common-animation
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Lite) > General Component Information"
updated: "2026-12-02 11:59:53"
---
# Animation Styles

Components support dynamic rotation and translation effects. These effects can be set in the **style** attribute or **.css** files.

| Name | Type | Default Value | Description |
| --- | --- | --- | --- |
| transform | string | - | For details, see Table 1. |
| animation-name | string | - | @keyframes rule. For details, see Table 2. |
| animation-delay | <time> | 0 | Delay for playing the animation, in s or ms (default), for example, **1000 ms** or **1s**. |
| animation-duration | <time> | 0 | Animation duration, in s or ms (default), for example, **1000 ms** or **1s**. **NOTE** **animation-duration** must be specified. Otherwise, the duration is **0**, which means the animation will not be played. |
| animation-iteration-count | number \| infinite | 1 | Number of times that an animation is played. The animation is played once by default. You can set the value to **infinite** to play the animation infinitely. |
| animation-timing-function | string | linear | Speed curve of an animation, which makes the animation more fluent. Available values are as follows: - **linear**: The animation speed is constant from start to finish. - **ease-in**: The animation starts at a low speed. The cubic-bezier curve (0.42, 0.0, 1.0, 1.0) is used. - **ease-out**: The animation ends at a low speed. The cubic-bezier curve (0.0, 0.0, 0.58, 1.0) is used. - **ease-in-out**: The animation starts and ends at a low speed. The cubic-bezier curve (0.42, 0.0, 0.58, 1.0) is used. |
| animation-fill-mode | string | none | Start and end styles of the animation. - **none**: No style is applied to the target before or after the animation is executed. - **forwards**: The target keeps the state at the end of the animation (defined in the last key frame) after the animation is executed. |

**Table 1** transform

| Name | Type | Description |
| --- | --- | --- |
| translateX | <length> | Moves an element along the x-axis. |
| translateY | <length> | Moves an element along the y-axis. |
| rotate | <deg> \| <rad> | Rotates an element. |

Only images of the original size can be rotated on lite wearables.

**rotate** can only be used in @keyframes and cannot be set in regular styles or dynamically bound.

**Table 2** @keyframes

| Name | Type | Default Value | Description |
| --- | --- | --- | --- |
| background-color | <color> | - | Background color applied to the component at the keyframe time of an animation. |
| width | <length> | - | Width value applied to the component at the keyframe time of an animation. |
| height | <length> | - | Height value applied to the component at the keyframe time of an animation. |
| transform | string | - | Transformation type applied to a component. For details, see Table 1. |

If there is no default value for when an animation will start or end, use **from** and **to** to specify the start and end of the display. The following is an example:

```
@keyframes Go
{
   from {
     background-color: #f76160;
   }
   to {
     background-color: #09ba07;
   }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/-ReUooJDQbGht0qR9RMYpw/en-us_image_0000002800271802.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACA30FC2F3A5C01A33E8FDEF1147C11328F0CC1BD27D5F2C58B6B1EB4BC24D15)

The @keyframes rule with **from** and **to** defined cannot be dynamically bound to an element.

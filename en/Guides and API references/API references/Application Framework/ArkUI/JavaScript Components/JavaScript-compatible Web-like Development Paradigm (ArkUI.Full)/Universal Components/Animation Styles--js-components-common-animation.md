---
title: "Animation Styles"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-animation
fileName: js-components-common-animation
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Universal Components"
updated: "2026-12-02 11:59:56"
---
# Animation Styles

Supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

Components support dynamic rotation, translation, and scaling effects. These effects can be set in the **style** attribute or CSS files.

#### Attributes

| Name | Type | Description |
| --- | --- | --- |
| transform-origin | string6+ \| <percentage> \| <length> string6+ \| <percentage> \| <length> | Origin position of the transformed element. The unit can be px or a percentage (relative to the animation target component). If only one value is specified, the other one is **50%**. The available values for the first string are **left**, **center**, and **right**. The available values for the second string are **top**, **center**, and **bottom**. Example: transform-origin: 200px 30% transform-origin: 100px top transform-origin: center center Default value: **center center** |
| transform | string | Translation, rotation, and scaling attributes. For details, see Table 1 transform. |
| animation6+ | string | Animation attributes in the format of **duration \| timing-function \| delay \| iteration-count \| direction \| fill-mode \| play-state \| name**. The order of the parameters is not specified, but the **duration** and **delay** parameters are parsed based on where they are placed. Default value: **0s ease 0s 1 normal none running none** |
| animation-name | string | @keyframes. For details, see Table 2 @keyframes. |
| animation-delay | <time> | Delay for playing the animation, in s or ms (default), for example, **1000 ms** or **1s**. Default value: **0** |
| animation-duration | <time> | Animation duration, in s or ms (default), for example, **1000 ms** or **1s**. **animation-duration** must be specified. Otherwise, the duration is **0**, which means the animation will not be played. Default value: **0** |
| animation-iteration-count | number \| infinite | Number of times that an animation is played. The animation is played once by default. You can set the value to **infinite** to play the animation infinitely. Default value: **1** |
| animation-timing-function | string | Speed curve of animation execution, which is used to make the animation smoother. Available values are as follows: - **linear**: The animation speed is the same from start to finish. - **ease**: The animation starts at a low speed, then speeds up, and slows down before the end. cubic-bezier(0.25, 0.1, 0.25, 1.0). - **ease-in**: The animation starts at a low speed. cubic-bezier(0.42, 0.0, 1.0, 1.0). - **ease-out**: The animation ends at a low speed. cubic-bezier(0.0, 0.0, 0.58, 1.0). - **ease-in-out**: The animation starts and ends at a low speed. cubic-bezier(0.42, 0.0, 0.58, 1.0). - **friction**: damping curve. cubic-bezier(0.2, 0.0, 0.2, 1.0). - **extreme-deceleration**: extremely slow curve. cubic-bezier(0.0, 0.0, 0.0, 1.0). - **sharp**: sharp curve. cubic-bezier(0.33, 0.0, 0.67, 1.0). - **rhythm**: rhythm curve. cubic-bezier(0.7, 0.0, 0.2, 1.0). - **smooth**: smooth curve. cubic-bezier(0.4, 0.0, 0.4, 1.0). - **cubic-bezier**: animation change process in a cubic Bezier function. The x and y values of the input parameters must be from 0 to 1. - **steps**: step curve6+. **Syntax**: steps(number[, end\|start]); **number** must be set, and the supported type is a positive integer. The second parameter is optional and indicates whether the step change occurs at the start or end of each interval. It supports **end** or **start**, and the default value is **end**. Default value: **ease** |
| animation-direction6+ | string | Mode of playing the animation. - **normal**: Plays the animation in forward loop mode. - **reverse**: Plays the animation in reverse loop mode. - **alternate**: Plays the animation in alternating loop mode. When the animation is played for an odd number of times, the playback is in forward direction. When the animation is played for an even number of times, the playback is in reverse direction. - **alternate-reverse**: Plays the animation in reverse alternating loop mode. When the animation is played for an odd number of times, the playback is in reverse direction. When the animation is played for an even number of times, the playback is in forward direction. Default value: **normal** |
| animation-fill-mode | string | Start and end styles of the animation. - **none**: No style is applied to the target before or after the animation is executed. - **forwards**: The target keeps the state at the end of the animation (defined in the last key frame) after the animation is executed. - **backwards**6+: The animation uses the value defined in the first key frame during the **animation-delay**. When **animation-direction** is set to **normal** or **alternate**, the value in the **from** key frame is used. When **animation-direction** is set to **reverse** or **alternate-reverse**, the value in the **to** key frame is used. - **both**6+: The animation follows the **forwards** and **backwards** rules. Default value: **none** |
| animation-play-state6+ | string | Current state of the animation. - **paused**: The animation is paused. - **running**: The animation is playing. Default value: **running** |
| transition6+ | string | Transition effect when the component status is switched. The following four attributes can be set through the **transition** attribute: - **transition-property**: name of the CSS property for setting the transition effect. Currently, the width, height, and background color are supported. - **transition-duration**: duration required for completing the transition effect, in seconds. - **transition-timing-function**: time curve of the transition effect. The curve provided by the style animation is supported. - **transition-delay**: delay for starting the transition effect, in seconds. Default value: **all 0 ease 0** |

**Table 1** transform

| Name | Type | Description |
| --- | --- | --- |
| none6+ | - | Does not perform any transformation. |
| matrix6+ | <number> | Defines a matrix of six values, which represent scaleX, skewY, skewX, scaleY, translateX, translateY. |
| matrix3d6+ | <number> | Defines a 4 x 4 matrix of 16 values. |
| translate | <length> \| <percent> | Moves an element in 2D space. You can set the element to move along its x-axis or y-axis. |
| translate3d6+ | <length> \| <percent> | Moves an element in 3D space. There are three input parameters, indicating the translation distance of the x-axis, y-axis, and z-axis, respectively. |
| translateX | <length> \| <percent> | Moves an element along the x-axis. |
| translateY | <length> \| <percent> | Moves an element along the y-axis. |
| translateZ6+ | <length> \| <percent> | Moves an element along the z-axis. |
| scale | <number> | Resizes an element in 2D space. You can set the element to resize along its x-axis or y-axis. |
| scale3d6+ | <number> | Resizes an element in 3D space. There are three input parameters, indicating the scale ratio of the x-axis, y-axis, and z-axis, respectively. |
| scaleX | <number> | Resizes an element along the x-axis. |
| scaleY | <number> | Resizes an element along the y-axis. |
| scaleZ6+ | <number> | Resizes an element along the z-axis. |
| rotate | <deg> \| <rad> \| <grad>6+ \| <turn>6+ | Rotates an animation. It supports setting rotation parameters in two dimensions: the x-axis and the y-axis. |
| rotate3d6+ | <deg> \| <rad> \| <grad> \| <turn> | Rotates an element in 3D space. There are four input parameters: The first three parameters are the rotation vectors of the x-axis, y-axis, and z-axis, and the fourth parameter is the rotation angle. |
| rotateX | <deg> \| <rad> \| <grad>6+ \| <turn>6+ | Rotates an element around the x-axis. |
| rotateY | <deg> \| <rad> \| <grad>6+ \| <turn>6+ | Rotates an element around the y-axis. |
| rotateZ6+ | <deg> \| <rad> \| <grad> \| <turn> | Rotates an element around the z-axis. |
| skew6+ | <deg> \| <rad> \| <grad> \| <turn> | Skews an element in 2D space. There are two input parameters, indicating the 2D skew angle of the x-axis and y-axis, respectively. |
| skewX6+ | <deg> \| <rad> \| <grad> \| <turn> | Skews an element along the x-axis in 2D space. |
| skewY6+ | <deg> \| <rad> \| <grad> \| <turn> | Skews an element along the y-axis in 2D space. |
| perspective6+ | <number> | Sets the distance from the lens to the element's surface in the 3D perspective scenario. |

**Table 2** @keyframes

| Name | Type | Default Value | Description |
| --- | --- | --- | --- |
| background-color | <color> | - | Background color applied to the component after the animation is played. |
| opacity | number | 1 | Opacity value applied to the component after the animation is played. The value ranges from **0** to **1**. The default value is **1**. |
| width | <length> | - | Width value applied to the component after the animation is played. |
| height | <length> | - | Height value applied to the component after the animation is played. |
| transform | string | - | Transform type applied to the component. For details, see Table 1 transform. |
| background-position6+ | string \| <percentage> \| <length> string \| <percentage> \| <length> | 50% 50% | Position of the background image. The unit can be a percentage or px. The first value indicates the horizontal position, and the second value indicates the vertical position. If only one value is specified, the other one is **50%**. The available values for the first string are **left**, **center**, and **right**. The available values for the second string are **top**, **center**, and **bottom**. Example: - background-position: 200px 30% - background-position: 100px top - background-position: center center |

If there is no default value for when an animation will start or end, you can explicitly specify the start and end using **from** and **to**. You can use a percentage value to specify an intermediate state of the animation6+. The following is an example:

```
<!-- xxx.hml -->
<div class="container">
  <div class="rect">
  </div>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: center;
  align-items: center;
  margin: 150px;
}
.rect{
  width: 200px;
  height: 200px;
  background-color: #f76160;
  animation: Go 3s infinite;
}
@keyframes Go
{
  from {
    background-color: #f76160;
    transform:translate(100px) rotate(0deg) scale(1.0);
  }
  /* Specify the intermediate state of the animation by a percentage value. */
  50% {
  background-color: #f76160;
  transform:translate(100px) rotate(60deg) scale(1.3);
  }
  to {
    background-color: #09ba07;
    transform:translate(100px) rotate(180deg) scale(2.0);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/RqoGvS8yTwWytUSskolSbA/en-us_image_0000002828671459.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=F663DEBA7832F44F307EE5D90B2AA1228898DEFA42D5ADD002F851F10A09AD19)

```
<!-- xxx.hml -->
<div class="container">
  <div class="simpleAnimation simpleSize" style="animation-play-state: {{playState}}"></div>
  <text onclick="toggleState">animation-play-state: {{playState}}</text>
</div>
```

```
/* xxx.css */
.container {
  flex-direction: column;
  justify-content: center;
  align-items: center;
}
.simpleSize {
  background-color: blue;
  width: 100px;
  height: 100px;
}
.simpleAnimation {
  animation: simpleFrames 9s;
}
@keyframes simpleFrames {
  from { transform: translateX(0px); }
  to { transform: translateX(100px); }
}
```

```
// xxx.js
export default {
  data: {
    title: "",
    playState: "running"
  },
  toggleState() {
    if (this.playState === "running") {
      this.playState = "paused";
    } else {
      this.playState = "running";
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/KU2R9wY-QIW494zG5C8mzw/en-us_image_0000002800271568.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=5861463690585CE36632B606807E330024CA100BA079B2B9FDEAAF839BA59239)

```
<!-- xxx.hml -->
<div id='img' class="img"></div>
```

```
/* xxx.css */
.img {
  width: 294px;
  height: 233px;
  background-image: url('common/heartBeat.jpg');
  background-repeat: no-repeat;
  background-position: 0% 0%;
  background-size: 900%;
  animation-name: heartBeating;
  animation-duration: 1s;
  animation-delay: 0s;
  animation-fill-mode: forwards;
  animation-iteration-count: -1;
  animation-timing-function: steps(8, end);
}

@keyframes heartBeating {
  from { background-position: 0% 0%;}
  to { background-position: 100% 0%;}
}
```

```
<!-- xxx.hml -->
<div class="container">
  <div class="content"></div>
</div>
```

```
/* xxx.css */
.container {
    flex-direction: column;
    justify-content: center;
    align-items: center;
}
.content { /* Component state 1 */
    height: 200px;
    width: 200px;
    background-color: red;
    transition: all 5s ease 0s;
}
.content:active { /* Component state 2 */
    height: 400px;
    width: 400px;
    background-color: blue;
    transition: all 5s linear 0s;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/dLU_fe8zSiO6GURYLwK4oQ/en-us_image_0000002800111634.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DB45AFEB3AA1473E6128813AAC21D1E92E811EDBD09CA7330D2E5FAFEFE2D98)

The @keyframes rule with **from** and **to** defined cannot be dynamically bound to an element.

The following figure shows the meanings of **end** and **start** in the **steps** function.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/xJXY88-bQJSW36zHXBHJZw/en-us_image_0000002828551527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=F52670EF38B197FA566F15EB599F4FDB0804ACB637BF9BD47FC4A08FF326CB61)

---
title: "Universal Methods"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-methods
fileName: js-components-common-methods
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Universal Components"
updated: "2026-12-02 11:59:52"
---
# Universal Methods

Supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

After a component is assigned the **id** attribute, you can use the ID to obtain the component objects and call methods on them.

#### animate

animate( keyframes: Keyframes, options: Options): void

Creates an animation effect on the component by passing in keyframe styles and animation parameters, and returns an animation object for controlling operations such as animation playback and pausing.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| keyframes | Keyframes | Yes | Keyframe style. |
| options | Options | Yes | Array of objects used to set animation attributes. For details, see **Table 3** Options. |

**Table 1** Keyframes

| Attribute | Type | Description |
| --- | --- | --- |
| frames | Array<Style> | Array of objects used to set animation styles. For details, see **Table 2** Style. |

**Table 2** Style

| Name | Type | Default Value | Description |
| --- | --- | --- | --- |
| width | number | - | Width set for the component during playback of the animation. |
| height | number | - | Height set for the component during playback of the animation. |
| backgroundColor | <color> | none | Background color set for the component during playback of the animation. |
| opacity | number | 1 | Opacity set for the component. The value ranges from 0 to 1. |
| backgroundPosition | string | - | Format: "x y", in percentage or px. The first value is the horizontal position, and the second value is the vertical position. If only one value is specified, the other value is 50%. |
| transformOrigin | string | 'center center' | Center point of the transformation object. The first parameter indicates the value of the x-axis, which can be set to left, center, right, a length value, or a percentage value. The second parameter indicates the value of the y-axis, which can be set to top, center, bottom, a length value, or a percentage value. |
| transform | [Transform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-animation#attributes) | - | Transformation type set for a transformed element. |
| offset | number | - | - The offset value (if provided) must be between 0.0 and 1.0 (inclusive) and arranged in ascending order. - If there are only two frames, the **offset** parameter can be omitted. - If there are more than two frames, **offset** is required. |

**Table 3** Options

| Name | Type | Default Value | Description |
| --- | --- | --- | --- |
| duration | number | 0 | Duration for playing the animation, in milliseconds. The valid value range is [0, +∞). If the value is less than 0, the default value is used. |
| easing | string | linear | Time curve of the animation. For details about the supported types, see **Table 4** Available values of the easing attribute. |
| delay | number | 0 | Delay for the animation start. The default value indicates no delay. |
| iterations | number \| string | 1 | Number of times the animation will be played. **number** indicates a fixed number of playback operations, and **Infinity** indicates an unlimited number of playback operations. |
| direction6+ | string | normal | Playback mode of the animation. **normal**: The animation is played forward in a loop. **reverse**: The animation is played backward in a loop. **alternate**: The animation is played in alternating directions in a loop, forward on odd iterations and backward on even iterations. **alternate-reverse**: The animation is played in alternating directions in a loop, backward on odd iterations and forward on even iterations. |
| fill | string | none | State of the animation at the start and end. **none**: No style is applied to the target before or after the animation execution. **forwards**: After the animation ends, the target retains the state at the end of the animation (defined in the last keyframe). **backwards**6+: The animation applies the value defined in the first keyframe during **animation-delay**. When **animation-direction** is set to **"normal"** or **"alternate"**, the value in the **from** keyframe is applied; when **animation-direction** is set to **"reverse"** or **"alternate-reverse"**, the value in the **to** keyframe is applied. **both**: The animation follows the rules of both **forwards** and **backwards**, thereby extending the animation properties in both directions. |

**Table 4** Available values of the easing attribute

| Value | Description |
| --- | --- |
| linear | The animation changes linearly. |
| ease-in | The animation starts at a low speed and then picks up speed until the end. The cubic-bezier curve (0.42, 0.0, 1.0, 1.0) is used. |
| ease-out | The animation ends at a low speed. The cubic-bezier curve (0.0, 0.0, 0.58, 1.0) is used. |
| ease-in-out | The animation starts and ends at a low speed. The cubic-bezier curve (0.42, 0.0, 0.58, 1.0) is used. |
| friction | The animation uses the friction cubic-bezier curve (0.2, 0.0, 0.2, 1.0). |
| extreme-deceleration | The animation uses the extreme deceleration curve cubic-bezier(0.0, 0.0, 0.0, 1.0). |
| sharp | The animation uses the sharp cubic-bezier curve (0.33, 0.0, 0.67, 1.0). |
| rhythm | The animation uses the rhythm cubic-bezier curve (0.7, 0.0, 0.2, 1.0). |
| smooth | The animation uses the smooth cubic-bezier curve (0.4, 0.0, 0.4, 1.0). |
| cubic-bezier(x1, y1, x2, y2) | You can customize an animation speed curve in the **cubic-bezier()** function. The x and y values of each input parameter must be between 0 and 1. |
| steps(number, step-position)6+ | The animation uses the step curve. **number** is mandatory and supports the int type. **step-position** is optional and supports **start** or **end**, with the default value **end**. |

**Return value**

The **animation** attributes are as follows.

| Attribute | Type | Description |
| --- | --- | --- |
| finished | boolean | Read-only attribute, which indicates whether the animation playback is complete. The value **true** indicates the animation playback is complete, and **false** indicates the opposite. |
| pending | boolean | Read-only attribute, which indicates whether the animation is waiting for the completion of other asynchronous operations (for example, start an animation with a delay). The value **true** indicates the animation is waiting, and **false** indicates the opposite. |
| playState | string | Read-write attribute. The animation execution states are as follows: - **idle**: not executed, including finished or not started. - **running**: the animation is running. - **paused**: the animation playback is paused. - **finished**: the animation playback is complete. |
| startTime | number | Read-write attribute, which indicates the animation start time. This attribute is similar to **delay** in the **Options** attribute. |

The **animation** methods are as follows.

| Method | Parameter | Description |
| --- | --- | --- |
| play | - | Plays the animation. |
| finish | - | Finishes the animation. |
| pause | - | Pauses the animation. |
| cancel | - | Cancels the animation. |
| reverse | - | Plays the animation in reverse. |

The **animation** events are as follows.

| Event | Description |
| --- | --- |
| start6+ | The animation starts. |
| cancel | The animation is forcibly canceled. |
| finish | The animation playback is complete. |
| repeat | The animation repeats. |

**Example**

```
<!-- xxx.hml -->
<div class="container">
  <div id="animBox" class="box"></div>
  <div class="buttonBox">
    <button @click="start">
      start
    </button>
    <button @click="cancel">
      cancel
    </button>
  </div>
</div>
```

```
/* xxx.css */
.container {
  flex-direction: column;
  justify-content: center;
  align-items: center;
  width: 100%;
}
.box{
  width: 200px;
  height: 200px;
  background-color: #ff0000;
  margin-top: 30px;
}
.buttonBox{
  margin-top: 30px;
  width: 250px;
  justify-content: space-between;
}
button{
  background-color: #8e8b89;
  color: white;
  width: 100px;
  height: 40px;
  font-size: 24px;
}
```

```
// xxx.js
export default {
    data: {
        animation: '',
        options: {},
        frames: {}
    },
    onInit() {
        this.options = {
            duration: 1500,
            easing: 'friction',
            delay: 500,
            fill: 'forwards',
            iterations: 2,
            direction: 'normal',
        };
        this.frames = [
            {
                transform: {
                    translate: '-120px -0px'
                }, opacity: 0.1, offset: 0.0
            },
            {
                transform: {
                    translate: '120px 0px'
                }, opacity: 1.0, offset: 1.0
            }
        ];
    },

    start() {
        this.animation = this.$element('animBox').animate(this.frames, this.options);
        this.animation.play();
    },
    cancel() {
        this.animation.cancel();
    }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/eSWo4URMTlOO4HJ4m8aohA/en-us_image_0000002828551525.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1A38E154285A715E546B4F56423ADB2FDA55D6A4400990DEA5D370B175C71EE)

#### getBoundingClientRect

getBoundingClientRect(): <Rect>

Obtains the size of the element and its position relative to the window.

**Return value**

**Table 5** Rect6+

| Attribute | Type | Description |
| --- | --- | --- |
| width | number | Width of the element. |
| height | number | Height of the element. |
| left | number | Offset between the left boundary of the element and the window. |
| top | number | Offset between the upper boundary of the element and the window. |

**Example**

```
// xxx.js
var rect = this.$element('id').getBoundingClientRect();
console.info(`current element position is ${rect.left}, ${rect.top}`);
```

#### createIntersectionObserver

createIntersectionObserver(param?: ObserverParam): Observer

Creates an intersection observer that, by setting a threshold, monitors the ratio change between the visible area and the intersection area of an element on the current page.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| param | ObserverParam | - | Observer callback. |

**Table 6** ObserverParam6+

| Attribute | Type | Description |
| --- | --- | --- |
| ratios | Array<number> | Range for triggering the observer callback. If the component is not within the range, the observer callback is triggered. |

**Return value**

**Table 7** Methods supported by Observer6+

| Method | Parameter | Description |
| --- | --- | --- |
| observe | callback: function | Subscribes to events of the observed object. The callback method is called when the value is greater than or less than the threshold. |
| unobserve | - | Unsubscribes from events of the observed object. |

**Example**

```
// xxx.js
let observer = this.$element('broad').createIntersectionObserver({
  ratios: [0.2, 0.5], // number
});

observer.observe((isVisible, ratio)=> {
    console.info('this element is ' + isVisible + 'ratio is ' + ratio)
})

observer.unobserve()
```

---
title: "Unified Interaction Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-interaction-events-0000001795531217
fileName: hmi-interaction-events-0000001795531217
lang: en
section: "Design > App design > Human-Machine Interaction"
updated: "2026-01-27 09:42:54"
---
# Unified Interaction Events

To ensure consistent and natural interaction experience of applications on multiple devices in all scenarios, appropriate interaction modes need to be designed for various input devices in different interaction states. In a conventional development mode, adaptation development needs to be performed for different input devices, and the workload is huge.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.78475346644242803950181941817662:50001231000000:2800:47E686D00D143178191197784B67189C2A8CCF693E90E9816A120D17F215B6DB.png)

To address this issue, HarmonyOS proposes interaction event unification, which aims to ensure consistent application interaction experience in all scenarios and greatly reduce the design and development workload. Interaction event normalization is an interaction response framework that adapts to multi-device input. It converts interaction behaviors of different devices into the same interaction event to ensure consistent experience of components in different interaction scenarios. Developers only need to call the required interaction event APIs, and do not need to perform adaptation to each input device, greatly simplifying the development process.

A scaling operation is used as an example. When an application is used only on devices with a touchscreen, the displayed content can be zoomed in or out by using a two-finger pinch gesture. When the device is connected to a peripheral such as a mouse or a keyboard, a corresponding zoom operation method needs to be designed for the keyboard or the mouse. In a conventional development mode, adaptation development needs to be performed for different input devices, and the workload is huge. The interaction event normalization framework can be used to map interaction operations of different devices to a unified scaling event and respond to the scaling-related interaction events in a unified manner. You only need to call the scaling event API of the component to implement the interaction behavior defined in the interaction event normalization.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.35559178883001724990620613045467:50001231000000:2800:D02241BB0AD08324B8833C6891600B20167654FD2E70F2F86B82D7391515C130.png)

#### Interaction Specifications

This chapter describes the interaction behaviors of various input devices corresponding to different interaction events in the interaction normalization framework.

#### Hover

Preview more information or functions by hovering over an element.

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | N/A |
| Stylus | Bring the stylus tip close to the screen to trigger the hover interaction. |
| Mouse | Hover over an object. |
| Keyboard | N/A |

To support hover interaction, the stylus hardware must support the hover capability.

#### Single-Tap

Activate an element, access a new page, or change the element status by touch.

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | Touch with one finger. |
| Stylus | Tap the screen with the stylus tip. |
| Mouse | Press the left mouse button. |
| Keyboard | During focus movement, move the focus to an object and press the space bar. |

Generally, a press/release operation using a finger on a touchscreen corresponds to that using a mouse.

In some special scenarios, there may be an interaction solution in which a user double-clicks an object by using a mouse/touchpad, for example, open a desktop app or a file in a computer mode. In this case, the app needs to perform special processing. In addition, the same function cannot support both the click and double-click interaction modes.

#### Double-Tap

Trigger a shortcut operation, for example, to zoom in on an image or give a like, by double-touch.

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | Touch twice with one finger. |
| Stylus | Double-tap the screen with the stylus tip. |
| Mouse | Click the left mouse button twice. |
| Keyboard | During focus movement, move the focus to an object and press the space bar twice. |

#### Press and Hold

Trigger a shortcut operation, for example, to play a video at a rate that is a multiple of the normal rate, by long press.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.95830440961089297539750197806043:50001231000000:2800:77B14C87D064C720B79BC710811A9918B8320B99648B30CAF15CEA7F74D2776A.png)

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | Long press with one finger. |
| Stylus | The stylus tip touches the screen for a long time. |
| Mouse | Long press the left mouse button. |
| Keyboard | During focus movement, move the focus to an object and long press the space bar. |

#### Context Menu

Perform an operation to display a pop-up menu or shortcut menu.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.31093730016836007059727074059473:50001231000000:2800:7D68E5A87FF41047E35DB9CCD80B028E12BDDE2704B73AD8CAA66D252CF22A41.jpg)

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | Long press with one finger. |
| Stylus | The stylus tip touches the screen for a long time. |
| Mouse | Right-click. |
| Keyboard | During focus movement, move the focus to an object and press Shift and F10. |

The menu herein refers to a temporary pop-up window used to display an operation that can be performed by users.

Any menu displayed by long press on the touchscreen must support right-click using a mouse and touch with two fingers on a touchpad.

#### Drag and Drop

Move an element to another position or move an element for sending.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174254.41468463388581621501774329427207:50001231000000:2800:2C38BEF8649CAA0DD6737B221336CCC17C4E6264DCCD55EC96E04A0A6DAA0C85.jpg)

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | Touch and hold and drag an object. |
| Stylus | The stylus tip touches the screen for a long time and then swipes. |
| Mouse | Press the left mouse button and move the mouse (no need to hold down and wait). |
| Keyboard | N/A |

#### Scrolling/Swiping

Scroll a list or swipe a page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174254.76618213027743109526025777535414:50001231000000:2800:FEAAF1BE0702FE32822059E315DE48BDE5A6887CB1D1BA04136C99E1F1EF3733.jpg)

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | Touch the screen with a finger and swipe. |
| Stylus | Swipe on the screen with the stylus tip. |
| Mouse | Scroll up and down the scroll wheel or press **Shift** while scrolling up and down the scroll wheel. The mouse pointer does not move. If there is an element that can scroll up and down, press **Shift** while scrolling up and down the wheel to implement horizontal scroll. If there is no element that can scroll up and down, scroll up and down the wheel to implement horizontal scroll. In the case of natural scrolling: The scroll wheel scrolls up to display the content on the top of the page. The scroll wheel scrolls down to display the content at the bottom of the page. Each time the scroll wheel scrolls a notch, the page scrolls for a certain distance. The default value is 64 vp. The value can also be set by the application. |
| Keyboard | N/A |

For a scroll using the mouse, the UI elements change, and the mouse pointer does not move.

#### Quick Swipe

Switch to another page or quickly scroll the page by a fling.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174254.93083760883260824403399062014895:50001231000000:2800:48C1B2AF616B7A6B7237B7EB6D74C13E894082EE35FDCD2465F4FA37FAD6279E.jpg)

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | Swipe quickly with one finger. |
| Stylus | Swipe quickly on the screen with the stylus tip. |
| Mouse | Scroll the mouse wheel for a notch or stop the mouse wheel after fast scrolling. |
| Keyboard | N/A |

For a quick scroll using the mouse, the UI elements change, and the mouse pointer does not move.

#### Scaling Objects

Adjust the object size when viewing an image or browsing a page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174254.95220616139576239050079400215267:50001231000000:2800:E391606A30755D4053305FD58227E8B7E0BA9C698A82A08F03C4A0D0E677BAA4.jpg)

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | Pinch open with two fingers to zoom in, and pinch close with two fingers to zoom out. |
| Stylus | N/A |
| Mouse | Press **Ctrl** and scroll the mouse wheel to zoom in or zoom out the content based on the cursor position. - Each time the scroll wheel scrolls up a notch, the objects centered at the cursor position are zoomed in by *N*%. - Each time the scroll wheel scrolls down a notch, the objects centered at the cursor position are zoomed out by *N*%. |
| Keyboard | Press **Ctrl** and the plus sign (+) to zoom in the selected object by *N*% with its center as the pivot point. Press **Ctrl** and the minus sign (-) to zoom out the selected object by *N*% with its center as the pivot point. |

#### Rotating Objects

Rotate an image when editing it.

| Input Device/Mode | Interaction |
| --- | --- |
| Touchscreen | Rotate an element on the screen with two fingers. The element rotates accordingly. |
| Stylus | N/A |
| Mouse | N/A |
| Keyboard | N/A |

In some scenarios, users can simultaneously zoom in/out and rotate (for example, browsing images or maps) with two fingers manipulating the touchscreen. The touchpad must support this scenario.

#### Unified Interaction Event APIs

To ensure consistent user experience on different devices and reduce the adaptation workload for input devices, you are advised to use the unified interaction event APIs. These APIs cover basic interaction tasks and comply with the user habits on devices such as touchscreens and mouse devices.

You can make changes based on the APIs provided in the development document to meet users' requirements for response customization.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174254.97844796620748281178963757758965:50001231000000:2800:F64F2B7B2EB388DB1F4CCC6A945D9E4A992D6A18112033AC39724BC5E169AA64.png)

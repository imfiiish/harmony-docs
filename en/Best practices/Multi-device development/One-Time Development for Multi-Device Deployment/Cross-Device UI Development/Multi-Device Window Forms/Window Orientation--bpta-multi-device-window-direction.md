---
title: "Window Orientation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction
fileName: bpta-multi-device-window-direction
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Window Forms"
updated: "2026-11-23 13:50:29"
---
# Window Orientation

#### Overview

Window orientation adaptation aims to solve the problem of window orientation in different app scenarios. Take a video app on a bar phone as an example. The home page of the app is usually displayed in portrait mode, while the full-screen video playback page is usually displayed in landscape mode. The core strategy is to dynamically adjust the display policy of the app window [orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#orientation9) (hereinafter referred to as the **window rotation policy**) to ensure improved user experience in different user interaction scenarios.

This topic covers the following content:

- Prerequisites and constraints: describe the meaning of the window orientation and specify how to select a more appropriate window rotation policy against the backdrop of diversified device forms.
- Enumerated window rotation policies: describe the enumerated values of window rotation policies and parse the behavior mapping of each value on different device forms, helping you understand the underlying adaptation logic of the system.
- Implementation principles: describe the technical implementation mechanism and core process of configuring a window rotation policy for a page.

- Typical scenarios:
  - App home page: general page window rotation policy.
  - Game app: window rotation policy that supports locking in portrait or landscape orientation.
  - Gallery: window rotation policy that supports auto-rotation to four orientations and is controlled by the rotation switch in the control panel.
  - Individual stock details page & candlestick chart page: window rotation policy that is switched based on scenarios on the app combination page.
  - Video details page & full-screen playback page: window rotation policy that is switched based on user behavior on the same page.

#### Prerequisites and Constraints

Before you get started, you are advised to learn about [window manager](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-manager), [window rotation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-rotation), [display management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/display-manager), [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview), and [component navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navigation).

The landscape/portrait mode switching enables an app to display content in either landscape mode or portrait mode. It dynamically adjusts the window orientation within the app logic to accommodate orientations of different pages. For example, for an app that supports video playback on a bar phone, the home page is displayed in portrait mode, while the full-screen playback page is displayed in landscape mode.

As device forms become increasingly diversified, the rotation feature of app pages has been evolved from partial adaptation to full support. Therefore, selecting a proper rotation policy is critical to app development.

Currently, there are four display orientations in HarmonyOS, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/y0hBos0oSLiO1y0-CBj9Ew/en-us_image_0000002823965649.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=48CB56C9A21B3B8EC1D5F6222F9E5D4EB9AD1571EAC347B8A5F26236E3048D54)

**Basic definitions:**

Based on the physical screen size of the device, the display orientation of the device is defined as follows:

- Portrait (PORTRAIT): The screen height is greater than the width, and the charging port faces downward when the user holds the device in the forward direction (portrait mode by default).
- Reverse portrait (PORTRAIT_INVERTED): The screen height is greater than the width, but the equipment is upside down, that is, the charging port faces upward.
- Landscape (LANDSCAPE): The screen width is greater than the height, and the charging port faces rightward when the user holds the device in the forward direction (landscape mode by default).
- Reverse landscape (LANDSCAPE_INVERTED): The screen width is greater than the height, but the equipment is upside down, that is, the charging port faces leftward.

**Distinguishing methods**:

The system provides the **@ohos.display** module to obtain the current [orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10) and rotation angle of the screen (that is, **rotation** of [Display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display)). The screen orientation directly corresponds to the preceding four enumerated values, and the rotation angle indicates the clockwise rotation degree of the screen relative to the default orientation. The following table lists the mapping between the rotation angle and the screen orientation (using a common bar phone as an example).

| Return Value of the Screen Rotation Angle | Degree | Screen Orientation |
| --- | --- | --- |
| 0 | 0° | Portrait (**PORTRAIT**) |
| 1 | 90° | Reverse landscape (**LANDSCAPE_INVERTED**) |
| 2 | 180° | Reverse portrait (**PORTRAIT_INVERTED**) |
| 3 | 270° | Landscape (**LANDSCAPE**) |

#### Understanding Window Rotation Policies

The window rotation policies provides 18 options (see [Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#orientation9)). You can preset a rotation policy to control the window orientation of an app in different scenarios. To help you quickly understand these policies, the following describes the meanings and effects of the 18 enumerated values.

#### Fixed Orientation Policies

A fixed orientation policy means that the app window is locked in a specific display orientation (such as portrait or landscape) when the app is started or the page is redirected, and does not automatically rotate with the physical orientation of the device. The following five types of fixed orientation policies are available.

| Name | Value | Description |
| --- | --- | --- |
| PORTRAIT | 1 | Portrait. |
| LANDSCAPE | 2 | Landscape. |
| PORTRAIT_INVERTED | 3 | Reverse portrait. |
| LANDSCAPE_INVERTED | 4 | Reverse landscape. |
| LOCKED | 11 | Locked mode, where the window orientation is consistent with the current screen orientation (see [Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10)). |

Take a tri-fold phone in G state as an example. The following figures show the effects of the initial window orientation.

| Initial Orientation | Enumerated Value | App Startup Effect for a Device in Portrait Mode | App Startup Effect for a Device in Landscape Mode |
| --- | --- | --- | --- |
| Portrait | PORTRAIT | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/6eibg-5cQZS9PjSDdDdOQw/en-us_image_0000002795405622.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD3CC440242BDA12A2D9780AE0F83A1A6C003ED030D43A8BCFE44E4F50C6E3D5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/fM2_PxR8RRyXCsEZG-Tl3Q/en-us_image_0000002823965631.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3DA0863AFE6589A8F3F75CF22BD6AE6968511C76928E12AE32C3A834D2F5EE6) |
| Reverse portrait | PORTRAIT_INVERTED | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/oWyZJvKRRxmMnDGhfEV-mg/en-us_image_0000002795405628.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD2F436A960BFDCEB0EAE765FF671AB9487ACD2309208DCFB0C4954186A5A74E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/4WplcVS8TCS6fmiygndjVA/en-us_image_0000002795405650.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D72E771FCD4D2BB218E52C31CD4555DE5E5436A84C429AFF2AC41EAE82C30913) |
| Landscape | LANDSCAPE | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/swQOviyPSqmMilZMWjNBRg/en-us_image_0000002823965639.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=53441C6EF1C0B6574510D16387C652F53E3CFECDCD2B82DA5CA89E318B227279) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/DF3_rzhaTY2qqs4bG-cH8Q/en-us_image_0000002823965607.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D153B32BE95EBB53F34BFCBACBB325B3CC0BEEE328AC0B89071C3F106B542ACA) |
| Reverse landscape | LANDSCAPE_INVERTED | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/asBhMyfBQzW5-Y5BQVfBrQ/en-us_image_0000002795405642.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=189474ACE5CDBA585C965A047D6B62F2A3D10C416E51DC7AF5A2564A45BBC918) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/xTVE0FZMS5qfHfceo4Z-uQ/en-us_image_0000002795405614.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4377921256FC98DFD7A0FCEC372D216E222AAAD963B66B7BC78A97C73CF97610) |
| Locked mode | LOCKED | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/7vrc2vN7RO6w5Ij7DhvsTw/en-us_image_0000002795405638.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B29CB3AB2BEAF9045AA317A43E35FF76D4A4A152A298438C58B505DCA6D15F9B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/eGoZYggTQhySd_MraS74KQ/en-us_image_0000002824005629.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4294D28F126EA1D8D8551784F1FF2B7F3C8302C567050C241B5B0E0AD0224FAA) |

#### Auto-rotation Policies

An auto-rotation policy allows an app window to automatically adjust its display orientation based on the physical orientation of the device (determined by the gravity sensor) and may be affected by the rotation lock switch in the system control panel.

The rotation switch of the control panel is used to control whether the screen can be rotated. When the rotation lock icon is highlighted, the screen is locked and cannot be rotated. When the rotation lock icon is gray, the screen is unlocked and can be rotated.

For example, if you want the window to follow the rotation control of the control panel, including landscape, portrait, reverse landscape, and reverse portrait modes, you can set the rotation mode to **AUTO_ROTATION_RESTRICTED**.

If you do not want the window to follow the rotation control of the control panel, you can set the rotation mode to **AUTO_ROTATION**. In this case, the rotation of the app is not affected by the rotation lock in the control panel. The same applies to other rotation modes.

**Auto-rotation not controlled by the control panel**

The auto-rotation policies not controlled by the control panel include the following three types.

| Name | Value | Description |
| --- | --- | --- |
| AUTO_ROTATION | 5 | Automatically rotates with the sensor to four orientations: portrait, landscape, reverse portrait, and reverse landscape. This rotation is not controlled by the rotation switch in the control panel. |
| AUTO_ROTATION_PORTRAIT | 6 | Automatically rotates with the sensor to two orientations: portrait and reverse portrait. This rotation is not controlled by the rotation switch in the control panel. |
| AUTO_ROTATION_LANDSCAPE | 7 | Automatically rotates with the sensor to two orientations: landscape and reverse landscape. This rotation is not controlled by the rotation switch in the control panel. |

Take a tri-fold phone in G state as an example. The following figures show the effects of the auto-rotation policies that are not controlled by the control panel.

|  | Enumerated Value | Effect |
| --- | --- | --- |
| Free rotation (portrait/reverse portrait/landscape/reverse landscape) | AUTO_ROTATION | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/adENh_53S5e5lYO31UNysA/en-us_image_0000002823965601.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEFC1B8DEA164FB2DCC1C05B2B5B2045C454012B1AB442BAE7415FCFBCD4CBE0) |
| Portrait rotation (portrait/reverse portrait) | AUTO_ROTATION_PORTRAIT | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/DL2j0dUcREe494YRrkqxhA/en-us_image_0000002795565600.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2C01C6579934720C96FAFF9DD942C3D7DF29BFCEC83E4C8D3F941B309CF74AE) |
| Landscape rotation (landscape/reverse landscape) | AUTO_ROTATION_LANDSCAPE | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/W6eZmxtiSou852dDGQVcog/en-us_image_0000002795405626.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CF6F5118EB4072F138850A1CF809186396567B59D82BF8774EB4C9F2B138023) |

The rotation switch in the control panel is used to control whether the screen can be rotated. When the rotation lock icon is highlighted, the screen is locked and cannot be rotated. When the rotation lock icon is gray, the screen is unlocked and can be rotated.

For example, if you want the window to follow the rotation control of the control panel, including landscape, portrait, reverse landscape, and reverse portrait modes, you can set the rotation mode to **AUTO_ROTATION_RESTRICTED**.

If you do not want the window to follow the rotation control of the control panel, set the rotation mode to **AUTO_ROTATION**. In this case, the rotation of the app is not affected by the rotation lock of the control panel. The same applies to other rotation modes.

**Auto-rotation controlled by the control panel**

The auto-rotation policies controlled by the control panel include the following four types.

| Name | Value | Description |
| --- | --- | --- |
| AUTO_ROTATION_RESTRICTED | 8 | Automatically rotates with the sensor to four orientations: portrait, landscape, reverse portrait, and reverse landscape. This rotation is controlled by the rotation switch in the control panel. |
| AUTO_ROTATION_PORTRAIT_RESTRICTED | 9 | Automatically rotates with the sensor to two orientations: portrait and reverse portrait. This rotation is controlled by the rotation switch in the control panel. |
| AUTO_ROTATION_LANDSCAPE_RESTRICTED | 10 | Automatically rotates with the sensor to two orientations: landscape and reverse landscape. This rotation is controlled by the rotation switch in the control panel. |
| AUTO_ROTATION_UNSPECIFIED | 12 | Automatically rotates with the sensor, under the restriction of the rotation switch in the control panel. The orientation that can be rotated to is determined by the system. |

Take a tri-fold phone in G state (that is, the triple-screen display state when the tri-fold phone is fully unfolded) as an example. The following figures show the effects of the auto-rotation policies that are controlled by the control panel.

|  |  |  |
| --- | --- | --- |
| Free rotation (portrait/reverse portrait/landscape/reverse landscape) | AUTO_ROTATION_RESTRICTED | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/id-owEdXQTWSl6FOR3uzOw/en-us_image_0000002823965625.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=08C75A4D860C85E546820FD31B39E0174F3E648D8EAE52814699F77D85A70D37) |
| Portrait rotation (portrait/reverse portrait) | AUTO_ROTATION_PORTRAIT_RESTRICTED | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/CmZDxVo6S8K9nQuVg5Wi0g/en-us_image_0000002823965615.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=05FDEBC72D3B1E5015BC068B4783958C4C7CCC4257A628A8FB51FF39EBFA0807) |
| Landscape rotation (landscape/reverse landscape) | AUTO_ROTATION_LANDSCAPE_RESTRICTED | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/Ez_UJJSNSd-WfPQ9CdoBvQ/en-us_image_0000002795565602.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EAEE07F1A1EE3648F1D99258DE4B71CDC6742CC77AACF2FD0A656D4E81D1445) |
| Automatically rotates with the sensor, under the restriction of the rotation switch in the control panel. The orientation that can be rotated to is determined by the system. | AUTO_ROTATION_UNSPECIFIED | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/otFHlatKT8CIKiufMOAXBg/en-us_image_0000002823965605.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C684B5FE7357557E13F7159E7DABF907E5281ED496910A701B42A9FD243CA303) |

**Auto-rotation with a preferred orientation**

The rotation policy with a preferred orientation allows an app to temporarily switch to a specified orientation (such as portrait or landscape) when the app is started or an API is called. After that, the app automatically rotates with the device sensor. The auto-rotation is controlled by the rotation lock switch in the control panel. In addition, the orientation that can be rotated to is affected by the system's determination of the current device form. The following four types are available.

| Name | Value | Description |
| --- | --- | --- |
| USER_ROTATION_PORTRAIT | 13 | Temporarily rotates to portrait mode, and then automatically rotates with the sensor, under the restriction of the rotation lock in the control panel. The specific orientations available for rotation are determined by the system. |
| USER_ROTATION_LANDSCAPE | 14 | Temporarily rotates to landscape mode, and then automatically rotates with the sensor, under the restriction of the rotation lock in the control panel. The specific orientations available for rotation are determined by the system. |
| USER_ROTATION_PORTRAIT_INVERTED | 15 | Temporarily rotates to reverse portrait mode, and then automatically rotates with the sensor, under the restriction of the rotation switch in control panel. The orientation that can be rotated to is determined by the system. |
| USER_ROTATION_LANDSCAPE_INVERTED | 16 | Temporarily rotates to reverse landscape mode, and then automatically rotates with the sensor, under the restriction of the rotation switch in control panel. The orientation that can be rotated to is determined by the system. |

The orientation that can be rotated to is determined by the system: When the auto-rotation switch is turned on, the specific orientation (such as portrait, landscape, and reverse landscape) to which the window can be rotated is automatically determined by the system based on the current device form (such as a bar phone, foldable in unfolded state, or tablet) to provide the optimal experience. On a specific device, orientations that are not suitable for the user will be disabled. For example, on a bar phone, the window can rotate to the portrait, landscape, or reverse landscape mode, but cannot rotate to the reverse portrait mode.

#### Following the Home Screen Display Policies

This policy is applicable to apps that adapt to multiple device forms (such as phones, tablets, and foldables). It enables apps to automatically inherit the rotation policy of the system home screen, providing consistent rotation experience that meets user expectations on different devices. For example, in an app that adapts to both phones and tablets, if you want the app to rotate with the home screen on a tablet but remain locked in portrait mode on a phone, you can use this policy. This eliminates the need to write complex rotation logic for different devices.

This policy simplifies multi-device adaptation. You do not need to configure rotation behavior for each device type separately. The system automatically manages the orientation of the app window based on the home screen status. For details about the implementation, see [Following the Home Screen Rotation Policies](#section3434202623320).

| Name | Value | Description |
| --- | --- | --- |
| FOLLOW_DESKTOP | 17 | Follows the rotation mode of the home screen, where the window will rotate if the home screen rotates and will not rotate if the home screen does not. |

#### Selecting a Proper Window Rotation Policy

Different service pages of an app need to be configured with proper window rotation policies to provide the best user experience.

To correctly select a rotation policy, you can match the rotation policy based on whether auto-rotation is supported, the supported rotation direction, and the preset initial direction. For details, see the following table.

| Whether Auto-rotation Is Supported | Supported Orientation | Preset Initial Orientation | Window Rotation Policy |
| --- | --- | --- | --- |
| Fixed orientation | N/A | Portrait | PORTRAIT |
| N/A | Landscape | LANDSCAPE |  |
| N/A | Reverse portrait | PORTRAIT_INVERTED |  |
| N/A | Reverse landscape | LANDSCAPE_INVERTED |  |
| Controlled auto-rotation | Portrait/Reverse portrait | N/A | AUTO_ROTATION_PORTRAIT_RESTRICTED |
| Landscape/Reverse landscape | N/A | AUTO_ROTATION_LANDSCAPE_RESTRICTED |  |
| A maximum of four orientations are supported, but the rotation is determined by the system. | N/A | AUTO_ROTATION_UNSPECIFIED |  |
| Portrait | USER_ROTATION_PORTRAIT |  |  |
| Landscape | USER_ROTATION_LANDSCAPE |  |  |
| Reverse portrait | USER_ROTATION_PORTRAIT_INVERTED |  |  |
| Reverse landscape | USER_ROTATION_LANDSCAPE_INVERTED |  |  |
| Following the orientation of the home screen | N/A | N/A | FOLLOW_DESKTOP |

The preceding table can also be abstracted into the following decision-making logic, as shown in the figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/SFjQTO8kSKqyivu8a7tUxg/en-us_image_0000002824005631.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BE634DB00EA0813ED8339B3494934B9F207F6059EB707FFB3602ED52CC008AD)

The auto-rotation policy that is not restricted by the control center is not recommended and therefore is not included in the table. If this policy is required in specific scenarios, you can directly use it in [Auto-rotation Policies](#section180611396137).

**Window policy tool class**

To improve the usability of window rotation policy selection, we provide a set of tool classes for selecting window rotation policies based on the preceding policy decision-making logic figure. Three usage modes are supported.

1. Directly obtain the policy value through chain property access.
  If you need to hardcode the policy value in the code, you can use the OrientationPresets constant in the tool class and perform three-level chain calling to obtain the rotation policy enumeration. The following is an example:
  ```
  @Component
  export struct Home {
    windowObj: window.Window | undefined = undefined;
    // ...
  
    aboutToAppear(): void {
      this.tabBarsInfo.setTabList(TabBarsInfo);
      try {
        this.windowObj = (this.getUIContext().getHostContext() as common.UIAbilityContext).windowStage.getMainWindowSync()
      } catch (err) {
        Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
      }
  
      // Use the WindowOrientationHelper tool to directly obtain the rotation strategy enumeration through chained calls.
      this.windowObj?.setPreferredOrientation(WindowOrientationHelper.presets.FOLLOW_DESKTOP)
        .catch((err: BusinessError) => {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
        });
      // ...
    }
  
    aboutToDisappear() {
      // Use the WindowOrientationHelper tool to directly obtain the rotation strategy enumeration through chained calls.
      this.windowObj?.setPreferredOrientation(WindowOrientationHelper.presets.FIXED.UNSPECIFIED)
        .catch((err: BusinessError) => {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
        });
    }
  
    // ...
  
    build() {
      // ...
    }
  }
  ```
2. Dynamically select a rotation policy using a function selector.
  If you have determined the main behavior mode in a specific UI scenario and only need to refine the policy based on conditions, you can use this method. The following is an example:
  ```
  @Component
  export struct PortraitModeGame {
    windowObj: window.Window | undefined = undefined;
    // ...
  
    aboutToAppear(): void {
      try {
        this.windowObj = (this.getUIContext().getHostContext() as common.UIAbilityContext).windowStage.getMainWindowSync()
      } catch (err) {
        Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
      }
  
      // Obtain the PORTRAIT rotation strategy enumeration through the function selector.
      this.windowObj?.setPreferredOrientation(WindowOrientationHelper.fixed('PORTRAIT'))
        .catch((err: BusinessError) => {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
        });
      // ...
    }
  
    // ...
    build() {
      // ...
    }
  }
  ```
3. Dynamically select a rotation policy using a general selector.
  If you need to dynamically determine all rotation parameters in a specific UI scenario, you can use the **select** method to define the input parameters of the policy selector. The following is an example:
  ```
  @Component
  export struct VideoDetail {
    windowObj: window.Window | undefined = undefined;
    // ...
  
    aboutToAppear() {
      // ...
  
      // Dynamically select an appropriate rotation strategy through a selector.
      this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
        mode: 'autoRotate',
        range: 'ALL_ORIENTATIONS',
        preferred: 'UNSPECIFIED'
      }))
        .catch((err: BusinessError) => {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
        });
    }
  
    onFullScreenChange(): void {
      if (this.isFullScreen) {
        if (this.isClick) {
          if (this.widthBp === WidthBreakpoint.WIDTH_SM || this.widthBp === WidthBreakpoint.WIDTH_LG ||
            this.heightBp === HeightBreakpoint.HEIGHT_LG) {
            // Dynamically select an appropriate rotation strategy through a selector.
            this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
              mode: 'autoRotate',
              range: 'LANDSCAPE_ONLY'
            }))
              .catch((err: BusinessError) => {
                Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
              });
          }
        }
      } else {
        // Dynamically select an appropriate rotation strategy through a selector.
        this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
          mode: 'autoRotate',
          range: 'ALL_ORIENTATIONS',
          preferred: 'UNSPECIFIED'
        }))
          .catch((err: BusinessError) => {
            Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
          });
      }
    }
  
  
    private onWindowSizeChange: (windowSize: window.Size) => void = () => {
      if (this.isClick) {
        return;
      }
      if (this.widthBp === WidthBreakpoint.WIDTH_SM) {
        this.isFullScreen = false
        // Dynamically select an appropriate rotation strategy through a selector.
        this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
          mode: 'autoRotate',
          range: 'ALL_ORIENTATIONS',
          preferred: 'UNSPECIFIED'
        }))
          .catch((err: BusinessError) => {
            Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
          });
      }
  
      if (this.widthBp === WidthBreakpoint.WIDTH_MD && this.heightBp === HeightBreakpoint.HEIGHT_SM) {
        this.isFullScreen = true;
      }
    };
  
    async aboutToDisappear() {
      // ...
      // Dynamically select an appropriate rotation strategy through a selector.
      this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
        mode: 'autoRotate',
        range: 'ALL_ORIENTATIONS',
        preferred: 'UNSPECIFIED'
      }))
        .catch((err: BusinessError) => {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
        });
      // ...
    }
  
  
    build() {
      // ...
    }
  
  }
  ```
  In the tool class, the input parameter type of the **select** method is **OrientationConfig**, which is classified into three subtypes based on the logic: **AutoRotateConfig**, **FollowDesktopConfig**, and **FixedConfig**. For example, for **AutoRotateConfig**, which uses three-layer abstract dimensions, you need to add the **range** and **preferred** fields to the configuration to determine the window rotation policy that meets the scenario requirements. The **OrientationConfig** type is defined as follows:
  ```
  /**
   * Orientation Type (used uniformly for fixed orientation and preferred orientation of auto rotation)
   */
  export type WindowOrientationType =
    | 'UNSPECIFIED' // Unspecified (lock current orientation for fixed mode, no preferred orientation for auto rotation)
      | 'PORTRAIT'
      | 'LANDSCAPE'
      | 'PORTRAIT_INVERTED'
      | 'LANDSCAPE_INVERTED';
  
  /**
   * Auto Rotation Range
   */
  export type AutoRotateRange =
    | 'LANDSCAPE_ONLY' // Landscape only (including forward and reverse landscape)
      | 'PORTRAIT_ONLY' // Portrait only (including forward and reverse portrait)
      | 'ALL_ORIENTATIONS'; // All orientations (support all directions)
  
  // ...
  /**
   * Fixed Orientation Configuration
   */
  export interface FixedConfig {
    mode: 'fixed';
    orientation?: WindowOrientationType; // Omitted or 'UNSPECIFIED' means lock current orientation
  }
  
  /**
   * Auto Rotation Configuration
   */
  export interface AutoRotateConfig {
    mode: 'autoRotate';
    range: AutoRotateRange; // Rotation range
    preferred?: WindowOrientationType; // Preferred orientation (valid only when range = 'ALL_ORIENTATIONS')
  }
  
  /**
   * Follow Desktop Configuration
   */
  export interface FollowDesktopConfig {
    mode: 'followDesktop';
  }
  
  /**
   * Union type of window rotation strategy configuration
   */
  export type OrientationConfig = FixedConfig | AutoRotateConfig | FollowDesktopConfig;
  ```
  For details about how to use the preceding tool classes, see the cases in typical scenarios in this guide.

#### Configuring a Rotation Policy for an App

To meet the flexible and ever-changing UI interaction requirements, the system supports **app-level**, **window-level**, and **page-level** window policy configuration solutions, and provides window rotation policy configurations for **subwindows** and **floating windows**.

#### App-Level Configuration

You can set the initial window rotation policy of an app by configuring the **orientation** attribute in the **module.json5** file of the HAP, which affects the startup orientation of the entire app.

**orientation** is used to configure the window display status when the app starts. If the app needs to be started in the default landscape or portrait mode, set this field accordingly.

For details about the supported parameters, see the enumerated values of **orientation** under [abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) in the **module.json5** file.

```
{
  "module": {
    // ...
    "abilities": [
      {
        "name": "EntryAbility",
        // ...
        "orientation": "unspecified",
        // ...
      }
    ],
    // ...
  }
}
```

You can configure the default rotation policy based on service requirements.

- For an app, which is in portrait mode on a bar phone or a bi-fold phone in folded state, and is rotatable by default on a tablet or a bi-fold phone in unfolded state, you are advised to set the default rotation policy to FOLLOW_DESKTOP.
- For an app in portrait mode, you are advised to set the default rotation policy to PORTRAIT.
- For an app in landscape mode (such as a MOBA game), which is displayed in landscape mode by default when it starts, the following situations may occur:
  - Only the landscape mode is supported. You are advised to set the default rotation policy to LANDSCAPE.
  - Both landscape and reverse landscape modes are supported. You are advised to set the default rotation policy to AUTO_ROTATION_LANDSCAPE or AUTO_ROTATION_LANDSCAPE_RESTRICTED (whether the rotation is controlled by the rotation switch in the control panel).
- For a rotatable app, you are advised to set the default rotation policy to AUTO_ROTATION_RESTRICTED.

In scenarios where rotation lock needs to be controlled through the control panel, you can select a rotation policy field that ends with **RESTRICTED**.

The fields end with this word indicate that the rotation behavior is controlled by the switch in the control panel. When the switch is turned on, the app does not rotate with the device. When the switch is turned off, the app rotates with the device.

Take the Notepad app as an example. When the rotation lock is disabled, the app page automatically switches to landscape or portrait mode as the phone rotates. When the rotation lock is enabled, the app page does not rotate. In this case, set the rotation policy to **AUTO_ROTATION_RESTRICTED**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/hUKCsnWnSom3-53Z4rvzNw/en-us_image_0000002795405660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CF51C0E0F254F9AD319CBBC1A7F1FB35E3F883D2D53C6EF5B3D0354DDA3E3AE)

#### Window-Level Configuration

It applies to the entire app component window, defines the screen rotation policy of the window, and takes effect for route redirection implemented based on the **Navigation** component and **Router** module. Once configured, the configuration takes effect for all pages in the window unless it is explicitly modified.

1. You can call the **window.setPreferredOrientation()** method in **onWindowStageCreate()** to set the default orientation of the entire app window.

```
setWindowOrientation(orientation: window.Orientation): void {
  this.mainWindow.setPreferredOrientation(orientation)
    .then(() => {
      hilog.info(0x0000, 'testLog', `Succeeded in setting window orientation.`);
      // Update window orientation.
      this.mainWindowInfo.orientation = orientation;
    })
    .catch((err: BusinessError) => {
      hilog.error(0x0000, 'testLog', `Failed to set window orientation. Code: ${err.code}, message: ${err.message}`);
    });
}
```

2. If the window rotation policies of the pages in the app are inconsistent, perform this step. When a page is displayed, call **window.setPreferredOrientation()** in **aboutToAppear** to define the window rotation policy for the current page. When a page is closed, call **window.setPreferredOrientation()** in **aboutToDisappear** to restore the window rotation policy for the page to be displayed.

```
@StorageLink('mainWindow') mainWindow?: window.Window = undefined;
public lastOrientation?: window.Orientation;

aboutToAppear(): void {
  if (this.mainWindow === undefined) {
    return;
  }
  this.lastOrientation = this.mainWindow!.getPreferredOrientation();
  this.mainWindow!.setPreferredOrientation(window.Orientation.LANDSCAPE);
}

aboutToDisappear(): void {
  this.mainWindow!.setPreferredOrientation(this.lastOrientation)
}
```

Typical scenarios include video and image apps.

Switching between landscape and portrait modes on the video playback window

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/gs7-f5myQc2Jl71-UDxSLQ/en-us_image_0000002795405630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B127FF745D7E59B8F2FCACDAC02F8E874458DBBC4A948AD3712B0B806DCCD9A)

#### Page-Level Configuration

It applies to the currently displayed page (**NavDestination** component) and takes effect only for route redirection implemented based on the **Navigation** component. It allows you to dynamically adjust the window rotation policy for different pages based on service requirements. During page route redirection, the system automatically switches to the window rotation policy corresponding to the next page to be displayed.

The **NavDestination** component provides the [preferredOrientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#preferredorientation19) attribute, which allows you to configure the window rotation policy for each page independently without affecting each other. During page redirection, the window rotation policy, which is set through **preferredOrientation**, is automatically updated to the one corresponding to the next page. When the previous page is returned, the window rotation policy, which is set through **preferredOrientation**, is automatically updated to the one corresponding to the previous page.

#### Solution Comparison

| Window Rotation Policy Configuration Solution | Advantages | Disadvantages | Applicable Scenario |
| --- | --- | --- | --- |
| App level | The initial app startup orientation can be set.If the window rotation policies of all pages in an app are the same, the policy needs to be configured only once. | If the window rotation policies of pages in the app are inconsistent, the window rotation policy cannot be switched. In this case, the window-level or page-level window policy is required. | The initial app startup orientation needs to be set.The window rotation policies of all pages in the app are the same. |
| Window level | The configuration takes effect for all pages in the same window.Route redirection implemented based on the **Navigation** component and **Router** module is supported.High version compatibility (API version 9 or later). | If the window rotation policies of pages are inconsistent, you need to set the window rotation policy when a page is displayed and closed. | Page route redirection is implemented based on the **Router** module.The app is developed based on a version earlier than API version 19. |
| Page level | The window rotation policy of each page is configured separately. When a page is redirected, the window rotation policy is automatically updated.The window rotation policy is configured for each page, making it easier and more flexible to use. | Limited version compatibility (API version 19 or later).Only page route redirection implemented based on the **Navigation** component is supported. | The window rotation policies of pages in the app are inconsistent.Page route redirection is implemented based on the **Navigation** module.The app is developed based on a version later than API version 19. |

#### Rotation of the App's Subwindows

In the app rotation scenario, the system controls the size of the app's main window, whereas the app itself manages the sizes and positions of its subwindows. If subwindows exist, it is advisable to adjust their sizes and positions when the app rotates. Otherwise, the subwindows may become truncated during rotation, as shown in the following figure. (The default rotation policy for bar phones is **UNSPECIFIED**. If the rotation lock is disabled, the app will not rotate. To enable the app to rotate with the device, you can set its rotation policy to **AUTO_ROTATION** via the **orientation** field under **abilities** of the **module.json5** file.

| Portrait Display Before Rotation | Landscape Display After Rotation (Before Adjustment) |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/8OUW2Ce8TZOgfFtl0bnZng/en-us_image_0000002823965635.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DF14E84DD995EEEAE34138D6B405BC1D88242C7DC23D8B94821B273CD5B4E9C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/Br5pRiKWTjGb3Uxv_wTAqA/en-us_image_0000002795565598.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B344E51738A5A8ADED6081788766EAAB3F78557620BCEE932080131036844CA) |

**Implementation**

The system provides the following APIs for listening for device window size changes and setting the sizes and positions of app subwindows:

1. on('windowSizeChange') is used to enable the listening for window size changes, and its callback will be triggered when the window is rotated.
2. resize() is used to change the window size. If the window is rotated, you should adjust the widths and heights of its subwindows in a timely manner.
3. moveWindowTo() is used to move the window position. If the window is rotated, you should adjust the positions of its subwindows in a timely manner.

To adjust the subwindow size based on the app rotation orientation, you can use the **on('windowSizeChange')** API to listen for window size changes and call the **resize()** and **moveWindowTo()** APIs in the callback function to adjust the subwindow sizes and positions, respectively.

You can call the [setFollowParentWindowLayoutEnabled()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setfollowparentwindowlayoutenabled17) API to specify whether the layout of the subwindow or modal window follows its main window. If set to follow, the subwindow or modal window will not require additional adaptation after rotation.

```
import { window } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const SUB_WINDOW_LEFT_OFFSET: number = 50;
const SUB_WINDOW_TOP_OFFSET: number = 500;
const TAG: string = 'subWindowAdaptWhenRotate';
const DOMAIN: number = 0x0000;

@Entry
@Component
struct Index {
  public mainWindow: window.Window | undefined = undefined;
  public subWindow: window.Window | undefined = undefined;

  aboutToAppear(): void {
    // create subWindow
    this.createSubWindow();

    this.mainWindow = AppStorage.get('mainWindow');
    if (!this.mainWindow) {
      return;
    }
    this.mainWindow.on('windowSizeChange', () => {
      this.adjustSubwindowSizeAndPosition();
    })
  }

  private adjustSubwindowSizeAndPosition(): void {
    if (!this.subWindow) {
      hilog.error(DOMAIN, TAG, 'subWindow is null');
      return;
    }
    let subwindowRect: window.Rect | null = null;
    try {
      subwindowRect = this.subWindow.getWindowProperties().windowRect;
    } catch (error) {
      hilog.warn(0x000, 'testTag', `getWindowProperties failed, code: ${error.code}, message: ${error.message}`);
    }
    let newWidth: number = subwindowRect!.height;
    let newHeight: number = subwindowRect!.width;
    let newX: number = subwindowRect!.top;
    let newY: number = subwindowRect!.left;
    this.subWindow.resize(newWidth, newHeight)
      .then(() => {
        hilog.info(DOMAIN, TAG, 'Succeeded in changing the window size')
      }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, `Failed to change the window size. Cause code: ${err.code}, message: ${err.message}`);
    });

    this.subWindow.moveWindowTo(newX, newY)
      .then(() => {
        hilog.info(DOMAIN, TAG, 'Succeeded in moving the window');
      }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, `Failed to move the window. Cause code: ${err.code}, message: ${err.message}`);
    });

  }

  // ...
}
```

**Effect**

The following demonstrates the effects of setting the size and position of an app's subwindows across different rotation orientations based on sample code. The subwindows exhibit distinct sizes and positions in portrait and landscape modes.

| Portrait Display Before Rotation | Landscape Display After Rotation |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/1WHyRkeXSJ6mFEMWhck9Sw/en-us_image_0000002823965617.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0687FD6D260A87DDF025F9092BD514398BAC0AAF4EE9414A63DEF0DEA974FC30) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/_QX1E6cPSAODrrPHyeATLQ/en-us_image_0000002823965629.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CAE7B0C4A66070EB3F86A5D36B9E2627AFEEB529E92FB5B5894D90C01E1B6D2) |

#### Rotation of the Floating Window

By default, the floating window is in portrait mode. However, for games and video apps run in landscape mode, the horizontal floating window provides better experience. You can add **landscape** or **landscape_auto** to the **preferMultiWindowOrientation** attribute under the **abilities** tag in the **module.json5** configuration file to declare that your app supports the horizontal floating window or horizontal split-screen mode.

```
{
  "module": {
    // ...
    "abilities": [
      {
        "name": "EntryAbility",
        // ...
        "preferMultiWindowOrientation": "landscape_auto",
        // ...
      }
    ],
    // ...
  }
}
```

In this scenario, the multi-window layout can be dynamically changed to the horizontal layout, and APIs ([enableLandscapeMultiWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#enablelandscapemultiwindow12) and [disableLandscapeMultiWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#disablelandscapemultiwindow12)) need to be used.

```
private windowClass = (this.getUIContext().getHostContext() as common.UIAbilityContext).windowStage.getMainWindowSync()

aboutToAppear(): void {
  this.windowClass.enableLandscapeMultiWindow();
}

aboutToDisappear(): void {
  this.windowClass.disableLandscapeMultiWindow();
}
```

For example, when a video or game app is in landscape mode and the floating window is enabled, the page does not adapt to the landscape mode, leading to incomplete display or a poor viewing experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/QtqalNU1Q52_oE88s6oxUw/en-us_image_0000002795405646.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=189B7217C8B3AD6710A8863B07A45D6A1F90D649FF1300B3688DC13A66A3F4F3)

The following figure shows the effect after optimization.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/nwIy80eRT3C4YRpJVmf8mQ/en-us_image_0000002795405640.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6419F0F3F1FF9D1D154DDAAE0B3C8BBDBF2EA5D930E224D46A290EF507837887)

#### Configuring Rotation Policies for Multiple Devices

With the diversification of devices, some pages of an app need to be configured with different window rotation policies based on the device type to achieve the best user experience. To help you quickly adapt to different devices, we provide window rotation policies for multiple devices.

#### Background

1. Different devices have different restrictions on the use of rotation policies.
  In the following specific scenarios, the window rotation policies defined by developers may significantly reduce user experience due to different product definitions and usage scenarios. Therefore, the priority of the window rotation policies configured by the system is higher than that of the window rotation policies configured by the app. In this case, the actual window orientation of the app is scheduled by the system, and the window rotation policies defined by developers will be overwritten and do not take effect.
  | Device | Pura X in Folded State | PC | Vision | Wearable |
  | --- | --- | --- | --- | --- |
  | Specific display orientation | Follows the screen orientation. |  |  |  |
  | Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/d5czm6uwTMayHEx_bOiSGg/en-us_image_0000002824006135.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A66801A08E46A5F0E183058F87B7429A82E94F45FD9CD875E1F9B58037AA4500) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/0nq294qXRuCQ5xA9nMVdJQ/en-us_image_0000002823965643.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=52640463109B7FE3DBC66CA9F3BFF98C7064216A571D03EF62B2F0FFA69C72E3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/_SLG5ufHRSOrq3gHA71yNg/en-us_image_0000002823965621.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9F59EE2BA6B8A3EEFA2516FFEF468E4D9B48C6BF6EB15AAFACE24A3B0156758) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/f-d5J7QqQUG3-FDDOY5EzQ/en-us_image_0000002824006137.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=86B93415D85D4DDE520E9DF94A6EC4BFF6B044E3BDF2E27A964E377E65A6642D) |
2. Different interaction scenarios have different restrictions on the use of rotation policies.
  For example, in the following scenarios, the freeform window mode does not support the portrait mode, and the floating window is in portrait mode by default. However, for games and video apps running in landscape mode, the horizontal floating window provides a better experience.
  | Usage Scenario | Split Screen | Multitask View | Freeform Window | Global Annotation | Task List View |
  | --- | --- | --- | --- | --- | --- |
  | Specific display orientation | Automatically rotates with the sensor to four orientations: portrait, landscape, reverse portrait, and reverse landscape. This rotation is controlled by the rotation switch in the control panel. | Follows the screen orientation. | Locks the current window orientation after global annotation is enabled using a stylus. | Locks the current window orientation. |  |
  | Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/i6YlGnv2ST-mRfafBqLEtg/en-us_image_0000002824005633.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B7EC98328298579C39BDECFCB7E5A982674577A1832A44A875EC3F73A9D1F38) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/K7y0rnmmQaqJWDVVE53PFw/en-us_image_0000002795566098.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBB2DB3F0E721BF0CF5CA51B76DB26CA28FFB9D748326E34F6E42EF59725ECC0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/YQirVOiERw-E4OhG3RfY1A/en-us_image_0000002795405634.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E665CC8259E1D9923A1179E068875563F17B6FCAB85BFBFCFB8095EE90B4735) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/SUUxuFhtTJuqaoUEeQkn0w/en-us_image_0000002795406156.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A28356A76FB581BD710991CC36C0BACD72D0435288BD711256BB67D4DF338BB9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/XqrMG0BcS2y6E82goDnMjw/en-us_image_0000002823965647.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=93AB8F92DB9C68AE9466B821437A60C5450176BB343044653F48B1746A4EDDC1) |
3. For the same page, you may want to apply different rotation policies on different devices. For example, the video details page can only be displayed in portrait mode on a bar phone by default, but you may want it to be able to rotate freely to four orientations on a foldable phone in unfolded state.
4. Due to differences in device forms, you may want your app to have different startup orientations on different devices.

#### Following the Home Screen Rotation Policies

The following table lists the home screen rotation policies supported by mainstream HarmonyOS devices.

| Device Type | Phone | Widescreen Foldable Phone (Pura X Series) | Large Widescreen Foldable Phone (Pura X MAX Series) | Bi-fold Phone (Mate X Series) | Tri-fold Phone (Mate XT Series) | Tablet | PC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rotation supported | Unsupported | Internal screen: No External screen: No | Internal screen: Yes External screen: No | Internal screen: Yes External screen: No | F state (single-screen display): No M state (dual-screen display): Yes G state (triple-screen display): Yes | Supported | Window rotation policies cannot be configured for an app. |

For some apps, the portrait mode is used by default on a bar phone. However, on a tablet or a foldable device, the auto-rotation policy must be supported. If **setPreferredOrientation** is called in the lifecycle of an ability, a rotation animation may occur when the app starts. Therefore, you can set the **orientation** attribute in the **module.json5** configuration file to **FOLLOW_DESKTOP** so that the app follows the rotation mode of the home screen.

#### Implementing a Responsive Rotation Policy

For different device forms, you may want to use different rotation policies for the same page of an app. In this case, you need to listen for window size changes of the device and work with the system breakpoints to implement the responsive rotation policy. For details about the mapping between breakpoints and devices, see [Responsive Layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout).

1. In the **onWindowStageCreate** lifecycle of **EntryAbility**, use the **on('windowSizeChange')** method to listen for window size changes. In the callback, use **getWindowWidthBreakpoint()** and **getWindowHeightBreakpoint()** to obtain the stored changes of horizontal and vertical breakpoints in real time, and work with each page to implement the responsive rotation policy.

```
export default class EntryAbility extends UIAbility {
  uiContext?: UIContext;
  onWindowSizeChange: (windowSize: window.Size) => void = () => {
    let widthBp: WidthBreakpoint = this.uiContext!.getWindowWidthBreakpoint();
    AppStorage.setOrCreate(CommonConstants.WIDTH_BREAK_POINT, widthBp);
    let heightBp: HeightBreakpoint = this.uiContext!.getWindowHeightBreakpoint();
    AppStorage.setOrCreate(CommonConstants.HEIGHT_BREAK_POINT, heightBp);
  }

  // ...

  onWindowStageCreate(windowStage: window.WindowStage): void {
    // ...

    windowStage.loadContent('pages/Index', (err) => {
      // ...

      windowStage.getMainWindow().then((data: window.Window) => {
        try {
          this.uiContext = data.getUIContext();
        } catch (err) {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
        }

        let widthBp: WidthBreakpoint = this.uiContext!.getWindowWidthBreakpoint();
        AppStorage.setOrCreate(CommonConstants.WIDTH_BREAK_POINT, widthBp);

        let heightBp: HeightBreakpoint = this.uiContext!.getWindowHeightBreakpoint();
        AppStorage.setOrCreate(CommonConstants.HEIGHT_BREAK_POINT, heightBp);

        data.on('windowSizeChange', this.onWindowSizeChange);
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, 'testTag', `Error occured, error code: ${err.code}, error message: ${err.message}`);
      })

    });
  }

  // ...
}
```

2. In the **aboutToAppear** lifecycle of the page where the responsive rotation policy needs to be implemented, use the **on('windowSizeChange')** method to listen for window size changes and obtain the window size change information of the device in real time in the callback.

```
@Component
export struct VideoDetail {
  windowObj: window.Window | undefined = undefined;
  // ...

  aboutToAppear() {
    try {
      this.windowObj = (this.getUIContext().getHostContext() as common.UIAbilityContext).windowStage.getMainWindowSync()
    } catch (err) {
      Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
    }

    // ...
    this.windowObj?.on('windowSizeChange', this.onWindowSizeChange);

    // ...
  }
  // ...
}
```

Cancel the listening by calling **aboutToDisappear()**.

```
async aboutToDisappear() {
  // ...
  this.windowObj?.off('windowSizeChange')
}
```

3. In the **windowSizeChange** callback method of the page, ensure that a proper window rotation policy is configured for different devices during page switching based on the global changes of horizontal and vertical breakpoints.

```
@Component
export struct VideoDetail {
  // ...
  @StorageLink(CommonConstants.WIDTH_BREAK_POINT) widthBp: WidthBreakpoint = WidthBreakpoint.WIDTH_SM;
  @StorageLink(CommonConstants.HEIGHT_BREAK_POINT) heightBp: HeightBreakpoint = HeightBreakpoint.HEIGHT_SM;
  // ...

  // ...

  private onWindowSizeChange: (windowSize: window.Size) => void = () => {
    if (this.isClick) {
      return;
    }
    if (this.widthBp === WidthBreakpoint.WIDTH_SM) {
      this.isFullScreen = false
      // Dynamically select an appropriate rotation strategy through a selector.
      this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
        mode: 'autoRotate',
        range: 'ALL_ORIENTATIONS',
        preferred: 'UNSPECIFIED'
      }))
        .catch((err: BusinessError) => {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
        });
    }

    if (this.widthBp === WidthBreakpoint.WIDTH_MD && this.heightBp === HeightBreakpoint.HEIGHT_SM) {
      this.isFullScreen = true;
    }
  };

  // ...

  build() {
    // ...
}
```

On a foldable device, use the **display.on('foldStatusChange', callback())** method to listen for the folding status, and use **@StorageLink('isHalfFolded')** to save and update the global variable in real time.

```
@Component
export struct VideoPlayer {
  // ...
  @StorageLink('isHalfFolded') isHalfFolded: boolean = false;
  // ...
  private onFoldStatusChange: Callback<display.FoldStatus> = (data: display.FoldStatus) => {
    this.foldStatus = data;
    if (canIUse('SystemCapability.Window.SessionManager')) {
      if (data === display.FoldStatus.FOLD_STATUS_EXPANDED || data === display.FoldStatus.FOLD_STATUS_FOLDED ||
        data === display.FoldStatus.FOLD_STATUS_EXPANDED_WITH_SECOND_EXPANDED ||
        data === display.FoldStatus.FOLD_STATUS_FOLDED_WITH_SECOND_EXPANDED) {
        let widthBp: WidthBreakpoint = this.getUIContext().getWindowWidthBreakpoint();
        AppStorage.setOrCreate(CommonConstants.WIDTH_BREAK_POINT, widthBp);
        let heightBp: HeightBreakpoint = this.getUIContext().getWindowHeightBreakpoint();
        AppStorage.setOrCreate(CommonConstants.HEIGHT_BREAK_POINT, heightBp);
      }
      if (data === display.FoldStatus.FOLD_STATUS_FOLDED_WITH_SECOND_EXPANDED && this.isFullScreen) {
        this.windowObj?.setPreferredOrientation(window.Orientation.AUTO_ROTATION_LANDSCAPE_RESTRICTED)
          .catch((err: BusinessError) => {
            Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
          });
      } else {
        this.windowObj?.setPreferredOrientation(window.Orientation.AUTO_ROTATION_UNSPECIFIED)
          .catch((err: BusinessError) => {
            Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
          });
      }
    }
  };

  aboutToAppear(): void {
    // ...
    if (canIUse('SystemCapability.Window.SessionManager')) {
      try {
        display.on('foldStatusChange', this.onFoldStatusChange);
      } catch (error) {
        let err = error as BusinessError;
        Logger.error('VideoPlayer', `onFoldStatusChange failed, code = ${err.code}, message = ${err.message}`);
      }
    }
  }
  // ...

  build() {
    // ...
}
```

#### Optimizing the Performance of Switching Between Landscape and Portrait Modes

When the window rotates, the change in screen size triggers a re-layout of the page. To improve the smoothness of switching between landscape and portrait modes, performance has to be optimized as follows:

**Freezing the custom components**

When the entire window is rotated, the page layout is re-arranged. As only the playback content needs to be displayed, you can freeze the rest custom components to avoid UI re-rendering caused by rotation. For example, the details information under the video may be designed as a separate component.

```
@Component({ freezeWhenInactive: true })
  // Added custom component freezing function
struct VideoDetailView {
  build() {
    Scroll() {
      // ...
    }
  }
}
```

**Using autoResize for images**

If some oversized images on the rotated page have not been properly cropped, you can set the **autoResize** attribute to crop the images to a proper size. This attribute sets the component's display area to match the image source size during rendering, which reduces memory usage. For example, if the original image size is 1920 × 1080 px but the display area is 200 × 100 vp, the sampling size is reduced to 200 × 100 vp during decoding.

```
@Builder
function ImageItem(imageSrc: ResourceStr) {
  Stack({}) {
    Image(imageSrc)
      .width('100%')
      .height('100%')
      .autoResize(true)// Use auto_resize attributes on images
      .borderRadius(8)
      .objectFit(ImageFit.Fill)
      .backgroundColor('#1AFFFFFF')
  }
}
```

**Checking time-consuming operations**

Check whether the current page has any redundant **OnAreaChange** event, **blur** attribute, or **linearGradient** attribute. These can be time-consuming and should be optimized based on their necessity.

#### Setting the Window Rotation Policy Using the Multi-Device Tool Module

#### Overview

During HarmonyOS app development, the system provides multiple window rotation policies (for details, see [Understanding Window Rotation Policies](#section7778165616124)), including the modes of fixed orientation, auto-rotation, and following the orientation of the home screen. There are a large number of policy enumerations and complex classifications. Developers need to repeatedly refer to the documentation for selection in different service scenarios. During adaptation to multiple devices (such as bar phones, foldables, and tablets), the adaptation logic needs to be implemented separately for each device usage scenario. There is a lack of unified encapsulation and dynamic adaptation capabilities, resulting in high code complexity and difficulties in maintenance and reuse.

The multi-device tool module is designed to address these pain points. It comes with preset window policy configurations for 20 common page types, abstracting complex code logic into simple configuration declarations. Developers only need to pass the corresponding page type to use the module to parse and apply the window policy. Additionally, the module provides a responsive rule engine that dynamically matches window policy configurations based on device forms, enabling one-time configuration and multi-device adaptation.

The following figure shows the overall collaboration process between the application layer, multi-device tool module, and system layer.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/VBBRmokoROmagzjp4H2FtQ/en-us_image_0000002823966137.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBE0A0E91C6C91B9E4D6810BFEA7AB607270A11A765D8208267F05B4C511344C)

**Responsive rule engine** (**responsiverule** directory module)

The core of the responsive rule engine module is to dynamically match window rotation policies based on a series of internal rules.

**Window policy control** (**orientation** directory module)

The window policy control module applies the parsed orientation configuration to the system window. OrientationStrategy provides the mapping logic from abstract configurations to system enumerations and supports three modes: fixed, autoRotate, and followDesktop. Presets provides out-of-the-box preset orientation configurations for 20 common page types.

**Collaboration relationship**

The preset or custom configuration in the window policy control module provides options. The rule engine determines the matching mode, and the **OrientationStrategy** in the window policy control module is responsible for applying the configuration. You only need to pass the device context and preset or custom configuration to the responsive rule engine. The responsive rule engine then dynamically matches and returns a window policy configuration value based on changes in the window form, device form, and folding status. The **OrientationStrategy** module maps the returned value to the corresponding system window rotation policy.

#### Responsive Rule Engine

In multi-device adaptation scenarios, the same page usually needs to use different window rotation policies on different device forms. Traditionally, the condition judgment logic needs to be manually implemented on each page, and the window rotation policy needs to be adapted based on the device dimensions and aspect ratio. The code is scattered and difficult to maintain. The responsive rule engine abstracts such condition judgment into declarative rule configuration. Developers only need to describe "what policy to use under what conditions." The engine automatically evaluates and returns the matching configuration based on the actual device context during runtime, eliminating the need for manually writing condition branches.

**Rule structure**

The core data structure of the rule engine consists of three layers.

| Level | Type | Description |
| --- | --- | --- |
| Condition | Condition | A condition consists of a field name, operator, and comparison value. A complete condition is as follows: { field: 'windowWidthVp', operator: EQUAL, value: 600 } indicates whether the vp value of the window width is 600. |
| Rule | Rule<T> | A group of conditions (conditions: Condition[]) are combined using the AND operator. If all conditions are met, the corresponding value: T is returned. A complete Rule<number> is as follows: {conditions: [{ field: 'windowWidthVp', operator: GREATER_THAN_OR_EQUAL, value: 600 },{ field: 'windowWidthVp', operator: LESS_THAN, value: 840 }],value: 2}, which indicates that when the vp value of the window width is greater than or equal to 600 and less than 840, the value 2 is returned. |
| Responsive value | ConditionResponsiveValue<T> | Top-level container, which contains the rule list rules: Rule<T>[] and the default value defaultValue: T. |

**Operator**

The engine provides multiple built-in operators, which can be classified into the following types based on application scenarios:

- Value comparison

| Operator | Description |
| --- | --- |
| EQUAL | Equal to |
| NOT_EQUAL | Not equal to |
| GREATER_THAN | Greater than |
| GREATER_THAN_OR_EQUAL | Greater than or equal to |
| LESS_THAN | Less than |
| LESS_THAN_OR_EQUAL | Less than or equal to |

- Interval judgment

| Operator | Description |
| --- | --- |
| BETWEEN | Closed interval |
| BETWEEN_LEFT_OPEN | Left-open interval |
| BETWEEN_RIGHT_OPEN | Right-open interval |
| BETWEEN_OPEN | Open interval |
| NOT_BETWEEN | Not in the interval |

- String matching

| Operator | Description |
| --- | --- |
| CONTAINS | Contains substring |
| NOT_CONTAINS | Does not contain substring |
| STARTS_WITH | Starts with ... |
| ENDS_WITH | Ends with ... |
| MATCHES | Regular expression matching (the condition value is a regular expression string) |

- Set operations

| Operator | Description |
| --- | --- |
| IN | In the set |
| NOT_IN | Not in the set (negation of the preceding) |

**Evaluation process**

ResponsiveValueResolver.getValue(context: Object | undefined, responsiveValue: ResponsiveValue<T>) is the evaluation entry of the engine. The internal process can be summarized as follows:

1. Short-circuit matching: Rules are evaluated in the order of the Rules array. The first rule that matches all conditions is returned immediately, and subsequent rules are not executed.
2. AND semantics: All conditions in the same rule must be met. If any condition fails, the entire rule is skipped.
3. Type safety: The engine performs runtime type check before evaluation. If the type does not match, a warning is generated and the value is rolled back to the default value instead of failing silently.
4. Fallback assurance: Regardless of whether the context is complete or the rule is matched, the defaultValue is always returned as the final result to ensure that the service process is not interrupted.

```
export class ResponsiveValueResolver {
  // Evaluate rules against the developer-defined Context.
  // Returns the first matching rule's value, or defaultValue when none match.
  // Context is typed as Object so the developer can pass their own context class.
  static getValue<T>(context: Object | undefined, responsiveValue: ResponsiveValue<T>): T | undefined {
    if (!responsiveValue) {
      return undefined;
    }

    if (!context) {
      return responsiveValue.defaultValue;
    }

    const ctxRecord: Record<string, ConditionValue> = context as Object as Record<string, ConditionValue>;

    for (let i = 0; i < responsiveValue.rules.length; i++) {
      const rule: Rule<T> = responsiveValue.rules[i];
      let allMatch = true;
      for (let j = 0; j < rule.conditions.length; j++) {
        const condition: Condition = rule.conditions[j];
        const ctxValue: ConditionValue | undefined = ctxRecord[condition.field];

        if (ctxValue === undefined) {
          Logger.warn(
            `[ResponsiveValueResolver] field '${condition.field}' not in context, rule will fall back to defaultValue`);
          allMatch = false;
          break;
        }

        if (!ResponsiveValueResolver.isConditionValue(ctxValue as Object)) {
          Logger.warn(
            `[ResponsiveValueResolver] field '${condition.field}' value is not a valid ConditionValue ` +
            `(string|number|boolean|array of them), rule will fall back to defaultValue`);
          allMatch = false;
          break;
        }

        const predicate: Predicate = OPERATOR_PREDICATES[condition.operator];
        if (!predicate) {
          Logger.warn(`[ResponsiveValueResolver] Unknown operator: ${condition.operator}`);
          allMatch = false;
          break;
        }
        if (!ResponsiveValueResolver.areTypesCompatible(condition.operator, ctxValue, condition.value)) {
          Logger.warn(
            `[ResponsiveValueResolver] type mismatch for field '${condition.field}':` +
            ` operator '${condition.operator}' is incompatible with context value and condition value types,` +
            ` rule will fall back to defaultValue`);
          allMatch = false;
          break;
        }
        if (!predicate(ctxValue, condition.value)) {
          allMatch = false;
          break;
        }
      }

      if (allMatch) {
        return rule.value;
      }
    }

    return responsiveValue.defaultValue;
  }

  // Validate that a context field value conforms to ConditionValue at runtime,
  // guarding against unsafe casts when a developer passes a custom context object.
  private static isConditionValue(value: Object): boolean {
    // ...
  }

  // Ensure the runtime types of ctxValue and condValue are compatible with the
  // operator before invoking the predicate, so mismatches are reported instead
  // of silently making a rule fail to match.
  private static areTypesCompatible(operator: Operator, ctxValue: ConditionValue, condValue: ConditionValue): boolean {
    // ...
  }
}
```

**Code example of the window policy rule for full-screen landscape video playback**

A complete set of condition rules is configured for the full-screen video playback page of a long video app in landscape mode, which is the best entry point for understanding the rule engine. When a horizontal video is played in full screen mode, different device forms require different rotation policies. The corresponding preset configurations are defined as follows:

```
export class ResponsiveOrientationConfig {
  // ...
  private static getLandscapeVideoFullscreenConfigData(): ConditionResponsiveValue<OrientationConfig> {
    return {
      rules: [
        {
          conditions: [
            { field: 'displayLongEdgeVp', operator: Operator.GREATER_THAN_OR_EQUAL,
              value: LANDSCAPE_FULLSCREEN_LONG_EDGE_MIN },
            { field: 'displayLongEdgeVp', operator: Operator.LESS_THAN,
              value: LANDSCAPE_FULLSCREEN_LONG_EDGE_MID },
            { field: 'displayLongShortRatio', operator: Operator.GREATER_THAN_OR_EQUAL,
              value: LANDSCAPE_FULLSCREEN_RATIO_BAND_1 }
          ],
          value: { mode: 'autoRotate', range: AutoRotateRange.LANDSCAPE_ONLY }
        },
        {
          conditions: [
            { field: 'displayLongEdgeVp', operator: Operator.GREATER_THAN_OR_EQUAL,
              value: LANDSCAPE_FULLSCREEN_LONG_EDGE_MID },
            { field: 'displayLongEdgeVp', operator: Operator.LESS_THAN,
              value: LANDSCAPE_FULLSCREEN_LONG_EDGE_MAX },
            { field: 'displayLongShortRatio', operator: Operator.GREATER_THAN_OR_EQUAL,
              value: LANDSCAPE_FULLSCREEN_RATIO_BAND_2 }
          ],
          value: { mode: 'autoRotate', range: AutoRotateRange.LANDSCAPE_ONLY }
        }
      ],
      defaultValue: { mode: 'autoRotate', range: AutoRotateRange.ALL_ORIENTATIONS }
    };
  }
}
```

Matching results on different devices

| Device State | Device Long Side (vp) | Device Aspect Ratio | Hit Rule | Final Policy |
| --- | --- | --- | --- | --- |
| Bar phone | 600~840 | 1.25 | Rule 1 | Rotation in landscape mode only |
| Narrow and long bar phone (using Pocket 2 as an example) | 861 | 2.36 | Rule 2 | Rotation in landscape mode only |
| Bi-fold phone in folded state (using Mate X5 as an example) | 801 | 2.32 | Rule 1 | Rotation in landscape mode only |
| Bi-fold phone in unfolded state (using Mate X5 as an example) | 798 | 1.12 | No hit rule | Free rotation in all directions |
| Pura X Max (folded) | 672 | 1.46 | Rule 1 | Rotation in landscape mode only |
| Pura X Max (unfolded) | 939 | 1.41 | No hit rule | Free rotation in all directions |
| Tri-fold phone in G state (using Mate XT as an example) | 1107 | 1.42 | No hit rule, default | Free rotation in all directions |
| Tablet | 1600 | 1.6 | No hit rule, default | Free rotation in all directions |

The current tool module has preset configurations for some high-frequency scenarios. You can call **ResponsiveOrientationConfig.getConfig()** and pass the scenario enumeration of **PageType** to obtain the responsive orientation configuration **OrientationConfig**. Then, call the **OrientationStrategy.resolveResponsive()** method (for details about the method implementation, see the following section) and pass **OrientationConfig**. The engine automatically completes evaluation, improving the efficiency of model selection. The usage is as follows:

```
aboutToAppear() {
  // ...

  const config: ConditionResponsiveValue<OrientationConfig> =
    ResponsiveOrientationConfig.getConfig(PageType.LONG_VIDEO);
  try {
    this.windowObj?.setPreferredOrientation(
      OrientationStrategy.resolveResponsive(globalThis.context, config));
  } catch (err) {
    const error = err as BusinessError;
    Logger.error('VideoDetail', `setPreferredOrientation failed, code: ${error.code}, message: ${error.message}`);
  }
}
```

#### Orientation Window Policy Control

The orientation window policy control maps the abstract configuration declared by developers to the system **window.Orientation** enumeration values. You only need to follow the configuration methods and use scenarios of the three modes, without having to memorize all the underlying system enumerations.

**Orientation configuration types**

Before learning about policy mapping, let's look at the three orientation configuration types defined by the module. They form a union type, which is distinguished by the **mode** field:

```
// Physical orientation, used for fixed orientation and auto-rotate preferred.
export enum OrientationType {
  UNSPECIFIED = 'UNSPECIFIED',
  PORTRAIT = 'PORTRAIT',
  LANDSCAPE = 'LANDSCAPE',
  PORTRAIT_INVERTED = 'PORTRAIT_INVERTED',
  LANDSCAPE_INVERTED = 'LANDSCAPE_INVERTED',
}

// Allowed auto-rotation range.
export enum AutoRotateRange {
  LANDSCAPE_ONLY = 'LANDSCAPE_ONLY',
  PORTRAIT_ONLY = 'PORTRAIT_ONLY',
  ALL_ORIENTATIONS = 'ALL_ORIENTATIONS',
}

export interface FixedConfig {
  mode: 'fixed';
  orientation?: OrientationType;
}

export interface AutoRotateConfig {
  mode: 'autoRotate';
  range: AutoRotateRange;
  preferred?: OrientationType;
}

export interface FollowDesktopConfig {
  mode: 'followDesktop';
}

export type OrientationConfig = FixedConfig | AutoRotateConfig | FollowDesktopConfig;
```

**OrientationStrategy: policy mapping**

**OrientationStrategy** is the core of window policy control. It provides a series of static methods to convert the **OrientationConfig** returned by the responsive rule engine into the system **window.Orientation**. You can call the **setPreferredOrientation()** method to apply the matched window rotation policy to the current window.

The three modes of **OrientationStrategy** are as follows:

1. Fixed orientation policies:
  The fixed orientation policy locks the window in a specified orientation and does not change with the physical rotation of the device.
  | Configuring the orientation Parameter | Mapped to window.Orientation | Behavior Description |
  | --- | --- | --- |
  | UNSPECIFIED | LOCKED | Locks the current screen orientation and does not rotate with the sensor. |
  | PORTRAIT | PORTRAIT | Locks the portrait mode |
  | LANDSCAPE | LANDSCAPE | Locks the landscape mode |
  | PORTRAIT_INVERTED | PORTRAIT_INVERTED | Locks the reverse portrait mode |
  | LANDSCAPE_INVERTED | LANDSCAPE_INVERTED | Locks the reverse landscape mode |
  Application scenarios:
  - In scenarios where the orientation needs to be maintained when the page is accessed, use fixed() to lock the current orientation.
  - When customizing the responsive rule engine, use fixed(OrientationType.PORTRAIT) to lock the orientation to portrait mode only in the bar-type scenario.
2. autoRotate (Auto-rotate Policy)
  The auto-rotate policy allows the window to auto-rotate with the physical orientation of the device and is controlled by the rotation lock switch in the Control Panel. The **range** parameter is used to limit the range of rotation directions, and the optional **preferred** parameter is used to specify the preferred direction for the first application.
  | Configuration | Mapped to window.Orientation | Behavior Description |
  | --- | --- | --- |
  | range: LANDSCAPE_ONLY | AUTO_ROTATION_LANDSCAPE_RESTRICTED | Switch-controlled rotation between landscape mode and reverse landscape mode |
  | range: PORTRAIT_ONLY | AUTO_ROTATION_PORTRAIT_RESTRICTED | Switch-Controlled Rotation Between Portrait Mode and Reverse Portrait Mode |
  | range: ALL_ORIENTATIONS (no preference) | AUTO_ROTATION_UNSPECIFIED | Rotation in all directions. The rotation direction is determined by the system based on the device form and is controlled by a switch. |
  | range: ALL_ORIENTATIONS + preferred: PORTRAIT | USER_ROTATION_PORTRAIT | Temporarily switches to portrait mode, and then rotates in all directions with the sensor, under the restriction of the switch. |
  | range: ALL_ORIENTATIONS + preferred: LANDSCAPE | USER_ROTATION_LANDSCAPE | Temporarily switches to landscape mode, and then rotates in all directions with the sensor, under the restriction of the switch. |
  | range: ALL_ORIENTATIONS + preferred: PORTRAIT_INVERTED | USER_ROTATION_PORTRAIT_INVERTED | Temporarily switches to the reverse portrait mode during the call, and then rotates in all directions following the sensor. |
  | range: ALL_ORIENTATIONS + preferred: LANDSCAPE_INVERTED | USER_ROTATION_LANDSCAPE_INVERTED | Temporarily switches to the reverse landscape mode during the call, and then rotates in all directions based on the sensor. |
  Application scenarios:
  - Long video details page/Photo gallery app: autoRotate(AutoRotationRange.ALL_ORIENTATIONS), free rotation in all directions.
  - Portrait games (also support reverse portrait mode): autoRotate(AutoRotationRange.PORTRAIT_ONLY), only vertical rotation.
3. followDesktop (Following the orientation of the home screen)
  The rotation behavior is completely delegated to the system desktop. The orientation of the app window automatically changes with the desktop orientation.
  | Configuration | Mapped to window.Orientation |
  | --- | --- |
  | followDesktop | FOLLOW_DESKTOP |
  Application scenarios:
  - Application home page, which requires differentiated rotation behavior on different devices.
  - Common pages that are mainly in portrait mode, such as social networking, shopping, and reading, but allow rotation on large-screen devices.
  - Scenarios where you want to configure the rotation policy for all devices in automatic adaptation mode at once.

The core static method **resolveResponsive** of **OrientationStrategy** is as follows:

```
export class OrientationStrategy {
  // ...

  private static resolveUserRotation(preferred?: OrientationType): window.Orientation {
    if (!preferred || preferred === OrientationType.UNSPECIFIED) {
      return window.Orientation.AUTO_ROTATION_UNSPECIFIED;
    }
    switch (preferred) {
      case OrientationType.PORTRAIT:
        return window.Orientation.USER_ROTATION_PORTRAIT;
      case OrientationType.LANDSCAPE:
        return window.Orientation.USER_ROTATION_LANDSCAPE;
      case OrientationType.PORTRAIT_INVERTED:
        return window.Orientation.USER_ROTATION_PORTRAIT_INVERTED;
      case OrientationType.LANDSCAPE_INVERTED:
        return window.Orientation.USER_ROTATION_LANDSCAPE_INVERTED;
      default:
        return window.Orientation.AUTO_ROTATION_UNSPECIFIED;
    }
  }

  static resolve(config: OrientationConfig): window.Orientation {
    switch (config.mode) {
      case 'followDesktop':
        return OrientationStrategy.followDesktop();
      case 'fixed':
        return OrientationStrategy.fixed(config.orientation);
      case 'autoRotate':
        return OrientationStrategy.autoRotate(config.range, config.preferred);
      default:
        return window.Orientation.AUTO_ROTATION_UNSPECIFIED;
    }
  }

  static resolveResponsive(
    context: Object | undefined,
    responsiveValue: ResponsiveValue<OrientationConfig>
  ): window.Orientation {
    const config: OrientationConfig | undefined =
      ResponsiveValueResolver.getValue<OrientationConfig>(context, responsiveValue);
    if (!config) {
      return window.Orientation.UNSPECIFIED;
    }
    return OrientationStrategy.resolve(config);
  }
}
```

#### Using the Tool Module

The previous three chapters describe the overall architecture of the module, the responsive rule engine, and window policy control. This chapter ties these three parts together to demonstrate the complete development process, from adding dependencies and initializing the context to implementing the app window rotation policy on the page.

**Add dependencies.**

Add the dependency on multidevicelibrary to the oh-package.json5 file of the module.

```
{
  "name": "default",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "",
  "author": "",
  "license": "",
  "dependencies": {
    "base": "file:../../commons/base",
    "multidevicelibrary": "file:../../commons/multidevicelibrary",
    "home": "file:../../features/home",
    "portrait": "file:../../features/portrait",
    "landscape": "file:../../features/landscape",
    "photos": "file:../../features/photos",
    "stock": "file:../../features/stock",
    "longvideo": "file:../../features/longvideo",
    "shortvideo": "file:../../features/shortvideo",
    "hovervideo": "file:../../features/hovervideo"
  }
}
```

**Define the responsive context**

Before using the tool module, you need to define the device context class to carry the device status during runtime. This class is used as the condition matching data source of the rule engine. The fields of the ResponsiveContext class can be flexibly added or deleted based on service requirements.

```
// Developer-defined context for scene orientation resolution.
// Maintained by EntryAbility and passed to OrientationController as Object.
// The library's resolver accesses fields generically via Record<string, ConditionValue>.
@Observed
export class ResponsiveContext {
  public displayLongEdgeVp: number;
  public displayShortEdgeVp: number;
  public displayLongShortRatio: number;
  public widthBreakpoint: WidthBreakpoint;
  public heightBreakpoint: HeightBreakpoint;

  constructor(
    displayLongEdgeVp: number = 0,
    displayShortEdgeVp: number = 0,
    displayLongShortRatio: number = 1,
    widthBreakpoint: WidthBreakpoint = WidthBreakpoint.WIDTH_SM,
    heightBreakpoint: HeightBreakpoint = HeightBreakpoint.HEIGHT_SM
  ) {
    this.displayLongEdgeVp = displayLongEdgeVp;
    this.displayShortEdgeVp = displayShortEdgeVp;
    this.displayLongShortRatio = displayLongShortRatio;
    this.widthBreakpoint = widthBreakpoint;
    this.heightBreakpoint = heightBreakpoint;
  }
}
```

**Stored in the AppStorage for the service page to use.**

The core objective of the initialization process is to store the ResponsiveContext in AppStorage so that all service pages can obtain the context instance through a unified key and call ResponsiveValueResolver.getValue(). Specifically, perform the following steps in **EntryAbility.onWindowStageCreate()**:

```
export default class EntryAbility extends UIAbility {
  // ...
  private responsiveContext?: ResponsiveContext;
  // ...
  onWindowStageCreate(windowStage: window.WindowStage): void {
    // ...

    windowStage.loadContent('pages/Index', (err) => {
      if (err.code) {
        Logger.error(`Failed to load the content. Cause: ${JSON.stringify(err)}`);
        return;
      }
      Logger.info('Succeeded in loading the content.');

      windowStage.getMainWindow().then((data: window.Window) => {
        try {
          this.uiContext = data.getUIContext();
        } catch (err) {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`);
        }

        const abilityRegi: AbilityRegister = new AbilityRegister(data);
        AppStorage.setOrCreate('multidevicelibrary.abilities', abilityRegi.registerContext('defaults'));

        // Maintain the ResponsiveContext for scene orientation resolution and store it in AppStorage.
        this.responsiveContext = new ResponsiveContext();
        this.updateResponsiveContext();
        AppStorage.setOrCreate('multidevicelibrary.context', this.responsiveContext);

        // ...
      }).catch((err: BusinessError) => {
        Logger.error(`Error occured, error code: ${err.code}, error message: ${err.message}`);
      });
    });
  }

  // ...
}
```

**Listen for device status changes and screen attribute changes**:

The device status (screen size, folded state, and resolution) may change during running. To ensure that the rule engine always evaluates based on the latest device context, you need to register two key listeners in EntryAbility and update the ResponsiveContext in the callback. To ensure that the obtained device status and screen attributes are the final values after the change, you are advised to update the related attribute values after the screen attributes change.

```
export default class EntryAbility extends UIAbility {
  // ...
  onWindowStageCreate(windowStage: window.WindowStage): void {
    // ...

    windowStage.loadContent('pages/Index', (err) => {
      if (err.code) {
        Logger.error(`Failed to load the content. Cause: ${JSON.stringify(err)}`);
        return;
      }
      Logger.info('Succeeded in loading the content.');

      windowStage.getMainWindow().then((data: window.Window) => {
        // ...
        data.on('windowSizeChange', this.onWindowSizeChange);
        this.registerDisplayListener();
      }).catch((err: BusinessError) => {
        Logger.error(`Error occured, error code: ${err.code}, error message: ${err.message}`);
      });
    });
  }

  // ...

  private onWindowSizeChange: (windowSize: window.Size) => void = (windowSize: window.Size) => {
    if (!this.uiContext) {
      Logger.error('[EntryAbility] uiContext is undefined in onWindowSizeChange.');
      return;
    }
    let widthBp: WidthBreakpoint = this.uiContext.getWindowWidthBreakpoint();
    AppStorage.setOrCreate(CommonConstants.WIDTH_BREAK_POINT, widthBp);
    let heightBp: HeightBreakpoint = this.uiContext.getWindowHeightBreakpoint();
    AppStorage.setOrCreate(CommonConstants.HEIGHT_BREAK_POINT, heightBp);
    let windowSizeVp: window.Size = {
      width: this.uiContext.px2vp(windowSize.width),
      height: this.uiContext.px2vp(windowSize.height)
    };
    AppStorage.setOrCreate(CommonConstants.WINDOW_SIZE_VP, windowSizeVp);
    this.updateResponsiveContext();
    this.scene?.recompute();
  }
  // ...
  private registerDisplayListener(): void {
    try {
      display.on('change', () => {
        this.updateResponsiveContext();
        this.scene?.recompute();
      });
    } catch (e) {
      Logger.error(`[EntryAbility] display.on('change') unavailable: ${JSON.stringify(e)}`);
    }
  }
}
```

**updateResponsiveContext()** calculates screen parameters in real time based on **defaultDisplay**.

```
private updateResponsiveContext(): void {
  if (!this.responsiveContext) {
    return;
  }
  try {
    const defaultDisplay: display.Display = display.getDefaultDisplaySync();
    const longEdgePx: number =
      defaultDisplay.width >= defaultDisplay.height ? defaultDisplay.width : defaultDisplay.height;
    const shortEdgePx: number =
      defaultDisplay.width >= defaultDisplay.height ? defaultDisplay.height : defaultDisplay.width;
    const longShortRatio: number = shortEdgePx > 0 ? longEdgePx / shortEdgePx : 1;
    const densityPixels: number = defaultDisplay.densityPixels;
    this.responsiveContext.displayLongEdgeVp = longEdgePx / densityPixels;
    this.responsiveContext.displayShortEdgeVp = shortEdgePx / densityPixels;
    this.responsiveContext.displayLongShortRatio = longShortRatio;
    if (this.uiContext) {
      this.responsiveContext.widthBreakpoint = this.uiContext.getWindowWidthBreakpoint();
      this.responsiveContext.heightBreakpoint = this.uiContext.getWindowHeightBreakpoint();
    }
    AppStorage.setOrCreate(CommonConstants.DISPLAY_SHORT_EDGE_VP, this.responsiveContext.displayShortEdgeVp);
    AppStorage.setOrCreate(CommonConstants.DISPLAY_LONG_SHORT_RATIO, this.responsiveContext.displayLongShortRatio);
  } catch (error) {
    Logger.error(`[EntryAbility] updateResponsiveContext failed: ${JSON.stringify(error)}`);
  }
}
```

**Service page criterion usage**

The tool module used on the service page complies with the unified criterion mode:

```
aboutToAppear() {
  // ...

  const config: ConditionResponsiveValue<OrientationConfig> =
    ResponsiveOrientationConfig.getConfig(PageType.LONG_VIDEO);
  try {
    this.windowObj?.setPreferredOrientation(
      OrientationStrategy.resolveResponsive(globalThis.context, config));
  } catch (err) {
    const error = err as BusinessError;
    Logger.error('VideoDetail', `setPreferredOrientation failed, code: ${error.code}, message: ${error.message}`);
  }
}
```

#### Solution Comparison

For scenarios with a small number of pages, a single type of device, and fixed window policies, it is recommended to use native system APIs for development. For scenarios with a large number of pages, multiple types of devices, and dynamic window policies, the multi-device tool module is preferred to reduce cross-device adaptation costs. The following table compares the native APIs and multi-device tool module. You can select a proper solution based on the application scenario.

| Item | Native API | Multi-Device Tool Module |
| --- | --- | --- |
| How to use | Directly call **window.setPreferredOrientation** (enumerated values). | Declarative configuration and **ResponsiveValueResolver.getValue()** calling |
| Enumeration selection | Manual filtering from all system enumerations | Predefined or customized **OrientationConfig** through **PageType**, eliminating the need to memorize enumeration values. |
| Multi-device adaptation | Manually write if-else statements to determine the device dimensions/aspect ratio/folded state. | Automatic matching by the responsive rules engine |
| Code reuse | Repeatedly writing the **setPreferredOrientation** logic for each page | Preset configurations can be defined once and reused multiple times, while custom configurations can be shared across pages. |
| Maintenance cost | Policy adjustment requires modifying the code of each page one by one. | Configuration constants can be modified in a centralized manner to take effect globally. |

#### Typical Scenarios

Based on the five high-frequency scenarios implemented by the window rotation policy, the window orientation changes of multiple devices can be achieved through the window-level configuration.

#### App Home Page

The app home page usually supports both landscape and portrait modes. However, the landscape mode on bar phones provides poor user experience. Therefore, bar phones always adopt a portrait mode. For other devices (such as tablets, bi-fold phones in unfolded state, and tri-fold phones in M/G state), both portrait and landscape modes are supported. The experience standards are as follows.

| Experience Standard | Portrait Mode Only | Switch-Controlled Free Rotation |
| --- | --- | --- |
| Supported device forms | Bar phone, bi-fold phone in folded state, and tri-fold phone in F state | Bi-fold phone in unfolded state, tri-fold phone in M/G state, and tablet |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/Mkc9TD2CTqS9yPRikIxpIQ/en-us_image_0000002823965645.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=42862228ABB6637EADFC60BD39CC7209D0FB5D23A436BC5B1B2B17B184FD7F04) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/xTAU5n8DTQ6EeNevu20x_A/en-us_image_0000002823965623.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FA65F7C9CF1096510A2A3B0B2D2FD9A11584C74BF381869F59CF2797139C54A) |

For the user behavior and experience on the home page of most apps in the market, the **FOLLOW_DESKTOP** policy is recommended to meet the window rotation policy requirements of apps on different devices. In addition, **FOLLOW_DESKTOP** supports automatic update of the window rotation policy when the folding status of the same device is changed. For example, the tri-fold phone in F state supports only the portrait mode. When the device is switched to the M state, the rotation mode automatically changes to free rotation and is controlled by the rotation switch in the control panel.

First, you need to set the rotation policy when the app starts. For details, see [Configuring the orientation Field in the module.json5 File](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-landscape-and-portrait-development#section1188593118171). For example, to implement multi-development, set this field to **follow_desktop** to meet the different policies for bar phones and tablets. This field is used to solve the problem that the default rotation policies vary according to different devices.

On the page where you need to implement the landscape/portrait mode switching, use the window orientation setting capability provided by the window to change the window orientation to a landscape or portrait state by calling [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9).

Call **getContext** to obtain the corresponding **UIAbilityContext**, obtain the **windowStage** instance through **context**, call **windowStage.getMainWindowSync** to obtain the window instance **win**, and call [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) to set the window orientation.

```
@Component
export struct Home {
  windowObj: window.Window | undefined = undefined;
  // ...

  aboutToAppear(): void {
    this.tabBarsInfo.setTabList(TabBarsInfo);
    try {
      this.windowObj = (this.getUIContext().getHostContext() as common.UIAbilityContext).windowStage.getMainWindowSync()
    } catch (err) {
      Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
    }

    // Use the WindowOrientationHelper tool to directly obtain the rotation strategy enumeration through chained calls.
    this.windowObj?.setPreferredOrientation(WindowOrientationHelper.presets.FOLLOW_DESKTOP)
      .catch((err: BusinessError) => {
        Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
      });
    // ...
  }

  // ...

  build() {
    // ...
  }
}
```

#### Game App

Game apps usually support only the portrait or landscape mode. For example, tile-matching games support only the portrait mode, while MOBA games support only the landscape mode. The experience standards are as follows.

| Experience Standard | Portrait Games Support Only the Portrait Mode | Landscape Games Support Switch-Controlled Landscape Rotation |
| --- | --- | --- |
| Supported device forms | Bar phone, bi-fold phone in folded state, tri-fold phone in F/M/G state, and tablet | Bar phone, bi-fold phone in folded state, tri-fold phone in F/M/G state, and tablet |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/1xQrsW9qRL2sJVJyVUAifw/en-us_image_0000002823965613.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2134763D127A5864447CD68942369C24C4234CFC1D7AA16CFDAA258EBE23EB8F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/VyOqOYTMTWe5Qx8MEMWhmQ/en-us_image_0000002795565594.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=58524621B16533F5D58621368C0D9E43B132EDEBB1CA5DD2AD1A57A889DA9B68) |

For game apps, regardless of whether the game is in portrait or landscape mode, the rotation is fixed or supports rotation in only one direction (for example, portrait or reverse portrait). Such apps do not require switch control within the app. Therefore, you only need to configure the corresponding settings in the **module.json5** configuration file. Generally, the following situations exist:

**Default portrait orientation**

If the app supports only the portrait mode by default, you need to set the **orientation** field to **portrait** in the **module.json5** file. If you want the game to support both portrait and reverse portrait modes, you are advised to set this field to **auto_rotation_portrait_restricted**.

**Default landscape orientation**

For landscape games, it is recommended to use the **auto_rotation_landscape_restricted** policy. The initial window orientation on all devices is landscape or reverse landscape, and the landscape rotation is supported, which is controlled by the rotation switch in the control panel. In addition, when the folding status of a device changes, the landscape or reverse landscape mode is retained.

#### Gallery App

Gallery apps usually support the portrait or landscape mode on all devices. However, the reverse portrait mode on bar phones provides poor user experience. Therefore, for bar phones, the window can only rotate to three orientations: portrait, landscape, and reverse landscape, and the rotation is controlled by the switch. For other devices (such as tablets, bi-fold phones in unfolded state, and tri-fold phones in M/G state), the current window orientation is retained, and free rotation is supported, which is also controlled by the switch. The experience standards are as follows.

| Experience Standard | Switch-Controlled Rotation to Three Orientations (Portrait, Landscape, and Reverse Landscape) | Switch-Controlled Free Rotation |
| --- | --- | --- |
| Supported device forms | Bar phone, bi-fold phone in folded state, and tri-fold phone in F state | Bi-fold phone in unfolded state, tri-fold phone in M/G state, and tablet |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/8u0nPBgBSjSlMqki-U8DgQ/en-us_image_0000002824005635.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=25DF37D2AE2A8E88C1349676ED29E81FD3A8ACA7D07D0BF9948DB13B4390BC9D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/8bf6WQAGRZ6FrAEdBFEpwg/en-us_image_0000002795405644.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EC40946C66FFBC1137696D8BCACA96B9334976634386AAC048BAE3BDA04EFCD) |

For gallery apps, it is recommended to set the **orientation** field to **AUTO_ROTATION_UNSPECIFIED** in the **module.json5** file or through [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) on the page.

#### Individual Stock Details Page & Candlestick Chart Page

The individual stock details page usually supports both landscape and portrait modes. However, the landscape mode on bar phones provides poor user experience. Therefore, bar phones always adopt a portrait mode and do not support rotation. For other devices (such as tablets, bi-fold phones in unfolded state, and tri-fold phones in M/G state), the current window orientation is retained, and free rotation is supported, which is controlled by the rotation switch in the control panel. The experience standards are as follows.

| Experience Standard | Portrait Mode Only | Switch-Controlled Free Rotation |
| --- | --- | --- |
| Supported device forms | Bar phone, bi-fold phone in folded state, and tri-fold phone in F state | Bi-fold phone in unfolded state, tri-fold phone in M/G state, and tablet |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/OVMbxrhARY-0I1EHTSehLw/en-us_image_0000002823965619.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F93D56F230EA427EAFAE01B1D8FBC086C1E754D61EFE694D7EFFF0FF5683ABD9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/0t7tUA8nQ9Ci1kCsMvPCiQ/en-us_image_0000002823965627.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=77BEDA21E6B7CB7F392721C921489386D4DE7FA4B1F7DF0CB65DA7B220C08DF6) |

On the individual stock details page, use the window orientation setting capability provided by the window in the **aboutToAppear** lifecycle. Call [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) to set the window policy to **FOLLOW_DESKTOP**, and restore the window rotation policy of the upper-level page in **aboutToDisappear**.

```
@Component
export struct StockDetail {
  windowObj: window.Window | undefined = undefined;
  // ...

  aboutToAppear(): void {
    try {
      this.windowObj = (this.getUIContext().getHostContext() as common.UIAbilityContext).windowStage.getMainWindowSync()
    } catch (err) {
      Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
    }

    this.windowObj?.setPreferredOrientation(window.Orientation.FOLLOW_DESKTOP)
      .catch((err: BusinessError) => {
        Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
      });
  }

  aboutToDisappear() {
    this.windowObj?.setPreferredOrientation(window.Orientation.UNSPECIFIED)
      .catch((err: BusinessError) => {
        Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
      });
  }

  build() {
    // ...
  }
}
```

The candlestick chart page is usually displayed only in landscape mode and supports landscape rotation, which is controlled by the rotation switch in the control panel. The experience standards are as follows.

| Experience Standard | Switch-Controlled Landscape Rotation |
| --- | --- |
| Supported device forms | Bar phone, bi-fold phone in folded state, tri-fold phone in F/M/G state, and tablet |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/PTVddcLsQX2r2vEy_PAwaA/en-us_image_0000002795405618.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=87955D697B5E1FA0081B717F1188214BEAF0E61362B190A11FFC09AC4C205DCA) |

**Sample code**

On the candlestick chart page, call **window.setPreferredOrientation()** in the **aboutToAppear()** and **aboutToDisappear()** lifecycles. Set the window rotation policy to **AUTO_ROTATION_LANDSCAPE_RESTRICTED** when the page is displayed, and restore the window rotation policy to **FOLLOW_DESKTOP** when the page is returned.

```
aboutToAppear(): void {
  try {
    this.windowObj = (this.getUIContext().getHostContext() as common.UIAbilityContext).windowStage.getMainWindowSync()
  } catch (err) {
    Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
  }

  this.windowObj?.setPreferredOrientation(WindowOrientationHelper.autoRotate("LANDSCAPE_ONLY"))
    .catch((err: BusinessError) => {
      Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
    });
}

aboutToDisappear(): void {
  this.windowObj?.setPreferredOrientation(WindowOrientationHelper.followDesktop())
    .catch((err: BusinessError) => {
      Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
    });
}
```

#### Video Details Page & Full-Screen Playback Page

The video details page usually supports both landscape and portrait modes. However, the reverse portrait mode on bar phones provides poor user experience. Therefore, for bar phones, the window can only rotate to three orientations: portrait, landscape, and reverse landscape. In landscape mode, the full-screen playback page is automatically displayed, and in portrait mode, the video details page is automatically displayed. For other devices (such as tablets, bi-fold phones in unfolded state, and tri-fold phones in M/G state), the current window orientation is retained, and free rotation is supported, which is controlled by the switch. The experience standards are as follows.

| Experience Standard | Switch-Controlled Rotation to Three Orientations (Portrait, Landscape, and Reverse Landscape) | Switch-Controlled Free Rotation |
| --- | --- | --- |
| Supported device forms | Bar phone, bi-fold phone in folded state, and tri-fold phone in F state | Bi-fold phone in unfolded state, tri-fold phone in M/G state, and tablet |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/TGKM2XdiRJeLJJEJ_hxOTg/en-us_image_0000002824005595.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=11C23E0D191E9A391EC12A91D21047A9915F74F61FD1665D57B227BECC488E57) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/satXll3EQvmzCFUukdwKHA/en-us_image_0000002795405616.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C619D01307B47F9814AF104A909717D4088B5B80B423DA6634E6C7C0E8D6C212) |

The full-screen playback page is displayed only in landscape mode and supports landscape rotation, which is controlled by the rotation switch in the control panel. On a bar phone, when a user taps the full-screen button to enter the full-screen playback page, the window can only rotate to landscape or reverse landscape mode. If the rotation switch is enabled, when the user enters the full-screen playback page in landscape or reverse landscape mode, the window can rotate to portrait, landscape, or reverse landscape mode. When the window rotates to portrait mode, the video details page is displayed. On a bi-fold phone in unfolded state (close to a square), the window can freely rotate to four orientations and the rotation is controlled by the switch. The experience standards are as follows.

| Experience Standard | Switch-Controlled Landscape Rotation | Switch-Controlled Free Rotation | Switch-Controlled Landscape Rotation |
| --- | --- | --- | --- |
| Supported device forms | Bar phone | Bi-fold phone in unfolded state and tri-fold phone in M state | Tri-fold phone in G state and tablet |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/LJQp0ZTkRsKbc-7otzhOiQ/en-us_image_0000002795405632.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=36369C5A0C92FCDE3001714198F50083B325201C812984694F9E660063B263D8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/uk4m0jXmT4eql1Jr5-4aRw/en-us_image_0000002795565560.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7A068D243478B8D0677269D240D22165996CCDAFE290C91C02F5D2CFA42FDA0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/wNrOVcEKSTGKn6YBd2MyZQ/en-us_image_0000002823965633.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=473E8AA2E5EB5835386CC9E17B381F4598CC695923F62B042022F22B0EA23F2D) |

For video apps, if a video is played in landscape mode, but content on the home page can be displayed only in portrait mode, you need to use [setPreferredOrientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) to change the window orientation to landscape or portrait when a corresponding page is accessed. For details about the default rotation policy of an app and how to call the [setPreferredOrientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) method to set the window orientation, see the sample code on the home page.

Take video playback as an example. The orientation can be controlled not only by the system, but also by the user, who can manually set the landscape mode when rotation lock switch is enabled. Note that the following requirements must be met:

1. The app rotates with the sensor.
2. The app is controlled by the rotation lock switch in the control panel.
3. Users can temporarily set the window orientation when using the app, for example, tapping the full-screen button to switch the orientation.

To achieve the preceding effect, you can set the enumeration type through the **orientation** attribute for the window to implement the rotation function. To support temporary orientation setting, when a user taps the full-screen button, the landscape/portrait mode switching needs to be manually triggered. If the rotation lock is disabled, the window should rotate with the sensor. Therefore, it is recommended that the **AUTO_ROTATION_UNSPECIFIED** policy be used on the video details page, and the **AUTO_ROTATION_LANDSCAPE_RESTRICTED** policy be used on the full-screen playback page of the tri-fold phone in unfolded state and the tablet. **AUTO_ROTATION_LANDSCAPE_RESTRICTED** allows for temporary rotation and enables the window to rotate with the sensor.

On the video details page, set the window orientation to **AUTO_ROTATION_UNSPECIFIED**.

```
@Component
export struct VideoDetail {
  windowObj: window.Window | undefined = undefined;
  // ...

  aboutToAppear() {
    try {
      this.windowObj = (this.getUIContext().getHostContext() as common.UIAbilityContext).windowStage.getMainWindowSync()
    } catch (err) {
      Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
    }

    // ...

    // Dynamically select an appropriate rotation strategy through a selector.
    this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
      mode: 'autoRotate',
      range: 'ALL_ORIENTATIONS',
      preferred: 'UNSPECIFIED'
    }))
      .catch((err: BusinessError) => {
        Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
      });
  }

  // ...

  build() {
    // ...
  }

}
```

Add **on('windowSizeChange', callback)** (method of listening for window size changes) to the **aboutToAppear()** lifecycle. When the window size changes, determine the current device's orientation based on the window breakpoints, and switch to the full-screen state or update the window rotation policy.

Listen for the full-screen playback state on the video details page. When a user taps the full-screen playback button, determine the current device's orientation in the callback method **onFullScreenChange()**, update the window rotation policy, and restore the window rotation policy of the video details page when the user returns to the page.

```
@Component
export struct VideoDetail {
  windowObj: window.Window | undefined = undefined;
  @StorageLink('isFullScreen') @Watch('onFullScreenChange') isFullScreen: boolean = false;
  // ...

  aboutToAppear() {
    // ...
    this.windowObj?.on('windowSizeChange', this.onWindowSizeChange);

    // ...
  }

  onFullScreenChange(): void {
    if (this.isFullScreen) {
      if (this.isClick) {
        if (this.widthBp === WidthBreakpoint.WIDTH_SM || this.widthBp === WidthBreakpoint.WIDTH_LG ||
          this.heightBp === HeightBreakpoint.HEIGHT_LG) {
          // Dynamically select an appropriate rotation strategy through a selector.
          this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
            mode: 'autoRotate',
            range: 'LANDSCAPE_ONLY'
          }))
            .catch((err: BusinessError) => {
              Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
            });
        }
      }
    } else {
      // Dynamically select an appropriate rotation strategy through a selector.
      this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
        mode: 'autoRotate',
        range: 'ALL_ORIENTATIONS',
        preferred: 'UNSPECIFIED'
      }))
        .catch((err: BusinessError) => {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
        });
    }
  }

  private onWindowSizeChange: (windowSize: window.Size) => void = () => {
    if (this.isClick) {
      return;
    }
    if (this.widthBp === WidthBreakpoint.WIDTH_SM) {
      this.isFullScreen = false
      // Dynamically select an appropriate rotation strategy through a selector.
      this.windowObj?.setPreferredOrientation(WindowOrientationHelper.select({
        mode: 'autoRotate',
        range: 'ALL_ORIENTATIONS',
        preferred: 'UNSPECIFIED'
      }))
        .catch((err: BusinessError) => {
          Logger.error(`Invoke set preferred orientation failed, code is ${err.code}, message is ${err.message}`)
        });
    }

    if (this.widthBp === WidthBreakpoint.WIDTH_MD && this.heightBp === HeightBreakpoint.HEIGHT_SM) {
      this.isFullScreen = true;
    }
  };

  // ...

  build() {
    // ...
  }

}
```

#### FAQs

#### What is the difference between display and window?

- A display (@ohos.display (Display)) refers to a physical or logical display device, serving as the overall area for content display. For example:
  - Physical displays: hardware devices such as monitors, phone screens, and projectors
  - Logical displays: virtual multi-screen environment such as extended desktop
- A window is an interactive graphical UI area running on a screen and belongs to the software layer. For example:
  - Application program windows (such as the browser and folder windows)
  - Subwindows such as dialog boxes and toolbars

#### What is the definition of display.rotation?

The **rotation** attribute of [Display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display) indicates the clockwise rotation angle of the display device. It is applicable to scenarios closely related to hardware device angles, such as compensating for camera preview angles.

**rotation** has four values, corresponding to the four orientations shown in the following figure (with a bar phone as an example). If more precise angle information is required, the device's sensor should be utilized.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/j-vw5uebREWhfvuoGxpzbw/en-us_image_0000002795405658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=162CA6D794B60ED68659C50EB2875A810504EC08DA1ADA196128AD678491786A)

| Value | Description |
| --- | --- |
| 0 | The clockwise rotation angle of the display device's screen is 0°. |
| 1 | The clockwise rotation angle of the display device's screen is 90°. |
| 2 | The clockwise rotation angle of the display device's screen is 180°. |
| 3 | The clockwise rotation angle of the display device's screen is 270°. |

#### What is the difference between display.Orientation and window.Orientation?

- display.Orientation indicates the current screen orientation, which can only be obtained but cannot be set. It objectively reflects the current display status of the screen.
- window.Orientation indicates the window rotation policy that you can set. The system rotates the window based on the preset policy.

To control the display orientation of an app, you should set **window.Orientation**. For details, see [Understanding Window Rotation Policies](#section7778165616124).

#### What is the relationship between display.Orientation and display.rotation?

**display.Orientation** indicates the current orientation of the screen, and **display.rotation** indicates the physical rotation angle of the screen relative to the natural orientation. Both **display.Orientation** and **display.rotation** are read-only attributes used to describe the current rotation status of the screen. However, they have different definition logic and do not have a fixed mapping relationship in various device forms. Therefore, they cannot be replaced with each other during development. If the APIs are used together, compatibility issues are likely to occur in adaptation scenarios of multi-form devices such as foldables. Take a tri-fold device as an example. When the value of **display.rotation** is **0**, the display orientation may be either portrait or reverse landscape.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/4QM_1wwrQ0y0DHTzeTZkUQ/en-us_image_0000002824005597.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF25A91D0CB938EB1A32EF3D93B7055F96EF5555D809711F6C029C625C0E9196)

#### How do I handle the delay in window obtaining using window.getLastWindow?

1. The getLastWindow method needs to search and obtain the instance first, which may cause performance loss. As a result, the status bar may not be switched when the landscape or portrait mode has been switched.
2. Use windowStage.getMainWindowSync to obtain the window instance.

```
onWindowStageCreate(windowStage: window.WindowStage): void {
  // ...
  try {
    this.windowUtil = new WindowUtil(windowStage.getMainWindowSync());
  } catch (error) {
    let err = error as BusinessError;
    hilog.error(0x0000, 'TestLog', `Failed to get main window. Code: ${err.code}, message: ${err.message}`);
  }
  AppStorage.setOrCreate('windowUtil', this.windowUtil);

  windowStage.loadContent('pages/Index', (err) => {
    // ...
    this.windowUtil!.setUIContext();
    this.windowUtil!.setImmersiveType(ImmersiveType.IMMERSIVE);
    this.windowUtil!.updateWindowInfo();
  });
}
```

#### When I enter the task center in portrait mode and then launch a landscape-oriented app, the display information retrieved in onPageShow fails to meet expectations. What should I do?

Currently, the **display** API rules are not clear. You are advised to use the **getWindowProperties()** API of the window.

#### How do I obtain the screen width, height, resolution, and orientation information?

Import the **Display** module, and then call [display.getDefaultDisplaySync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetdefaultdisplaysync9) to obtain the default display object, which contains the screen width, height, resolution, and orientation information.

#### How do I view the current window rotation policy of an app through logs?

During the joint development of multiple modules and teams, the setting of the window rotation policy may cause unexpected window rotation issues. You need to check whether an unexpected window rotation policy is set by querying logs. The query method is as follows:

1. Connect and push the package to the current device.
2. Open the Log page, select the current connected device, No filters, the current debugging app, and Debug or Info in sequence from the filter boxes, and enter SetRequestedOrientation in the keyword text box.
3. After performing operations on the page, view the system logs and find the log line containing the app package name. In the log, lastReqOrientation indicates the last window rotation policy of the app, and target indicates the target window rotation policy. For details about the numbers, see the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/MKDlwBenRZe2RZUYBJtC8Q/en-us_image_0000002823965637.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED6FFC323216A0286DD35C2628F519504F82FE9C14138994A31516BA8914F316)

Window orientation in logs

| window.orientation | target |
| --- | --- |
| UNSPECIFIED | 0 |
| PORTRAIT | 1 |
| LANDSCAPE | 2 |
| PORTRAIT_INVERTED | 3 |
| LANDSCAPE_INVERTED | 4 |
| AUTO_ROTATION | 5 |
| AUTO_ROTATION_PORTRAIT | 6 |
| AUTO_ROTATION_LANDSCAPE | 7 |
| AUTO_ROTATION_RESTRICTED | 8 |
| AUTO_ROTATION_PORTRAIT_RESTRICTED | 9 |
| AUTO_ROTATION_LANDSCAPE_RESTRICTED | 10 |
| LOCKED | 11 |
| FOLLOW_RECENT | 12 |
| AUTO_ROTATION_UNSPECIFIED | 13 |
| USER_ROTATION_PORTRAIT | 14 |
| USER_ROTATION_LANDSCAPE | 15 |
| USER_ROTATION_PORTRAIT_INVERTED | 16 |
| USER_ROTATION_LANDSCAPE_INVERTED | 17 |
| FOLLOW_DESKTOP | 18 |

#### Sample Code

- Window Orientation

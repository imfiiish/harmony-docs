---
title: "Popup Window Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dialog-overview
fileName: arkts-dialog-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Popup Windows"
updated: "2026-12-02 11:50:11"
---
# Popup Window Overview

A popup window is a UI element that automatically appears when an application is launched or when a user performs a specific action. It is designed to present important information or actions that require the user's attention within a short timeframe.

In the ArkUI component tree, regular overlays, popup windows, modals, and ordered overlays are all mounted under the root node Popup windows, modals, and ordered overlays are displayed in layers based on their assigned z-order values, appearing above all regular overlays. The figure below illustrates the structure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/VqZx73r-Si67rHK_-jK9Ug/en-us_image_0000002828549129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=74A55FC223353DEAED0621BB43D533E57D40E6D97D16D7C23E5658256B8ECBAC)

For a multi-page app, the basic tree structure is as follows. The [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-router) APIs are used for navigation between multiple pages. Pages composed of [NavBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbar12) and [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination) can be navigated through the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) APIs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/2zoTr0cqTMCSYhNV0cuseQ/en-us_image_0000002828669055.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=9ECFD9F02154324CAEA029354BCFC48A228E508B2AD35B9C44DF3BF08F3A9E84)

When used together with routing and navigation, components created using [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-base-dialog-overview), [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-popup-overview), [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-menu-overview), [OverlayManager](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-overlaymanager), [Toast](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-toast), [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sheet-page), or [bindContentCover](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-contentcover-page) can appear in the following display modes:

- The dialog box is displayed at the topmost layer of the application window, above all pages in the main window (default behavior).
  As shown below, when a dialog box is displayed, it sits above both **Page** pages and **Navigation** pages. If the dialog box is not closed, it will remain visible during page switching, and the new routing or navigation page will not overlay it.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/wHsLZepCRyapUS4M3zpVOg/en-us_image_0000002800269172.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEE1A8FC08A347E362CAA12268F60035EE5961A4E487DB6909262E3EF8D9A5BE)
  If a dialog box component (such as **Popup** or **Menu**) is bound to a component that is no longer displayed after a page jump, the system will automatically close that dialog box. However, because the dialog box's visibility is also controlled by developer-set parameters (such as the **show** parameter of [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-popup-overview)), the dialog box may still appear overlaying the next page.
- The dialog box is displayed within the current page, below the next page.
  To restrict a dialog box to a single page (ensuring the dialog box is covered by the new page during routing/navigation-based page switching, and reappears normally when the user returns to the original page), the component hierarchy should be structured as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/oHBZdobOTqaY6C6EUJ2GIA/en-us_image_0000002800109234.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=7534112513BC9F59BF562E414E9BDB1FF267EBDAEFCCB43560C5F69443B5272B)
  Page-level dialog box capabilities must be used in conjunction with the page-level support feature of the dialog box component. Currently, [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-base-dialog-overview) and [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sheet-page) support page-level behavior.
- The dialog box is displayed in an independent window, which is above the application window.
  On PC and 2-in-1 devices, you often expect a dialog box to display outside the app window, which requires the sub-window capability. For example, for a custom dialog box, you can use the showInSubWindow attribute in [CustomDialogControllerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontrolleroptions) to control whether to use the sub-window feature. The following figure shows the effect of a dialog box displayed based on a sub-window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/zv8qMbzeQoyt5ZlamLnN0w/en-us_image_0000002828549131.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=D099D7FA8FDEA8148539B4DE50E0126D2B943DE38FD5BFBC019B67C24AF215DD)
  In this case, the dialog box's display order is managed by the window stack manager, placing it above the current application window but below system windows (for example, system input methods and system dialog boxes).

#### Types of Popup Windows

Popup windows can be categorized based on the level of user interaction required. There are two main types: modal and non-modal popup windows. The key difference between them lies in whether the user must interact with the popup window.

- Modal popup window: This type of popup window is a strong interaction element. It interrupts the user's current task and requires a response before the user can proceed with other actions. It is typically used when important information needs to be conveyed to the user.
- Non-modal popup window: This is a weaker form of interaction and does not interfere with the user's current tasks. The user is not required to respond to the popup window, which usually has a time limit and disappears automatically after a set period. This type is generally used only to inform users of certain information.

A modal popup window can be converted to a non-modal one through specific attributes. For example, setting the **isModal** attribute of [AlertDialogParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#alertdialogparam) to false makes it non-modal. For other popup windows, see the API descriptions.

Do not call the dialog display API when the application is not in the foreground.

A system dialog is displayed by the system and, for security reasons, does not support custom styles.

When a system dialog is displayed, calling the display API of a non-system dialog (for example, [openCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#promptactionopencustomdialogdeprecated) of [promptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction) or [open](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#open) of [CustomDialogController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontroller)) is prohibited, and such a dialog will not be displayed.

#### Use Cases

Choose the appropriate component based on your specific requirements.

| Popup Window Name | Use Case |
| --- | --- |
| [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-base-dialog-overview) | Use this popup window when you need to display information or actions that require the user's attention, such as when exiting the application for the second time. |
| [Menu (Menu/openMenu)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-menu-overview) | Use this popup window to bind actions to specified components, such as displaying operation options when an icon is long-pressed. |
| [Popup (Popup/openPopup)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-popup-overview) | Use this popup window to display a hint for a specific component, for example, a tooltip when a question mark is clicked. |
| [Modal page (bindContentCover/bindSheet)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-modal-overview) | Choose this popup window when a new page needs to overlay the old one without making the old page disappear, such as viewing a large image by clicking a thumbnail. |
| [Toast](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-toast) | Use this popup window to provide simple feedback on the user's current action in a small window, like displaying a message that a file has been saved successfully. |
| [Overlay (OverlayManager)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-overlaymanager) | Use this popup window when you need to customize the content, behavior, and style, and want to display a floating layer on top of the page, such as a music or voice playback floating bubble. |

The preceding table lists the use scenarios of various dialogs. During actual development, when using custom dialog capabilities, you also need to consider interaction features such as swipe interception, click-outside-to-dismiss, custom animations, dialog retention after page switching, and keyboard avoidance. Different dialog solutions vary in their support for these features. You are advised to read [Custom Dialog Selection and Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/custom-dialog-select-develop), which compares the capabilities of the **openBindSheet**, **openCustomDialog**, and **getOverlayManager** dialogs under **UIContext** with those of **Navigation.Dialog** (see [Capability Differences](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/custom-dialog-select-develop#capability-support)) and provides implementation solutions for common scenarios such as privacy dialogs and progress dialogs, helping you select and develop dialogs.

#### Specifications Constraints

- When multiple popup window components are displayed in sequence, the layer of the later displayed component is higher than that of the earlier one, and they exit in the reverse order of their display.
- On mobile devices, a popup window in subwindow mode cannot exceed the main window. On a 2-in-1 device, a modal popup window may need to be displayed beyond the main window. In this case, you can set **showInSubWindow** to **true** to achieve this effect. The following figure shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/-64Q4AKhRB-oexyDyp2c0w/en-us_image_0000002828669057.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=F622DC8FF28ACC75D95114C761E9116F0BF286680DF77D1BE7C546C817495191)

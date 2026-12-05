---
title: "navigation_router.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-navigation-router-h
fileName: capi-navigation-router-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:58:51"
---
# navigation_router.h

#### Overview

Defines the enumerations related to the **Navigation** and **Router** components.

**File to include:** <arkui/node_attributes/navigation_router.h>

**Library:** libace_ndk.z.so

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Since:** 12

**Related module:** [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Sample:** [NDKNavigation](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NDKNavigation)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_NavDestinationState](#arkui_navdestinationstate) | ArkUI_NavDestinationState | Enumerates the states of the **NavDestination** component. |
| [ArkUI_RouterPageState](#arkui_routerpagestate) | ArkUI_RouterPageState | Enumerates the states of the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) component (route page). |

#### Enumeration Description

#### ArkUI_NavDestinationState

```
enum ArkUI_NavDestinationState
```

**Description**

Enumerates the states of the **NavDestination** component.

**Since:** 12

| Value | Description |
| --- | --- |
| ARKUI_NAV_DESTINATION_STATE_ON_SHOW = 0 | The **NavDestination** component is displayed. |
| ARKUI_NAV_DESTINATION_STATE_ON_HIDE = 1 | The **NavDestination** component is hidden. |
| ARKUI_NAV_DESTINATION_STATE_ON_APPEAR = 2 | The **NavDestination** component is mounted to the component tree. |
| ARKUI_NAV_DESTINATION_STATE_ON_DISAPPEAR = 3 | The **NavDestination** component is unmounted from the component tree. |
| ARKUI_NAV_DESTINATION_STATE_ON_WILL_SHOW = 4 | The **NavDestination** is about to be displayed. |
| ARKUI_NAV_DESTINATION_STATE_ON_WILL_HIDE = 5 | The **NavDestination** is about to be hidden. |
| ARKUI_NAV_DESTINATION_STATE_ON_WILL_APPEAR = 6 | The **NavDestination** is about to be mounted to the component tree. |
| ARKUI_NAV_DESTINATION_STATE_ON_WILL_DISAPPEAR = 7 | The **NavDestination** component is about to be unmounted from the component tree. |
| ARKUI_NAV_DESTINATION_STATE_ON_BACK_PRESS = 100 | The **NavDestination** component receives a back operation. |

#### ArkUI_RouterPageState

```
enum ArkUI_RouterPageState
```

**Description**

Enumerates the states of the [Router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) component (route page).

**Since:** 12

| Value | Description |
| --- | --- |
| ARKUI_ROUTER_PAGE_STATE_ABOUT_TO_APPEAR = 0 | The page is about to appear. |
| ARKUI_ROUTER_PAGE_STATE_ABOUT_TO_DISAPPEAR = 1 | The page is about to disappear. |
| ARKUI_ROUTER_PAGE_STATE_ON_SHOW = 2 | The page is displayed. |
| ARKUI_ROUTER_PAGE_STATE_ON_HIDE = 3 | The page is hidden. |
| ARKUI_ROUTER_PAGE_STATE_ON_BACK_PRESS = 4 | The page receives a back operation. |

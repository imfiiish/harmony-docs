---
title: "Class (FullScreenExitHandler)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-fullscreenexithandler
fileName: arkts-basic-components-web-fullscreenexithandler
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:58:13"
---
# Class (FullScreenExitHandler)

FullScreenExitHandler is a full-screen exit handler class provided by the Web component, used to respond to the event of a web page exiting full-screen mode. This class notifies developers through the exitFullScreen method that the Web component has exited the full-screen state, helping developers handle full-screen state changes in a timely manner, adjust the application UI layout, or execute corresponding logic. For sample code, see [onFullScreenEnter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onfullscreenenter9).

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 9.
- The sample effect is subject to the actual device.

#### constructor9+

constructor()

Constructs a **FullScreenExitHandler** API.

**System capability**: SystemCapability.Web.Webview.Core

#### exitFullScreen9+

exitFullScreen(): void

Exits full screen mode.

**System capability**: SystemCapability.Web.Webview.Core

---
title: "Module Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window
fileName: arkts-apis-window
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > Window Management > @ohos.window (Window)"
updated: "2026-12-02 11:59:15"
---
# Module Description

The module provides basic window management capabilities, such as creating and destroying the current window, setting properties for the current window, and managing and scheduling windows.

This module provides the following common window-related functionalities:

- Window: window instance, which is the basic unit managed by the window manager.
- WindowStage: window manager that manages windows.

- The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- For the system capability SystemCapability.Window.SessionManager, use [canIUse()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-syscap#caniuse) to check whether the device supports this system capability and the corresponding APIs.

#### Modules to Import

```
import { window } from '@kit.ArkUI';
```

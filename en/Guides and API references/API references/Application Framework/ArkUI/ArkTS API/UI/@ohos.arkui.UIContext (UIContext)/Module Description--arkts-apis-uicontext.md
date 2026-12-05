---
title: "Module Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext
fileName: arkts-apis-uicontext
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 11:59:13"
---
# Module Description

In the stage model, WindowStage or Window can load pages and create UI instances through the [loadContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#loadcontent9) API, and then render the page content to the associated windows. Therefore, a UI instance is bound to a window on a one-to-one basis. Global UI APIs associated with a specific UI instance execution context trace the UI context through the call chain when called. If such APIs are called in a non-UI page or in an asynchronous callback not bound to the current UI context, the UI context may not be traceable, causing the API to fail. This module provides UIContext and the capabilities of the objects associated with UIContext to obtain and operate the context of a specified UI instance, such as displaying dialog boxes, performing page routing, querying component information, querying media, and performing focus control and drag control. It also allows you to execute tasks within a specified UIContext scope via [runScopedTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#runscopedtask), preventing API failures caused by unclear UI context.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- You can preview how this component looks on a real device, but not in DevEco Studio Previewer.

#### Modules to Import

```
import {
  AtomicServiceBar, ComponentUtils, ContextMenuController, CursorController, DragController, Font, KeyboardAvoidMode, MediaQuery, OverlayManager,
  PromptAction, Router, UIContext, ResolvedUIContext, UIInspector, UIObserver, PageInfo, SwiperDynamicSyncScene, SwiperDynamicSyncSceneType, MeasureUtils, FrameCallback,
  OverlayManagerOptions, TargetInfo, MarqueeDynamicSyncScene, MarqueeDynamicSyncSceneType, Magnifier
} from '@kit.ArkUI';
```

**System capability**: SystemCapability.ArkUI.ArkUI.Full

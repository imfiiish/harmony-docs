---
title: "deferredLink (Deferred Link Capability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/applinking-deferredlink-api
fileName: applinking-deferredlink-api
lang: en
section: "Guides and API references > API references > Application Services > App Linking Kit > ArkTS APIs"
updated: "2026-12-02 11:54:48"
---
# deferredLink (Deferred Link Capability)

This module provides the deferred link capability of App Linking Kit. This capability enables the system to save an app link tapped by a user for 10 minutes. After the user downloads, installs, and opens the app, they can still access the link information.

**Since:** 5.0.3(15)

#### Modules to Import

```
import { deferredLink } from '@kit.AppLinkingKit';
```

#### popDeferredLink

popDeferredLink(): Promise<string>

Obtains the information of an app link tapped by users previously from the system cache when the app is opened for the first time. The link can be obtained only once. After it is obtained, the system deletes the link from the cache. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.BundleManager.AppLinking.DeferredLink

**Since:** 5.0.3(15)

**Returns**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return a deferred link. |

**Example:**

```
import { deferredLink } from '@kit.AppLinkingKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

// When the app is opened for the first time, obtain the app link tapped previously by the user.
deferredLink.popDeferredLink().then((link: string) => {
  hilog.info(0x0000, 'testTag', `Succeeded in getting deferred link, result: ${link}`);
  // If the link is successfully obtained, it can redirect to the details page based on the service logic that you define.
  if (link) {
    // Configure the service logic for redirecting the link to the details page.
  }
}).catch(() => {
  // Unknown error.
  hilog.error(0x0000, 'testTag', 'Failed to get deferred link.');
})
```

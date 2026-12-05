---
title: "sceneManager (Ecosystem Query Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-scenemanager
fileName: store-scenemanager
lang: en
section: "Guides and API references > API references > Application Services > AppGallery Kit > ArkTS APIs"
updated: "2026-12-02 11:54:58"
---
# sceneManager (Ecosystem Query Service)

This module allows you to query scene values of your app or atomic service, and obtain information about ad signature verification.

Exceptions need to be captured when an API is called.

**Since:** 4.1.0(11)

#### Modules to Import

```
import { sceneManager } from '@kit.AppGalleryKit';
```

#### sceneManager.getSelfSceneCode

getSelfSceneCode(): string

Obtains the scene value of your app or atomic service.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API is available for atomic services since version 4.1.0(11).

**System capability:** SystemCapability.BundleManager.EcologicalRuleManager.SceneManager

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| string | Scene value of your app or atomic service. |

**Example:**

```
import { sceneManager } from '@kit.AppGalleryKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

try {
  const selfSceneCode: string = sceneManager.getSelfSceneCode();
  hilog.info(0, 'TAG', "Succeeded in getting SelfSceneCode res = " + selfSceneCode);
} catch (err) {
  hilog.error(0, 'TAG', `get self sceneCode failed.code is ${err.code}, message is ${err.message}`);
}
```

#### sceneManager.getAdsVerificationVersion

getAdsVerificationVersion(): number

Obtains the ad signature verification version.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.BundleManager.EcologicalRuleManager.SceneManager

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| number | Ad signature verification version. The return value is **1**. In the advertising scenario, you need to include the following parameters in the **want** parameter: **ohos.market.param.signature**, **ohos.market.param.ad_networkid**, **ohos.market.param.timestamp**, **ohos.market.param.verify_version**, and **ohos.market.param.ad_nonce**. These parameters and the public key will be used for signature verification. |

**Example:**

```
import { sceneManager } from '@kit.AppGalleryKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

try {
  const version: number = sceneManager.getAdsVerificationVersion();
  hilog.info(0, 'TAG', "Succeeded in getting AdsVerificationVersion res = " + version);
} catch (err) {
  hilog.error(0, 'TAG', `get ads verification version failed.code is ${err.code}, message is ${err.message}`);
}
```

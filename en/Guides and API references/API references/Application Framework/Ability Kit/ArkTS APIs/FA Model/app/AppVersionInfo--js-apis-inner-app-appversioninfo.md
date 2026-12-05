---
title: "AppVersionInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-app-appversioninfo
fileName: js-apis-inner-app-appversioninfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > FA Model > app"
updated: "2026-12-02 11:59:12"
---
# AppVersionInfo

The module defines the application version information. You can use [getAppVersionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-app-context#contextgetappversioninfo7) to obtain the version information of the current application.

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the FA model.

#### Modules to Import

```
import featureAbility from '@ohos.ability.featureAbility';
```

#### Attributes

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| appName | string | Yes | No | Application name. |
| versionCode | number | Yes | No | Application version code. |
| versionName | string | Yes | No | Application version name. |

---
title: "ElementName"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle-elementname
fileName: js-apis-bundle-elementname
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > APIs No Longer Maintained > bundle"
updated: "2026-12-02 11:59:53"
---
# ElementName

The module provides element name information, which can be obtained through [Context.getElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-app-context).

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module have been deprecated since API version 9. You are advised to use [bundleManager-ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname) instead.

#### ElementName(deprecated)

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [bundleManager-ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname#elementname-1) instead.

Describes the element name information, which identifies the basic information about an ability and is obtained through [Context.getElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-app-context).

**System capability**: SystemCapability.BundleManager.BundleFramework

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| deviceId | string | No | Yes | Device ID. |
| bundleName | string | No | No | Bundle name. |
| abilityName | string | No | No | Ability name. |
| uri | string | No | Yes | Resource ID. |
| shortName | string | No | Yes | Short name of the ability. |

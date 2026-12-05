---
title: "@ohos.settingsLite (Setting Information)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-settings-lite
fileName: js-apis-settings-lite
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > ArkTS APIs > Others"
updated: "2026-12-02 12:02:27"
---
# @ohos.settingsLite (Setting Information)

This module provides lightweight setting capabilities and allows you to redirect to the settings page.

- The initial APIs of this module are supported since API version 24. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import settingsLite from '@ohos.settingsLite';
```

#### settingsLite.openPinSettingPage

openPinSettingPage(): void

Opens the password settings page.

**System capability:** SystemCapability.Applications.Settings.Core.Lite

**Model restriction:** This API can be used only in the FA model.

**Example**

```
import settingsLite from '@ohos.settingsLite';

settingsLite.openPinSettingPage();
```

#### settingsLite.openNfcSettingsPage

openNfcSettingsPage(): void

Opens the NFC settings page.

**System capability:** SystemCapability.Applications.Settings.Core.Lite

**Model restriction:** This API can be used only in the FA model.

**Example**

```
import settingsLite from '@ohos.settingsLite';

settingsLite.openNfcSettingsPage();
```

#### settingsLite.openDoubleClickSettingsPage

openDoubleClickSettingsPage(): void

Opens the double-click settings page.

**System capability:** SystemCapability.Applications.Settings.Core.Lite

**Model restriction:** This API can be used only in the FA model.

**Example**

```
import settingsLite from '@ohos.settingsLite';

settingsLite.openDoubleClickSettingsPage();
```

#### settingsLite.isDoubleClickAppForSelf

isDoubleClickAppForSelf(callback: ClickCallback): void

Checks whether the default app started by double-click is the current app.

**System capability:** SystemCapability.Applications.Settings.Core.Lite

**Model restriction:** This API can be used only in the FA model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [ClickCallback](#clickcallback) | Yes | Callback used to return the check result. |

**Example**

```
import settingsLite from '@ohos.settingsLite';

settingsLite.isDoubleClickAppForSelf({
    onResult(result) {
        console.info('isDoubleClickAppForSelf result: ' + result);
    }
});
```

#### ClickCallback

Checks the callback on the double-click settings page.

**System capability:** SystemCapability.Applications.Settings.Core.Lite

**Model restriction:** This API can be used only in the FA model.

#### onResult

onResult(result: boolean):void

Defines a callback used to return the double-click result.

**System capability:** SystemCapability.Applications.Settings.Core.Lite

**Model restriction:** This API can be used only in the FA model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| result | boolean | Yes | Check result. |

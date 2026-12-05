---
title: "@ohos.uiAppearance (UI Appearance)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uiappearance
fileName: js-apis-uiappearance
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:58:47"
---
# @ohos.uiAppearance (UI Appearance)

This module provides basic capabilities for obtaining system appearance configurations, including color mode (dark/light) settings, font size scale factors, and font weight scale factors.

The initial APIs of this module are supported since API version 20. Updates will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { uiAppearance } from '@kit.ArkUI';
```

#### DarkMode

Enumerates the color modes.

**System capability**: SystemCapability.ArkUI.UiAppearance

| Name | Value | Description |
| --- | --- | --- |
| ALWAYS_DARK | 0 | The system is always in dark mode. |
| ALWAYS_LIGHT | 1 | The system is always in light mode. |

#### uiAppearance.getDarkMode

getDarkMode(): DarkMode

Obtains the current system dark mode configuration.

**System capability**: SystemCapability.ArkUI.UiAppearance

**Return value**

| Type | Description |
| --- | --- |
| [DarkMode](#darkmode) | Color mode obtained. |

**Error codes**

For details about the error codes, see [UI Appearance Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-uiappearance).

| ID | Error Message |
| --- | --- |
| 500001 | Internal error. |

**Example**

```
import { uiAppearance } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  let darkMode = uiAppearance.getDarkMode();
  console.info('Get dark-mode ' + darkMode);
} catch (error) {
  let message = (error as BusinessError).message;
  console.error('Get dark-mode failed, ' + message);
}
```

#### uiAppearance.getFontScale

getFontScale(): number

Obtains the current font size scale factor.

**System capability**: SystemCapability.ArkUI.UiAppearance

**Return value**

| Type | Description |
| --- | --- |
| number | Current font size scale factor. |

**Error codes**

For details about the error codes, see [UI Appearance Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-uiappearance).

| ID | Error Message |
| --- | --- |
| 500001 | Internal error. |

**Example**

```
import { uiAppearance } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  let fontScale = uiAppearance.getFontScale();
  console.info('Get fontScale ' + fontScale);
} catch (error) {
  let message = (error as BusinessError).message;
  console.error('Get fontScale failed, ' + message);
}
```

#### uiAppearance.getFontWeightScale

getFontWeightScale(): number

Obtains the current font weight scale factor.

**System capability**: SystemCapability.ArkUI.UiAppearance

**Return value**

| Type | Description |
| --- | --- |
| number | Current font weight scale factor. |

**Error codes**

For details about the error codes, see [UI Appearance Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-uiappearance).

| ID | Error Message |
| --- | --- |
| 500001 | Internal error. |

**Example**

```
import { uiAppearance } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  let fontWeightScale = uiAppearance.getFontWeightScale();
  console.info('Get fontWeightScale ' + fontWeightScale);
} catch (error) {
  let message = (error as BusinessError).message;
  console.error('Get fontWeightScale failed, ' + message);
}
```

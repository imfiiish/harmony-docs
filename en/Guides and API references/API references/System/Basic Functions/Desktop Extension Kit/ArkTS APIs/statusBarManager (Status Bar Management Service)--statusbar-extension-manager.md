---
title: "statusBarManager (Status Bar Management Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/statusbar-extension-manager
fileName: statusbar-extension-manager
lang: en
section: "Guides and API references > API references > System > Basic Functions > Desktop Extension Kit > ArkTS APIs"
updated: "2026-12-02 12:00:53"
---
# statusBarManager (Status Bar Management Service)

This module provides apps with the capability of adding their icons to the status bar. By integrating the corresponding APIs, apps can quickly display their icons and menus in the status bar, and allow users to perform certain operations directly through the status bar icon.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';
```

#### StatusBarItem

Status bar icon parameters.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| icons | [StatusBarIcon](#statusbaricon) | No | No | Image information of an app icon in the status bar. |
| quickOperation | [QuickOperation](#quickoperation) | No | No | Information about the pop-up window displayed when users left-click an app icon in the status bar. |
| statusBarGroupMenu | [StatusBarGroupMenu](#statusbargroupmenu)[] | No | Yes | Information about a group of menu items displayed when users right-click an app icon in the status bar. Default value: **undefined** **Note:** The total number of level-1 menu items across all groups cannot exceed 20. |
| hoverTips | string | No | Yes | Information displayed when the cursor hovers over an app icon in the status bar. The value contains 1 to 128 characters. **Note:** If this parameter is not set, when the cursor hovers over the app icon, the displayed content is corresponding to the value of [label](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-hapmoduleinfo#hapmoduleinfo-1) of the module configured in [QuickOperation](#quickoperation) by default. **Since:** 6.0.2(22) |

#### StatusBarIcon

Image information of an app icon in the status bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| white | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | No | Icons displayed against dark wallpapers. Pure white is recommended for these icons. Supported image formats include JPEG, PNG, GIF, WebP, BMP, SVG, ICO, and DNG. **Note:** The recommended image size is 24 [vp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) × 24 vp. |
| black | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | No | Icons displayed against light wallpapers. Pure black is recommended for these icons. Supported image formats include JPEG, PNG, GIF, WebP, BMP, SVG, ICO, and DNG. **Note:** The recommended image size is 24 vp × 24 vp. |

#### QuickOperation

Information about the pop-up window displayed when users left-click an app icon in the status bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| title | string | No | No | Title of the pop-up window displayed when users left-click an app icon in the status bar. Value range: no limit. Overflowing text is replaced with an ellipsis (...). |
| height | number | No | No | Height of the custom area in the pop-up window displayed when users left-click an app icon in the status bar, in vp. Value range: a value greater than **0** |
| abilityName | string | No | No | Name of the custom [StatusBarViewExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/statusbar-extension-ability) corresponding to the custom area in the pop-up window displayed when users left-click an app icon in the status bar. **Note:** If an empty string is passed, the click service can be processed by listening for the [statusBarIconClick](#statusbarmanageronstatusbariconclick) events. |
| moduleName | string | No | Yes | Module name of the custom [StatusBarViewExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/statusbar-extension-ability) corresponding to the custom area in the pop-up window displayed when users left-click an app icon in the status bar. Default value: **''** |
| loadingStatus | boolean | No | Yes | Indicates whether to load the animation when the pop-up window is displayed by clicking an app icon in the status bar. Default value: **false** **Note:** If **loadingStatus** is set to **true**, the loading animation is displayed when the pop-up window is opened. If it is set to **false**, the loading animation is not displayed. **Since:** 6.0.0(20) |

#### StatusBarGroupMenu

type StatusBarGroupMenu = StatusBarMenuItem[]

Information about a group of menu items displayed when users right-click an app icon in the status bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

| Type | **Description** |
| --- | --- |
| [StatusBarMenuItem](#statusbarmenuitem)[] | Information about a menu group. A menu group can contain multiple level-1 menu items. |

#### StatusBarMenuItem

Information about level-1 menu items displayed when users right-click an app icon in the status bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| title | string | No | No | Title of a menu item. Value range: no limit. Overflowing text is replaced with an ellipsis (...). |
| menuAction | [StatusBarMenuAction](#statusbarmenuaction) | No | Yes | Menu item action information. Default value: **undefined** **Note:** Currently, only starting the in-app UIAbility you have defined is supported. At least one of the **menuAction** and **subMenu** parameters must be set. |
| subMenu | [StatusBarSubMenuItem](#statusbarsubmenuitem)[] | No | Yes | Submenu items of a level-1 menu item. Default value: **undefined** **Note:** A level-1 menu can contain up to 20 submenu items. |
| menuCode | string | No | Yes | Unique ID of a menu item. Default value: **''** **Note:** After setting this attribute, ensure that its value is globally unique in the menu. If **menuCode** is also configured for **menuAction**, the value of this attribute will overwrite the corresponding value in **menuAction**. **Since:** 6.1.1(24) |
| options | [StatusBarMenuItemOptions](#statusbarmenuitemoptions) | No | Yes | Optional parameters of a menu item. Default value: **undefined** **Note:** The default icon and selected icon of a menu item can be configured. If a menu item contains level-2 menus, the **selected** and **selectedIcon** parameters automatically become invalid. **Since:** 6.1.1(24) |

#### StatusBarMenuAction

Information about the click action performed on a menu item after users right-click an app icon in the status bar to display the menu.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| abilityName | string | No | No | Name of the app ability triggered by menu item clicks. **Note:** Currently, only the UIAbility can be started. |
| moduleName | string | No | Yes | Module name of the app ability triggered by menu item clicks. Default value: **''** |
| notifyOnly | boolean | No | Yes | Indicates whether to enable notifications for menu right-click events. The options are as follows: **false**: no. No event notification is triggered upon right-clicks. **true**: yes. Event notifications will be triggered upon right-clicks. The default value is **false**. **Note:** When this parameter is set to **true** and **menuCode** is provided, you can process menu right-click events by listening for the [rightMenuClick](#statusbarmanageronrightmenuclick) events. **Since:** 5.0.2(14) |
| menuCode(deprecated) | string | No | Yes | Unique ID of the menu displayed after users right-click an icon. Default value: **''** **Note:** Ensure that the ID is unique to distinguish different menu items. This attribute is supported since 5.0.2(14) and deprecated since 6.1.1(24). You are advised to use the **menuCode** attribute of [StatusBarMenuItem](#statusbarmenuitem) or [StatusBarSubMenuItem](#statusbarsubmenuitem) instead. If both of this attribute and **menuCode** of **StatusBarMenuItem** or **StatusBarSubMenuItem** are set, the value of this attribute will be overwritten. |

#### StatusBarSubMenuItem

Information about level-2 menu items displayed when users right-click an app icon in the status bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| subTitle | string | No | No | Title of a level-2 menu item. Value range: no limit. Overflowing text is replaced with an ellipsis (...). |
| menuAction | [StatusBarMenuAction](#statusbarmenuaction) | No | No | Menu item action information. **Note:** Currently, only starting the in-app UIAbility you have defined is supported. |
| menuCode | string | No | Yes | Unique ID of a menu item. Default value: **''** **Note:** After setting this attribute, ensure that its value is globally unique in the menu. If **menuCode** is also configured for **menuAction**, the value of this attribute will overwrite the corresponding value in **menuAction**. **Since:** 6.1.1(24) |
| options | [StatusBarMenuItemOptions](#statusbarmenuitemoptions) | No | Yes | Optional parameters of a menu item. Default value: **undefined** **Note:** You can configure the default icon and selected status of a menu item, and icon displayed when the menu item is selected. **Since:** 6.1.1(24) |

#### StatusBarItemIcon

Icon displayed in the menu item, which is inherited from [StatusBarIcon](#statusbaricon).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 6.1.1(24)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| white | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | No | Icons displayed in system dark mode. Pure white is recommended for these icons. Supported image formats include JPEG, PNG, GIF, WebP, BMP, SVG, ICO, and DNG. **Note:** The recommended image size is 24 vp × 24 vp. |
| black | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | No | Icons displayed in system light mode. Pure black is recommended for these icons. Supported image formats include JPEG, PNG, GIF, WebP, BMP, SVG, ICO, and DNG. **Note:** The recommended image size is 24 vp × 24 vp. |

#### StatusBarMenuItemOptions

Optional parameters of a menu item. You can configure the default icon of a menu item and the icon displayed when the menu item is selected.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 6.1.1(24)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| icon | [StatusBarItemIcon](#statusbaritemicon) | No | Yes | Default icon of a menu item. Default value: **undefined** |
| selected | boolean | No | Yes | Indicates whether the menu item is selected. Default value: **false** **Note:** When the value of **selected** is **true**, the selected icon is displayed. If **selectedIcon** is configured, the icon configured in **selectedIcon** is displayed. Otherwise, the default selected icon is displayed. When the value of **selected** is **false**, the selected icon is not displayed. |
| selectedIcon | [StatusBarItemIcon](#statusbaritemicon) | No | Yes | Icon displayed when a menu item is selected. Default value: **undefined** |

#### statusBarManager.addToStatusBar

addToStatusBar(context: common.Context, statusBarItem: StatusBarItem): void

Adds an app icon to the status bar. Currently, only one icon can be added for an app. Repeated adding is invalid.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| statusBarItem | [StatusBarItem](#statusbaritem) | Yes | Details about the app icon added to the status bar. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710001 | The size of the pixelmap exceeds the limit. |
| 1010710002 | The number of menu items or submenu items exceeds the limit. |
| 1010710003 | The API is being called too frequently. |
| 1010710005 | The string length exceeds the threshold. Applicable versions: 6.0.2(22)+ |
| 1010710007 | The menuCode of the menu item is not unique. Applicable versions: 6.1.1(24)+ |
| 1010720001 | A menu item contains neither submenu nor menuAction. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';
import { image } from '@kit.ImageKit';
import { resourceManager } from '@kit.LocalizationKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function addToStatusBar(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  // Obtain a resource manager.
  const resourceMgr: resourceManager.ResourceManager = context.resourceManager;

  // Create white pixelMap. You need to place the testWhite.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const whiteFileData = resourceMgr.getRawFileContentSync('testWhite.png');
  const whiteBuffer = whiteFileData.buffer;
  const whiteImageSource = image.createImageSource(whiteBuffer);
  let whitePixelMap = await whiteImageSource.createPixelMap();

  // Create black pixelMap. You need to place the testBlack.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const blackFileData = resourceMgr.getRawFileContentSync('testBlack.png');
  const blackBuffer = blackFileData.buffer;
  const blackImageSource = image.createImageSource(blackBuffer);
  let blackPixelMap = await blackImageSource.createPixelMap();

  // Build icon information.
  let icon: statusBarManager.StatusBarIcon = {
    white: whitePixelMap,
    black: blackPixelMap
  }

  // Build information about menu items displayed after users right-click an app icon in the status bar.
  let subMenus: Array<statusBarManager.StatusBarSubMenuItem> = [];
  let subMenuItemAction: statusBarManager.StatusBarMenuAction = {
    abilityName: "EntryAbility"
  }
  let subMenu: statusBarManager.StatusBarSubMenuItem = {
    subTitle: "Submenu Item",
    menuAction: subMenuItemAction
  }
  subMenus.push(subMenu);

  let statusBarMenuItems: Array<statusBarManager.StatusBarMenuItem> = [];
  let menuItem: statusBarManager.StatusBarMenuItem = {
    title: "Level-1 Menu Item",
    // menuAction and subMenu cannot both be empty for a level-1 menu item.
    subMenu: subMenus
  };
  statusBarMenuItems.push(menuItem);

  let statusBarGroupMenus: Array<statusBarManager.StatusBarGroupMenu> = [];
  statusBarGroupMenus.push(statusBarMenuItems);

  // Build information about the pop-up window displayed when users left-click an app icon in the status bar.
  let operation: statusBarManager.QuickOperation = {
    abilityName: "MyStatusBarViewAbility",
    title: "Test Demo",
    height: 300,
    // Can be left empty.
    moduleName: 'entry'
  };

  // Build information about the icon added to the status bar.
  let item: statusBarManager.StatusBarItem = {
    icons: icon,
    quickOperation: operation,
    statusBarGroupMenu: statusBarGroupMenus
  };

  try {
    statusBarManager.addToStatusBar(context, item);
  } catch (error) {
    console.error(`addToStatusBar failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.addToStatusBar

addToStatusBar(context: common.Context, statusBarItem: StatusBarItem, callback: AsyncCallback<void>): void

Adds an app icon to the status bar. This API uses an asynchronous callback to return the result. Currently, only one icon can be added for an app. Repeated adding is invalid.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| statusBarItem | [StatusBarItem](#statusbaritem) | Yes | Details about the app icon added to the status bar. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the icon is successfully added to the status bar, **err** is **undefined**. Otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710001 | The size of the pixelmap exceeds the limit. |
| 1010710002 | The number of menu items or submenu items exceeds the limit. |
| 1010710003 | The API is being called too frequently. |
| 1010710005 | The string length exceeds the threshold. Applicable versions: 6.0.2(22)+ |
| 1010710007 | The menuCode of the menu item is not unique. Applicable versions: 6.1.1(24)+ |
| 1010720001 | A menu item contains neither submenu nor menuAction. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';
import { image } from '@kit.ImageKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { resourceManager } from '@kit.LocalizationKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function addToStatusBar(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  // Obtain a resource manager.
  const resourceMgr: resourceManager.ResourceManager = context.resourceManager;

  // Create white pixelMap. You need to place the testWhite.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const whiteFileData = resourceMgr.getRawFileContentSync('testWhite.png');
  const whiteBuffer = whiteFileData.buffer;
  const whiteImageSource = image.createImageSource(whiteBuffer);
  let whitePixelMap = await whiteImageSource.createPixelMap();

  // Create black pixelMap. You need to place the testBlack.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const blackFileData = resourceMgr.getRawFileContentSync('testBlack.png');
  const blackBuffer = blackFileData.buffer;
  const blackImageSource = image.createImageSource(blackBuffer);
  let blackPixelMap = await blackImageSource.createPixelMap();

  // Build icon information.
  let icon: statusBarManager.StatusBarIcon = {
    white: whitePixelMap,
    black: blackPixelMap
  }

  // Build information about menu items displayed after users right-click an app icon in the status bar.
  let subMenus: Array<statusBarManager.StatusBarSubMenuItem> = [];
  let subMenuItemAction: statusBarManager.StatusBarMenuAction = {
    abilityName: "EntryAbility"
  }
  let subMenu: statusBarManager.StatusBarSubMenuItem = {
    subTitle: "Submenu Item",
    menuAction: subMenuItemAction
  }
  subMenus.push(subMenu);

  let statusBarMenuItems: Array<statusBarManager.StatusBarMenuItem> = [];
  let menuItem: statusBarManager.StatusBarMenuItem = {
    title: "Level-1 Menu Item",
    // menuAction and subMenu cannot both be empty for a level-1 menu item.
    subMenu: subMenus
  };
  statusBarMenuItems.push(menuItem);

  let statusBarGroupMenus: Array<statusBarManager.StatusBarGroupMenu> = [];
  statusBarGroupMenus.push(statusBarMenuItems);

  // Build information about the pop-up window displayed when users left-click an app icon in the status bar.
  let operation: statusBarManager.QuickOperation = {
    abilityName: "MyStatusBarViewAbility",
    title: "Test Demo",
    height: 300,
    // Can be left empty.
    moduleName: 'entry'
  };

  // Build information about the icon added to the status bar.
  let item: statusBarManager.StatusBarItem = {
    icons: icon,
    quickOperation: operation,
    statusBarGroupMenu: statusBarGroupMenus
  };

  try {
    statusBarManager.addToStatusBar(context, item, (error: BusinessError) => {
      if (error) {
        // ...
        return;
      }
      console.info('addToStatusBar success');
    });
  } catch (error) {
    console.error(`addToStatusBar failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.removeFromStatusBar

removeFromStatusBar(context: common.Context): void

Removes an icon from the status bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710003 | The API is being called too frequently. |
| 1010710004 | The icon cannot be deleted when no window is in the foreground. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
function removeFromStatusBar(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  try {
    statusBarManager.removeFromStatusBar(context);
  } catch (error) {
    console.error(`removeFromStatusBar failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.removeFromStatusBar

removeFromStatusBar(context: common.Context, callback: AsyncCallback<void>): void

Removes an icon from the status bar. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the icon is successfully removed from the status bar, **err** is **undefined**; otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710003 | The API is being called too frequently. |
| 1010710004 | The icon cannot be deleted when no window is in the foreground. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';
import { BusinessError } from '@kit.BasicServicesKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
function removeFromStatusBar(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  try {
    statusBarManager.removeFromStatusBar(context, (error: BusinessError) => {
      if (error) {
        // ...
        return;
      }
      console.info('removeFromStatusBar success');
    });
  } catch (error) {
    console.error(`removeFromStatusBar failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.updateQuickOperationHeight

updateQuickOperationHeight(context: common.Context, height: number): void

Updates the height of the custom area in the pop-up window displayed when users left-click an app icon in the status bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| height | number | Yes | Height of the custom area in the pop-up window displayed when users left-click an app icon in the status bar, in vp. Value range: a value greater than **0** |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710003 | The API is being called too frequently. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
function updateQuickOperationHeight(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  let height = 200;
  try {
    statusBarManager.updateQuickOperationHeight(context, height);
  } catch (error) {
    console.error(`updateQuickOperationHeight failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.updateQuickOperationHeight

updateQuickOperationHeight(context: common.Context, height: number, callback: AsyncCallback<void>): void

Updates the height of the custom area in the pop-up window displayed when users left-click an app icon in the status bar. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| height | number | Yes | Height of the custom area in the pop-up window displayed when users left-click an app icon in the status bar, in vp. Value range: a value greater than **0** |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the height of the custom area in the pop-up window displayed when users left-click an app icon in the status bar is successfully updated, **err** is **undefined**. Otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710003 | The API is being called too frequently. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
function updateQuickOperationHeight(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  let height = 200;
  try {
    statusBarManager.updateQuickOperationHeight(context, height, (error) => {
      if (error) {
        // ...
        return;
      }
      console.info('updateQuickOperationHeight success');
    });
  } catch (error) {
    console.error(`updateQuickOperationHeight failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.updateStatusBarMenu

updateStatusBarMenu(context: common.Context, statusBarGroupMenus: StatusBarGroupMenu[]): void

Updates the information about menu items displayed when users right-click an app icon in the status bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| statusBarGroupMenus | [StatusBarGroupMenu](#statusbargroupmenu)[] | Yes | Updated information about menu items displayed when users right-click an app icon in the status bar. **Note:** The total number of level-1 menu items across all groups cannot exceed 20. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710002 | The number of menu items or submenu items exceeds the limit. |
| 1010710003 | The API is being called too frequently. |
| 1010710007 | The menuCode of the menu item is not unique. Applicable versions: 6.1.1(24)+ |
| 1010720001 | A menu item contains neither submenu nor menuAction. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
function updateStatusBarMenu(context: Context) {
  // Build information about menu items displayed after users right-click an app icon in the status bar.
  let subMenus: Array<statusBarManager.StatusBarSubMenuItem> = [];
  let subMenuItemAction: statusBarManager.StatusBarMenuAction = {
    abilityName: "EntryAbility"
  }
  let subMenu: statusBarManager.StatusBarSubMenuItem = {
    subTitle: "Level-2 Menu Item",
    menuAction: subMenuItemAction
  }
  subMenus.push(subMenu);
  let statusBarMenuItems: Array<statusBarManager.StatusBarMenuItem> = [];
  let menuItem: statusBarManager.StatusBarMenuItem = {
    title: "Level-1 Menu Item",
    // menuAction and subMenu cannot both be empty for a level-1 menu item.
    subMenu: subMenus
  };
  statusBarMenuItems.push(menuItem);
  let statusBarGroupMenus: Array<statusBarManager.StatusBarGroupMenu> = [];
  statusBarGroupMenus.push(statusBarMenuItems);
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  try {
    statusBarManager.updateStatusBarMenu(context, statusBarGroupMenus);
  } catch (error) {
    console.error(`updateStatusBarMenu failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.updateStatusBarMenu

updateStatusBarMenu(context: common.Context, statusBarGroupMenus: StatusBarGroupMenu[], callback: AsyncCallback<void>): void

Updates the information about menu items displayed when users right-click an app icon in the status bar. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| statusBarGroupMenus | [StatusBarGroupMenu](#statusbargroupmenu)[] | Yes | Updated information about menu items displayed when users right-click an app icon in the status bar. **Note:** The total number of level-1 menu items across all groups cannot exceed 20. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the information about menu items displayed when users right-click an app icon in the status bar is successfully updated, **err** is **undefined**. Otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710002 | The number of menu items or submenu items exceeds the limit. |
| 1010710003 | The API is being called too frequently. |
| 1010710007 | The menuCode of the menu item is not unique. Applicable versions: 6.1.1(24)+ |
| 1010720001 | A menu item contains neither submenu nor menuAction. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';
import { BusinessError } from '@kit.BasicServicesKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
function updateStatusBarMenu(context: Context) {
  // Build information about menu items displayed after users right-click an app icon in the status bar.
  let subMenus: Array<statusBarManager.StatusBarSubMenuItem> = [];
  let subMenuItemAction: statusBarManager.StatusBarMenuAction = {
    abilityName: "EntryAbility"
  }
  let subMenu: statusBarManager.StatusBarSubMenuItem = {
    subTitle: "Level-2 Menu Item",
    menuAction: subMenuItemAction
  }
  subMenus.push(subMenu);
  let statusBarMenuItems: Array<statusBarManager.StatusBarMenuItem> = [];
  let menuItem: statusBarManager.StatusBarMenuItem = {
    title: "Level-1 Menu Item",
    // menuAction and subMenu cannot both be empty for a level-1 menu item.
    subMenu: subMenus
  };
  statusBarMenuItems.push(menuItem);
  let statusBarGroupMenus: Array<statusBarManager.StatusBarGroupMenu> = [];
  statusBarGroupMenus.push(statusBarMenuItems);
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  try {
    statusBarManager.updateStatusBarMenu(context, statusBarGroupMenus, (err: BusinessError) => {
      if (err) {
        // ...
        return;
      }
      console.info('updateStatusBarMenu success');
    });
  } catch (error) {
    console.error(`updateStatusBarMenu failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.updateStatusBarIcon

updateStatusBarIcon(context: common.Context, statusBarIcon: StatusBarIcon): void

Updates an app icon added to the status bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| statusBarIcon | [StatusBarIcon](#statusbaricon) | Yes | Updated icon. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710001 | The size of the pixelmap exceeds the limit. |
| 1010710003 | The API is being called too frequently. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';
import { image } from '@kit.ImageKit';
import { resourceManager } from '@kit.LocalizationKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function updateStatusBarIcon(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  // Obtain a resource manager.
  const resourceMgr: resourceManager.ResourceManager = context.resourceManager;

  // Create white pixelMap. You need to place the testWhite.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const whiteFileData = resourceMgr.getRawFileContentSync('testWhite.png');
  const whiteBuffer = whiteFileData.buffer;
  const whiteImageSource = image.createImageSource(whiteBuffer);
  let whitePixelMap = await whiteImageSource.createPixelMap();

  // Create black pixelMap. You need to place the testBlack.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const blackFileData = resourceMgr.getRawFileContentSync('testBlack.png');
  const blackBuffer = blackFileData.buffer;
  const blackImageSource = image.createImageSource(blackBuffer);
  let blackPixelMap = await blackImageSource.createPixelMap();

  // Build icon information.
  let icons: statusBarManager.StatusBarIcon = {
    white: whitePixelMap,
    black: blackPixelMap
  }

  try {
    statusBarManager.updateStatusBarIcon(context, icons);
  } catch (error) {
    console.error(`updateStatusBarIcon failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.updateStatusBarIcon

updateStatusBarIcon(context: common.Context, statusBarIcon: StatusBarIcon, callback: AsyncCallback<void>): void

Updates an app icon added to the status bar. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| statusBarIcon | [StatusBarIcon](#statusbaricon) | Yes | Updated icon. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the icon added to the status bar is successfully updated, **err** is **undefined**. Otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1010710001 | The size of the pixelmap exceeds the limit. |
| 1010710003 | The API is being called too frequently. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';
import { image } from '@kit.ImageKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { resourceManager } from '@kit.LocalizationKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function updateStatusBarIcon(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  // Obtain a resource manager.
  const resourceMgr: resourceManager.ResourceManager = context.resourceManager;

  // Create white pixelMap. You need to place the testWhite.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const whiteFileData = resourceMgr.getRawFileContentSync('testWhite.png');
  const whiteBuffer = whiteFileData.buffer;
  const whiteImageSource = image.createImageSource(whiteBuffer);
  let whitePixelMap = await whiteImageSource.createPixelMap();

  // Create black pixelMap. You need to place the testBlack.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const blackFileData = resourceMgr.getRawFileContentSync('testBlack.png');
  const blackBuffer = blackFileData.buffer;
  const blackImageSource = image.createImageSource(blackBuffer);
  let blackPixelMap = await blackImageSource.createPixelMap();

  // Build icon information.
  let icons: statusBarManager.StatusBarIcon = {
    white: whitePixelMap,
    black: blackPixelMap
  }

  try {
    statusBarManager.updateStatusBarIcon(context, icons, (error: BusinessError) => {
      if (error) {
        // ...
        return;
      }
      console.info('updateStatusBarIcon success');
    });
  } catch (error) {
    console.error(`updateStatusBarIcon failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.on('statusBarIconClick')

on(type: 'statusBarIconClick', callback: Callback<emitter.EventData>): void

Listens for status bar icon click events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event callback type. The event **'statusBarIconClick'** is supported. When an app icon is clicked, the event is triggered. **Note:** When [addToStatusBar](#statusbarmanageraddtostatusbar) is called and **abilityName** in the input parameter [quickOperation](#quickoperation) is not specified, you can listen for the **statusBarIconClick** event to process the click service. |
| callback | Callback<[emitter.EventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter#eventdata)> | Yes | Callback to be registered, which returns icon click information. Currently, only **leftClick** (left-click) of **iconClickType** (click event type) can be returned. |

**Example:**

```
import { emitter } from '@kit.BasicServicesKit';
import { statusBarManager } from '@kit.DeskTopExtensionKit';

function statusBarIconClickOnTest() {
  let onStatusBarIconClick = (eventData: emitter.EventData) => {
    // Customize the pop-up window displayed when users click an app icon.
    let data = eventData.data;
    if (data) {
      switch (data['iconClickType']) {
        case 'leftClick':
          // Customize the pop-up window displayed when users left-click an app icon.
          break;
        default:
          break;
      }
    }
  }

  // Listen for status bar icon click events.
  statusBarManager.on('statusBarIconClick', onStatusBarIconClick);
}
```

#### statusBarManager.off('statusBarIconClick')

off(type: 'statusBarIconClick', callback?: Callback<emitter.EventData>): void

Unregisters listeners for status bar icon click events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event callback type. The event **'statusBarIconClick'** is supported. |
| callback | Callback<[emitter.EventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter#eventdata)> | No | Callback to be unregistered. Default value: **undefined** **NOTE** If no callback is passed, this API unregisters all callbacks for the event. If a callback is passed, it must be the same object used in the **on** method. Otherwise, the callback will not be unregistered, leading to potential memory leaks. |

**Example:**

```
import { emitter } from '@kit.BasicServicesKit';
import { statusBarManager } from '@kit.DeskTopExtensionKit';

function statusBarIconClickOffTest() {
  let onStatusBarIconClick = (eventData: emitter.EventData) => {
    // Customize the pop-up window displayed when users click an app icon.
    let data = eventData.data;
    if (data) {
      switch (data['iconClickType']) {
        case 'leftClick':
          // Customize the pop-up window displayed when users left-click an app icon.
          break;
        default:
          break;
      }
    }
  }
  // Unregister the event callback.
  statusBarManager.off('statusBarIconClick', onStatusBarIconClick);

  // Unregister the event listener.
  statusBarManager.off('statusBarIconClick');
}
```

#### statusBarManager.on('rightMenuClick')

on(type: 'rightMenuClick', callback: Callback<emitter.EventData>): void

Listens for status bar menu right-click events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event callback type. The event **'rightMenuClick'** is supported. When users right-click an app icon, the event is triggered. **Note:** When [updateStatusBarMenu](#statusbarmanagerupdatestatusbarmenu) is called to add a menu item, set **notifyOnly** of [menuAction](#statusbarmenuaction) to **true** and specify **menuCode** for the event to take effect. |
| callback | Callback<[emitter.EventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter#eventdata)> | Yes | Callback to be registered, which returns menu information when users right-click an app icon. Currently, the callback returns **menuCode** (unique ID of a clicked menu item). |

**Example:**

```
import { emitter } from '@kit.BasicServicesKit';
import { statusBarManager } from '@kit.DeskTopExtensionKit';

function rightMenuClickOnTest() {
  let onRightMenuClick = (eventData: emitter.EventData) => {
    // Customize the menu displayed when users right-click an app icon.
    let data = eventData.data;
    if (data) {
      let menuCode = data['menuCode'] as string;
      // Process the click on a menu item.
    }
  }

  // Listen for menu right-click events.
  statusBarManager.on('rightMenuClick', onRightMenuClick);
}
```

#### statusBarManager.off('rightMenuClick')

off(type: 'rightMenuClick', callback?: Callback<emitter.EventData>): void

Unregisters listeners for status bar menu right-click events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event callback type. The event **'rightMenuClick'** is supported. |
| callback | Callback<[emitter.EventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter#eventdata)> | No | Callback to be unregistered. Default value: **undefined** **NOTE** If no callback is passed, this API unregisters all callbacks for the event. If a callback is passed, it must be the same object used in the **on** method. Otherwise, the callback will not be unregistered, leading to potential memory leaks. |

**Example:**

```
import { emitter } from '@kit.BasicServicesKit';
import { statusBarManager } from '@kit.DeskTopExtensionKit';

function rightMenuClickOffTest() {
  let onRightMenuClick = (eventData: emitter.EventData) => {
    // Customize the menu displayed when users right-click an app icon.
    let data = eventData.data;
    if (data) {
      let menuCode = data['menuCode'] as string;
      // Process the click on a menu item.
    }
  }

  // Unregister the event callback.
  statusBarManager.off('rightMenuClick', onRightMenuClick);

  // Unregister the event listener.
  statusBarManager.off('rightMenuClick');
}
```

#### statusBarManager.updateStatusBarHoverTips

updateStatusBarHoverTips(context: common.Context, hoverTips: string): Promise<void>

Updates the content displayed when the cursor hovers over an app icon in the status bar. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| hoverTips | string | Yes | Information displayed when the cursor hovers over an app icon in the status bar. The value contains 1 to 128 characters. **Note:** If the value is out of the range, error code 1010710005 is reported. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1010710003 | The API is being called too frequently. |
| 1010710005 | The string length exceeds the threshold. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function updateStatusBarHoverTips(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  let hoverTips: string = 'hoverTips';
  try {
    await statusBarManager.updateStatusBarHoverTips(context, hoverTips);
  } catch (error) {
    console.error(`updateStatusBarHoverTips failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.updateStatusBarMenuItem

updateStatusBarMenuItem(context: common.Context, item: StatusBarMenuItem): Promise<void>

Updates the content of a level-1 menu item. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 6.1.1(24)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| item | [StatusBarMenuItem](#statusbarmenuitem) | Yes | Updated menu item content. **Note:** The value of the **menuCode** attribute of **item** must exist in the current level-1 menu item (the value cannot be **''**). The value of the **menuCode** attribute of **item** is used as the unique ID to match and update the content of the existing level-1 menu item. Updating a level-1 menu will also update all its level-2 menu items. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1010710002 | The number of menu items or submenu items exceeds the limit. |
| 1010710003 | The API is being called too frequently. |
| 1010710006 | Menu item not found. |
| 1010710007 | The menuCode of the menu item is not unique. |
| 1010720001 | A menu item contains neither submenu nor menuAction. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';
import { resourceManager } from '@kit.LocalizationKit';
import { image } from '@kit.ImageKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function updateStatusBarMenuItemTest(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  // Obtain a resource manager.
  const resourceMgr: resourceManager.ResourceManager = context.resourceManager;

  // Create white pixelMap. You need to place the testWhite.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const whiteFileData = resourceMgr.getRawFileContentSync('testWhite.png');
  const whiteBuffer = whiteFileData.buffer;
  const whiteImageSource = image.createImageSource(whiteBuffer);
  let whitePixelMap = await whiteImageSource.createPixelMap();

  // Create black pixelMap. You need to place the testBlack.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const blackFileData = resourceMgr.getRawFileContentSync('testBlack.png');
  const blackBuffer = blackFileData.buffer;
  const blackImageSource = image.createImageSource(blackBuffer);
  let blackPixelMap = await blackImageSource.createPixelMap();

  // Build icon information.
  let icon: statusBarManager.StatusBarItemIcon = {
    white: whitePixelMap,
    black: blackPixelMap
  }
  let menuItemOptions: statusBarManager.StatusBarMenuItemOptions = {
    icon: icon,
    selected: true
  }
  let menuAction: statusBarManager.StatusBarMenuAction = {
    abilityName: "EntryAbility"
  }
  let menuItemTmp: statusBarManager.StatusBarMenuItem = {
    title: 'menuItem',
    // The current menuCode must exist in an existing level-1 menu.
    menuCode: '0',
    // menuAction and subMenu cannot both be empty for a level-1 menu item.
    menuAction: menuAction,
    options: menuItemOptions
  }
  try {
    await statusBarManager.updateStatusBarMenuItem(context, menuItemTmp);
  } catch (e) {
    console.error(`updateStatusBarMenuItem failed. error code: ${e?.code}, error message: ${e?.message}`);
  }
}
```

#### statusBarManager.updateStatusBarSubMenuItem

updateStatusBarSubMenuItem(context: common.Context, item: StatusBarSubMenuItem): Promise<void>

Updates the content of a level-2 menu item. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 6.1.1(24)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |
| item | [StatusBarSubMenuItem](#statusbarsubmenuitem) | Yes | Updated menu item content. **Note:** The value of the **menuCode** attribute of **item** must exist in the current level-2 menu item (the value cannot be **''**). The value of the **menuCode** attribute of **item** is used as the unique ID to match and update the content of the existing level-2 menu item. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1010710003 | The API is being called too frequently. |
| 1010710006 | Menu item not found. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';
import { resourceManager } from '@kit.LocalizationKit';
import { image } from '@kit.ImageKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function updateStatusBarSubMenuItemTest(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  // Obtain a resource manager.
  const resourceMgr: resourceManager.ResourceManager = context.resourceManager;

  // Create white pixelMap. You need to place the testWhite.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const whiteFileData = resourceMgr.getRawFileContentSync('testWhite.png');
  const whiteBuffer = whiteFileData.buffer;
  const whiteImageSource = image.createImageSource(whiteBuffer);
  let whitePixelMap = await whiteImageSource.createPixelMap();

  // Create black pixelMap. You need to place the testBlack.png image (24 vp × 24 vp) in the rawfile folder beforehand.
  const blackFileData = resourceMgr.getRawFileContentSync('testBlack.png');
  const blackBuffer = blackFileData.buffer;
  const blackImageSource = image.createImageSource(blackBuffer);
  let blackPixelMap = await blackImageSource.createPixelMap();

  // Build icon information.
  let icon: statusBarManager.StatusBarItemIcon = {
    white: whitePixelMap,
    black: blackPixelMap
  }
  let subMenuItemOptions: statusBarManager.StatusBarMenuItemOptions = {
    icon: icon,
    selected: true
  }
  let menuAction: statusBarManager.StatusBarMenuAction = {
    abilityName: "EntryAbility"
  }
  let subMenuItemTmp: statusBarManager.StatusBarSubMenuItem = {
    subTitle: 'menuItem',
    // The current menuCode must exist in an existing level-2 menu.
    menuCode: '00',
    menuAction: menuAction,
    // Set the icon information and whether the current menu item is selected.
    options: subMenuItemOptions
  }
  try {
    await statusBarManager.updateStatusBarSubMenuItem(context, subMenuItemTmp);
  } catch (e) {
    console.error(`updateStatusBarSubMenuItem failed. error code: ${e?.code}, error message: ${e?.message}`);
  }
}
```

#### statusBarManager.isStatusBarCapabilitySupported

isStatusBarCapabilitySupported(context: common.Context): Promise<boolean>

Checks whether the status bar capability is supported. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. **Note:** Currently, this parameter supports only the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), ServiceExtensionContext, and [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) child classes of Context. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the status bar capability is supported, and **false** indicates the opposite. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1010710003 | The API is being called too frequently. |

**Example:**

```
import { statusBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function isStatusBarCapabilitySupportedTest(context: Context) {
  if (!context) {
    console.error('getHostContext failed');
    return;
  }
  try {
    let isSupported = await statusBarManager.isStatusBarCapabilitySupported(context);
    if (isSupported) {
      console.info('The status bar capability is supported.');
    } else {
      console.info('The status bar capability is not supported.');
    }
  } catch (error) {
    console.error(`isStatusBarCapabilitySupported failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### statusBarManager.onIconHover

onIconHover(callback: Callback<emitter.EventData>): void

Listens for status bar icon hover events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[emitter.EventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter#eventdata)> | Yes | Callback to be registered, which returns information about the icon hover status. |

**Example:**

```
import { emitter } from '@kit.BasicServicesKit';
import { statusBarManager } from '@kit.DeskTopExtensionKit';
 
function onIconHoverTest() {
  let onIconHoverChange = (eventData: emitter.EventData) => {
    let data = eventData.data;
    if (data) {
      let isHovered = data['isHovered'] as boolean;
      // Process the icon hover service.
    }
  };
 
  statusBarManager.onIconHover(onIconHoverChange);
}
```

#### statusBarManager.offIconHover

offIconHover(callback?: Callback<emitter.EventData>): void

Unregisters the status bar icon hover event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.StatusBarManager

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[emitter.EventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter#eventdata)> | No | Callback to be unregistered. Default value: **undefined** **NOTE** If no callback is passed, this API unregisters all callbacks for the event. If a callback is passed, it must be the same object used in the [onIconHover](#statusbarmanageroniconhover) method. Otherwise, the callback will not be unregistered, leading to potential memory leaks. |

**Example:**

```
import { emitter } from '@kit.BasicServicesKit';
import { statusBarManager } from '@kit.DeskTopExtensionKit';
 
function offIconHoverTest() {
  let onIconHoverChange = (eventData: emitter.EventData) => {
    let data = eventData.data;
    if (data) {
      let isHovered = data['isHovered'] as boolean;
      // Process the icon hover service.
    }
  };
 
  // Unregister the event callback.
  statusBarManager.offIconHover(onIconHoverChange);
 
  // Unregister the event listener.
  statusBarManager.offIconHover();
}
```

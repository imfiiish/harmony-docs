---
title: "quickBarManager (Quick Bar Management Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/desktop-quickbar-extension-manager
fileName: desktop-quickbar-extension-manager
lang: en
section: "Guides and API references > API references > System > Basic Functions > Desktop Extension Kit > ArkTS APIs"
updated: "2026-12-02 12:01:31"
---
# quickBarManager (Quick Bar Management Service)

This module provides apps with the capability of adding their icons to the quick bar. Apps can customize quick bar menu items displayed upon a right-click by calling the corresponding APIs.

**Since:** 6.0.2(22)

#### Modules to Import

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';
```

#### QuickTaskInfo

Detailed parameters of the quick bar icon menu task.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| taskName | string | No | No | Name of the quick bar icon menu task. The value contains 1 to 512 characters and cannot be empty. |
| abilityName | string | No | No | Name of the app ability started when users click a menu task. The value contains 1 to 512 characters and cannot be empty. |
| moduleName | string | No | Yes | Module name of the app ability triggered by menu item task clicks. The value contains 1 to 512 characters and cannot be empty. Default value: **''** |
| taskIcon | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | Yes | Image information about the quick bar icon menu task. The JPEG, PNG, GIF, WebP, BMP, SVG, ICO, and DNG image formats are supported. Default value: **undefined** **Note:** An image of 512 vp × 512 vp is recommended. If no image information is passed, the app icon is used as the task icon. |
| taskDetail | string | No | Yes | Description of the quick bar icon menu task. The value contains 1 to 512 characters and cannot be empty. Default value: **''** |
| parameters | [ParameterItem](#parameteritem)[] | No | Yes | Custom parameters of the quick bar icon menu task. The number of elements in the array cannot exceed 64. Default value: **undefined** |

#### QuickTask

Information about the quick bar menu task of an app.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| taskId | number | Yes | No | ID of the quick bar icon menu task. |
| categoryId | number | Yes | No | ID of the quick bar icon menu category. |
| taskInfo | [QuickTaskInfo](#quicktaskinfo) | No | No | Information about the quick bar task. |

#### ParameterItem

Custom parameter of the quick bar menu task, which is **WantParams**. You can customize the key-value pair.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| key | string | No | No | Key of the custom parameter. The value contains 1 to 512 characters and cannot be empty. |
| value | string | No | No | Value of the custom parameter. The value contains 1 to 512 characters and cannot be empty. |

#### CustomCategory

Information about the quick bar menu category of an app.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| categoryId | number | Yes | No | ID of the quick bar icon menu category. |
| categoryName | string | No | No | Name of the quick bar icon menu category. The value contains 1 to 512 characters and cannot be empty. |

#### QuickBarGroup

Quick bar category information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.1.0(23)

| **Name** | **Type** | **Read-Only** | Optional | **Description** |
| --- | --- | --- | --- | --- |
| groupKey | string | No | No | Quick bar category name. The value contains 1 to 512 characters and cannot be empty. |
| groupIcon | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | No | Icon information about the quick bar category. The JPEG, PNG, GIF, WebP, BMP, SVG, ICO, and DNG formats are supported. |

#### quickBarManager.addCustomCategory

addCustomCategory(context: common.Context, categoryName: string): Promise<CustomCategory>

Adds a quick bar category. Then the app can add tasks to the category. A maximum of three categories can be added. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| categoryName | string | Yes | Name of the quick bar icon menu category. The value contains 1 to 512 characters and cannot be empty. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[CustomCategory](#customcategory)> | Promise used to return menu category information. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210001 | Maximum number of categories reached. |
| 1020210002 | Duplicate category name. |
| 1020210008 | The string length exceeds the threshold. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function addCustomCategory(context: Context) {
  if (context === undefined) {
    return;
  }
  try {
    const res = await quickBarManager.addCustomCategory(context, 'Recent tasks');
    console.info(`customCategory info: ${JSON.stringify(res)}`);
  } catch (error) {
    console.error(`addCustomCategory failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### quickBarManager.addQuickTask

addQuickTask(context: common.Context, categoryId: number, taskInfo: QuickTaskInfo): Promise<QuickTask>

Adds a quick bar task. The added menu item will be displayed after you right-click the app icon in the quick bar. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| categoryId | number | Yes | ID of the quick bar icon menu category. |
| taskInfo | [QuickTaskInfo](#quicktaskinfo) | Yes | Details of the quick bar icon menu task. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[QuickTask](#quicktask)> | Promise used to return menu task information. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210003 | Category not found. |
| 1020210008 | The string length exceeds the threshold. |
| 1020210009 | Invalid parameter. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';
import { resourceManager } from '@kit.LocalizationKit';
import { image } from '@kit.ImageKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function addQuickTask(context: Context) {
  if (context === undefined) {
    return;
  }
  // Obtain a resource manager.
  const resourceMgr: resourceManager.ResourceManager = context.resourceManager;
  // Create pixelMap for the task. You need to place the testImage.png image in the rawfile folder beforehand.
  const whiteFileData = resourceMgr.getRawFileContentSync('testImage.png');
  const whiteImageSource = image.createImageSource(whiteFileData.buffer);
  const imagePixelMap = await whiteImageSource.createPixelMap();
  // Build parameters.
  let parameters: quickBarManager.ParameterItem = {
    key: 'testKey',
    value: 'testValue'
  }
  // Build QuickTaskInfo.
  let task: quickBarManager.QuickTaskInfo = {
    taskName: 'Test task name',
    abilityName: 'TestAbility1',
    moduleName: 'entry',
    // This parameter is optional.
    taskIcon: imagePixelMap,
    // This parameter is optional.
    taskDetail: 'Task description',
    parameters: [parameters]
  }
  try {
    // Obtain all category information and add the task to the desired category.
    const categoryList = await quickBarManager.getCustomCategories(context);
    // Add the task to the first category.
    let res = await quickBarManager.addQuickTask(context, categoryList[0].categoryId, task);
    console.info(`quickTask info: ${JSON.stringify(res)}`);
  } catch (error) {
    console.error(`addQuickTask failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### quickBarManager.getCustomCategories

getCustomCategories(context: common.Context): Promise<CustomCategory[]>

Obtains all categories defined in the quick bar. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[CustomCategory](#customcategory)[]> | Promise used to return all menu category information. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210003 | Category not found. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function getCustomCategories(context: Context) {
  if (context === undefined) {
    return;
  }
  try {
    const res = await quickBarManager.getCustomCategories(context);
    console.info(`customCategoryList info: ${JSON.stringify(res)}`);
  } catch (error) {
    console.error(`getCustomCategories failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### quickBarManager.getTasksFromCategory

getTasksFromCategory(context: common.Context, categoryId: number): Promise<QuickTask[]>

Obtains information about all tasks in a quick bar category. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| categoryId | number | Yes | ID of the quick bar icon menu category. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[QuickTask](#quicktask)[]> | Promise used to return the information about all tasks in a category. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210003 | Category not found. |
| 1020210004 | Quick task not found. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function getTasksFromCategory(context: Context) {
  if (context === undefined) {
    return;
  }
  try {
    // Obtain all category information and the tasks in the category.
    const category = await quickBarManager.getCustomCategories(context);
    // Obtain all tasks in the first category.
    const res = await quickBarManager.getTasksFromCategory(context, category[0].categoryId)
    console.info(`quickTaskList info: ${JSON.stringify(res)}`);
  } catch (error) {
    console.error(`getTasksFromCategory failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### quickBarManager.updateCustomCategory

updateCustomCategory(context: common.Context, category: CustomCategory): Promise<void>

Updates a quick bar category. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| category | [CustomCategory](#customcategory) | Yes | Information about the quick bar icon menu category. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210002 | Duplicate category name. |
| 1020210003 | Category not found. |
| 1020210008 | The string length exceeds the threshold. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function updateCustomCategory(context: Context) {
  if (context === undefined) {
    return;
  }
  const category: quickBarManager.CustomCategory = {
    categoryId: 1,
    categoryName: 'demo'
  }
  try {
    await quickBarManager.updateCustomCategory(context, category);
  } catch (error) {
    console.error(`updateCustomCategory failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### quickBarManager.updateQuickTask

updateQuickTask(context: common.Context, task: QuickTask): Promise<void>

Updates a quick bar task. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| task | [QuickTask](#quicktask) | Yes | Information about the quick bar icon menu task. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210004 | Quick task not found. |
| 1020210008 | The string length exceeds the threshold. |
| 1020210009 | Invalid parameter. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';
import { resourceManager } from '@kit.LocalizationKit';
import { image } from '@kit.ImageKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function updateQuickTask(context: Context) {
  if (context === undefined) {
    return;
  }
  // Obtain a resource manager.
  const resourceMgr: resourceManager.ResourceManager = context.resourceManager;
  // Create pixelMap for the task. You need to place the testUpdateImage.png image in the rawfile folder beforehand.
  const fileData = resourceMgr.getRawFileContentSync('testUpdateImage.png');
  const imageSource = image.createImageSource(fileData.buffer);
  const imagePixelMap = await imageSource.createPixelMap();
  // Build parameters.
  let parameters: quickBarManager.ParameterItem = {
    key: 'testKey',
    value: 'testValue'
  }
  let taskInfo: quickBarManager.QuickTaskInfo = {
    taskName: 'newTaskName',
    abilityName: 'newEntryAbility',
    moduleName: 'newModuleName',
    // This parameter is optional.
    taskIcon: imagePixelMap,
    // This parameter is optional.
    taskDetail: 'Task description',
    // This parameter is optional.
    parameters: [parameters]
  }

  const task: quickBarManager.QuickTask = {
    taskId: 1,
    categoryId: 1,
    taskInfo: taskInfo
  }

  try {
    await quickBarManager.updateQuickTask(context,task);
  } catch (error) {
    console.error(`updateQuickTask failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### quickBarManager.deleteQuickTask

deleteQuickTask(context: common.Context, taskId: number): Promise<void>

Deletes a quick bar task. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| taskId | number | Yes | ID of the quick bar icon menu task. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210004 | Quick task not found. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function deleteQuickTask(context: Context) {
  if (context === undefined) {
    return;
  }
  try {
    // Delete the task whose ID is 1.
    await quickBarManager.deleteQuickTask(context, 1);
  } catch (error) {
    console.error(`deleteQuickTask failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### quickBarManager.deleteCustomCategory

deleteCustomCategory(context: common.Context, categoryId: number): Promise<void>

Deletes a quick bar category. All tasks in the category will also be deleted. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| categoryId | number | Yes | ID of the quick bar icon menu category. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210003 | Category not found. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

/**
 * Context information can be obtained using the built-in method of the custom component.
 * Specific method: this.getUIContext().getHostContext()
 */
async function deleteCustomCategory(context: Context) {
  if (context === undefined) {
    return;
  }
  try {
    // Delete the category whose ID is 1.
    await quickBarManager.deleteCustomCategory(context, 1);
  } catch (error) {
    console.error(`deleteCustomCategory failed. error code: ${error.code}, error message: ${error.message}`);
  }
}
```

#### quickBarManager.addQuickBarGroup

addQuickBarGroup(context: common.Context, group: QuickBarGroup): Promise<void>

Adds a quick bar category. You can set the window information of a category only after the category is added. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| group | [QuickBarGroup](#quickbargroup) | Yes | Quick bar category information. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210005 | Group already exists. |
| 1020210008 | The string length exceeds the threshold. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';
import { image } from '@kit.ImageKit';
import { resourceManager } from '@kit.LocalizationKit';

// Obtain a resource manager.
const context: Context | undefined = this.getUIContext().getHostContext();
if (!context) {
  console.error('context is null');
  return;
}
const resourceMgr: resourceManager.ResourceManager = context!.resourceManager;

// Obtain an image from the rawfile directory.
const whiteFileData = resourceMgr.getRawFileContentSync('icon.png');
const whiteImageSource = image.createImageSource(whiteFileData.buffer);
const imagePixelMap = await whiteImageSource.createPixelMap();
try {
  // Add a category.
  await quickBarManager.addQuickBarGroup(context, {
    groupKey: 'group_one', // Category name.
    groupIcon: imagePixelMap // Category icon.
  });
} catch (error) {
  console.error(`error code: ${error.code}, error message: ${error.message}`);
}
```

#### quickBarManager.deleteQuickBarGroup

deleteQuickBarGroup(context: common.Context, groupKey: string): Promise<void>

Deletes a quick bar category. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| groupKey | string | Yes | Category name. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210006 | Group not found. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

const context: Context | undefined = this.getUIContext().getHostContext();
if (!context) {
  console.error('context is null');
  return;
}

try {
  // Delete the category named group_one.
  await quickBarManager.deleteQuickBarGroup(context, 'group_one');
} catch (error) {
  console.error(`error code: ${error.code}, error message: ${error.message}`);
}
```

#### quickBarManager.getQuickBarGroups

getQuickBarGroups(context: common.Context): Promise<QuickBarGroup[]>

Obtains information about all categories. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[QuickBarGroup](#quickbargroup)[]> | Promise used to return all category information. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210006 | Group not found. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

const context: Context | undefined = this.getUIContext().getHostContext();
if (!context) {
  console.error('context is null');
  return;
}

try {
  // Obtain all categories.
  const groups = await quickBarManager.getQuickBarGroups(context);
} catch (error) {
  console.error(`error code: ${error.code}, error message: ${error.message}`);
}
```

#### quickBarManager.setWindowToGroup

setWindowToGroup(context: common.Context, windowid: string, groupKey?: string): Promise<void>

Set the window information of a category. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| windowid | string | Yes | Window ID. |
| groupKey | string | No | Category name. By default, the window is removed from the category and does not belong to any category. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210006 | Group not found. |
| 1020210007 | Window not found. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

const context: Context | undefined = this.getUIContext().getHostContext();
if (!context) {
  console.error('context is null');
  return;
}

try {
  // Add the window whose ID is 80 to the category named group_one.
  await quickBarManager.setWindowToGroup(context, '80', 'group_one');
} catch (error) {
  console.error(`setWindowToGroup failed. error code: ${error.code}, error message: ${error.message}`);
}
```

#### ProgressState

Progress status of the quick bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| NO_PROGRESS | 0 | No progress. |
| NORMAL | 1 | Normal status. |
| PAUSED | 2 | Paused status. |
| ERROR | 3 | Error status. |

#### quickBarManager.setQuickBarCombineIcon

setQuickBarCombineIcon(context: common.Context, combineIcon: image.PixelMap): Promise<void>

Sets the quick bar converged icon. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_ABILITY_INSTANCE_INFO

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| combineIcon | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Quick bar icon information. The JPEG, PNG, GIF, WebP, BMP, SVG, ICO, and DNG formats are supported. **Note:** You are advised to use an image of 512 × 512 vp. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 1020210009 | Invalid parameter. |
| 1020210010 | Quick bar icon not found. |
| 1020210011 | The API is called too frequently. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';
import { resourceManager } from '@kit.LocalizationKit';
import { image } from '@kit.ImageKit';

const context: Context | undefined = this.getUIContext().getHostContext();
if (context === undefined) {
  return;
}
// Obtain a resource manager.
const resourceMgr: resourceManager.ResourceManager = context.resourceManager;
// Create pixelMap for the icon. You need to place the icon.png image in the rawfile folder beforehand.
const fileData = resourceMgr.getRawFileContentSync('icon.png');
const imageSource = image.createImageSource(fileData.buffer);
const imagePixelMap = await imageSource.createPixelMap();

try {
  await quickBarManager.setQuickBarCombineIcon(context, imagePixelMap);
  console.info('setQuickBarCombineIcon success');
} catch (error) {
  console.error(`setQuickBarCombineIcon failed. error code: ${error.code}, error message: ${error.message}`);
}
```

#### quickBarManager.setQuickBarLayeredIcon

setQuickBarLayeredIcon(context: common.Context, foregroundIcon: image.PixelMap, backgroundIcon: image.PixelMap): Promise<void>

Sets the quick bar layered icon. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_ABILITY_INSTANCE_INFO

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| foregroundIcon | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Foreground icon of the quick bar. The JPEG, PNG, GIF, WebP, BMP, SVG, ICO, and DNG formats are supported. **Note:** You are advised to use an image of 512 × 512 vp. |
| backgroundIcon | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Background icon of the quick bar. The JPEG, PNG, GIF, WebP, BMP, SVG, ICO, and DNG formats are supported. **Note:** You are advised to use an image of 512 × 512 vp. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 1020210009 | Invalid parameter. |
| 1020210010 | Quick bar icon not found. |
| 1020210011 | The API is called too frequently. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';
import { resourceManager } from '@kit.LocalizationKit';
import { image } from '@kit.ImageKit';

const context: Context | undefined = this.getUIContext().getHostContext();
if (context === undefined) {
  return;
}
// Obtain a resource manager.
const resourceMgr: resourceManager.ResourceManager = context.resourceManager;
// Create pixelMap for the foreground image. You need to place the foreground.png image in the rawfile folder beforehand.
const foregroundFileData = resourceMgr.getRawFileContentSync('foreground.png');
const foregroundImageSource = image.createImageSource(foregroundFileData.buffer);
const foregroundPixelMap = await foregroundImageSource.createPixelMap();

// Create pixelMap for the background image. You need to place the background.png image in the rawfile folder beforehand.
const backgroundFileData = resourceMgr.getRawFileContentSync('background.png');
const backgroundImageSource = image.createImageSource(backgroundFileData.buffer);
const backgroundPixelMap = await backgroundImageSource.createPixelMap();

try {
  await quickBarManager.setQuickBarLayeredIcon(context, foregroundPixelMap, backgroundPixelMap);
  console.info('setQuickBarLayeredIcon success');
} catch (error) {
  console.error(`setQuickBarLayeredIcon failed. error code: ${error.code}, error message: ${error.message}`);
}
```

#### quickBarManager.setProgressState

setProgressState(context: common.Context, state: ProgressState): Promise<void>

Sets the progress bar status on the quick bar icon. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_ABILITY_INSTANCE_INFO

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| state | [ProgressState](#progressstate) | Yes | Progress status displayed on the quick bar icon. The value can be: - **NO_PROGRESS (0)**: no progress. - **NORMAL (1)**: normal status. - **PAUSED (2)**: paused status. - **ERROR (3)**: error status. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 1020210009 | Invalid parameter. |
| 1020210010 | Quick bar icon not found. |
| 1020210011 | The API is called too frequently. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

const context: Context | undefined = this.getUIContext().getHostContext();
if (context === undefined) {
  return;
}

try {
  // Set the progress status to NORMAL.
  await quickBarManager.setProgressState(context, quickBarManager.ProgressState.NORMAL);
  console.info('setProgressState success');
} catch (error) {
  console.error(`setProgressState failed. error code: ${error.code}, error message: ${error.message}`);
}
```

#### quickBarManager.setProgressValue

setProgressValue(context: common.Context, completed: number, total: number): Promise<void>

Sets the progress bar on the quick bar icon. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_ABILITY_INSTANCE_INFO

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |
| completed | number | Yes | Completed progress value. The value range is [0, 100], and the value must be less than or equal to that of **total**. |
| total | number | Yes | Total progress value. The value range is (0, 100], and the value must be greater than or equal to that of **completed**. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 1020210009 | Invalid parameter. |
| 1020210010 | Quick bar icon not found. |
| 1020210011 | The API is called too frequently. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

const context: Context | undefined = this.getUIContext().getHostContext();
if (context === undefined) {
  return;
}

const completed: number = 50;
const total: number = 100;

try {
  await quickBarManager.setProgressValue(context, completed, total);
  console.info('setProgressValue success');
} catch (error) {
  console.error(`setProgressValue failed. error code: ${error.code}, error message: ${error.message}`);
}
```

#### quickBarManager.isQuickBarCapabilitySupported

isQuickBarCapabilitySupported(context: common.Context): Promise<boolean>

Checks whether the quick bar capability is supported. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.QuickBarManager

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context#context) | Yes | Context. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the quick bar capability is supported, and **false** indicates the opposite. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statusbar-extension).

| ID | Error Message |
| --- | --- |
| 1020210011 | The API is called too frequently. |

**Example:**

```
import { quickBarManager } from '@kit.DeskTopExtensionKit';

const context: Context | undefined = this.getUIContext().getHostContext();
if (context === undefined) {
  return;
}

try {
  const isSupported: boolean = await quickBarManager.isQuickBarCapabilitySupported(context);
  console.info(`isQuickBarCapabilitySupported result: ${isSupported}`);
} catch (error) {
  console.error(`isQuickBarCapabilitySupported failed. error code: ${error.code}, error message: ${error.message}`);
}
```

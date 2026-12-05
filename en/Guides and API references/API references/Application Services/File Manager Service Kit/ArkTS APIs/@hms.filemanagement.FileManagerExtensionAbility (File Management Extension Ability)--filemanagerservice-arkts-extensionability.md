---
title: "@hms.filemanagement.FileManagerExtensionAbility (File Management Extension Ability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensionability
fileName: filemanagerservice-arkts-extensionability
lang: en
section: "Guides and API references > API references > Application Services > File Manager Service Kit > ArkTS APIs"
updated: "2026-12-02 11:54:59"
---
# @hms.filemanagement.FileManagerExtensionAbility (File Management Extension Ability)

**FileManagerExtensionAbility** provides the following capabilities: displaying the dynamic file badge customized by a third-party app when the file manager app is opened and a file directory is accessed; displaying the menu customized by a third-party app when the user right-clicks in the file manager app. It is inherited from [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-extensionability).

**Since:** 26.0.1

#### Modules to Import

```
import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';
```

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [FileManagerExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensioncontext) | No | No | **FileManagerExtensionAbility** context, which is inherited from **ExtensionContext**. |

#### onCreate

onCreate(want: Want): void

API called when **FileManagerExtensionAbility** is created.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want information for creating an extension. |

**Example:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';

export default class MyExtensionAbility extends FileManagerExtensionAbility {

    onCreate(want: Want): void {
        console.info("MyExtensionAbility onCreate");
    }
}
```

#### onDestroy

onDestroy(): void

API called before **FileManagerExtensionAbility** is destroyed.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

**Example:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';

export default class MyExtensionAbility extends FileManagerExtensionAbility {

  onDestroy(): void {
    console.info("MyExtensionAbility onDestroy");
  }
}
```

#### onObserveDir

onObserveDir(params: ObserveDirectoryParams): void

API called when the file manager app enters the specified directory.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [ObserveDirectoryParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#observedirectoryparams) | Yes | Directory access parameter, which is used to receive the file directory opened by the user. |

**Example:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';

export default class MyExtensionAbility extends FileManagerExtensionAbility {

  onObserveDir(params: fileManagerService.ObserveDirectoryParams): void {
    console.info("MyExtensionAbility onObserveDir, param = " + JSON.stringify(params));
  }
}
```

#### onStopObservingDir

onStopObservingDir(params: ObserveDirectoryParams): void

API called when the file manager app leaves the specified directory.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [ObserveDirectoryParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#observedirectoryparams) | Yes | Directory exit parameter, which is used to receive the file directory exited by the user. |

**Example:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';

export default class MyExtensionAbility extends FileManagerExtensionAbility {

  onStopObservingDir(params: fileManagerService.ObserveDirectoryParams): void {
    console.info("MyExtensionAbility onStopObservingDir, param = " + JSON.stringify(params));
  }
}
```

#### onQueryBadges

onQueryBadges(params: QueryBadgesParams): Promise<QueryBadgesResult>

API called when the file manager app queries badges for files in the specified directory. It is called when the file manager app enters the directory or refreshes the file badge. You can return the file badge information to be refreshed in this callback. This API uses a promise to return the result.

The file badge display is determined based on the app installation sequence. Only the first 15 apps that have registered the file extension capability and are installed on the current device are queried. If the same file directory is listened for by multiple file extension apps, the query is performed in this sequence, and only the badge of the first file extension app whose **isMemberOf** is set to **true** is displayed.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [QueryBadgesParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#querybadgesparams) | Yes | Badge query parameter. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[QueryBadgesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#querybadgesresult)> | Promise used to return the badge query result. |

**Example:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';

export default class MyExtensionAbility extends FileManagerExtensionAbility {

  onQueryBadges(params: fileManagerService.QueryBadgesParams): Promise<fileManagerService.QueryBadgesResult> {
    console.info("MyExtensionAbility onQueryBadges");
    const badges: fileManagerService.FileBadge[] = [];
    badges.push({ uri: "file://docs/storage/Users/currentUser/Documents/example.txt", icon: String($r('app.media.add').id) });
    badges.push({ uri: "file://docs/storage/Users/currentUser/Documents/readme.txt", icon: String($r('app.media.add').id) });
    const result: fileManagerService.QueryBadgesResult = { isMemberOf: true, badges };
    return Promise.resolve(result);
  }
}
```

#### onQueryMenu

onQueryMenu(params: QueryMenuParams): Promise<MenuConfig[]>

Queries the extended menu configuration when a menu is right-clicked. This API is called when a user right-clicks in the file manager app directory or on the desktop. A maximum of three levels of menus are supported. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [QueryMenuParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#querymenuparams) | Yes | Menu query parameter. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[MenuConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#menuconfig)[]> | Promise used to return the menu configuration list. If an empty array is returned, no file is selected. |

**Example:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';

export default class MyExtensionAbility extends FileManagerExtensionAbility {

  onQueryMenu(params: fileManagerService.QueryMenuParams): Promise<fileManagerService.MenuConfig[]> {
    console.info("MyExtensionAbility onQueryMenu");
    let menu :fileManagerService.MenuConfig = {
      icon: String($r('app.media.add').id),
      description: "Create,"
      menuId: 1,
      submenu: [],
    }
    return Promise.resolve([menu]);
  }
}
```

#### onMenuAction

onMenuAction(params: MenuActionParams): Promise<void>

API called when a menu item is clicked. When a user clicks a menu item, **FileManagerExtensionAbility** is selected to perform the action after the click. **FileManagerExtensionAbility** can execute custom actions after receiving the callback. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [MenuActionParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#menuactionparams) | Yes | Menu click parameter. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';

export default class MyExtensionAbility extends FileManagerExtensionAbility {

  onMenuAction(params: fileManagerService.MenuActionParams): Promise<void> {
    console.info("MyExtensionAbility onMenuAction");
    return Promise.resolve();
  }
}
```

#### notifyBadgeChange

notifyBadgeChange(params: BadgeChangeNotify): void

Notifies the file manager of badge changes. This API is called when the file badge changes (for example, the file status is updated). The maximum size of data that can be pushed at a time is 200 KB. The file manager app listens for badge information in the specified directory.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [BadgeChangeNotify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#badgechangenotify) | Yes | Badge change notification parameter. |

**Example:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';

export default class MyExtensionAbility extends FileManagerExtensionAbility {

  // Implement a custom method to notify the file manager app that file badges need to be updated.
  sendFileStateChangeMsg() {
    this.notifyBadgeChange({
      badges: [
        { uri: 'file://docs/storage/Users/currentUser/Documents/example.txt', icon: String($r('app.media.add').id) }
      ]
    });
  }
}
```

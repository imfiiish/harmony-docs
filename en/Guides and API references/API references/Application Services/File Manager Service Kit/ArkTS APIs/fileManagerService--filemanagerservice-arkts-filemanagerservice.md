---
title: "fileManagerService"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice
fileName: filemanagerservice-arkts-filemanagerservice
lang: en
section: "Guides and API references > API references > Application Services > File Manager Service Kit > ArkTS APIs"
updated: "2026-12-02 11:54:52"
---
# fileManagerService

The **fileManagerService** module provides the capabilities of moving files to the recycle bin, obtaining file icons, and parsing file shortcuts.

**Since:** 5.0.5(17)

#### Modules to Import

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
```

#### fileManagerService.deleteToTrash

deleteToTrash(uri: string): Promise<string>

Asynchronously moves a file to the recycle bin and returns the path after the file is moved. This API uses a promise to return the result.

For details about how to use the **uri** parameter in this API, please refer to [Document URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-file-uri-intro#document-uri).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Core

**Since:** 5.0.5(17)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uri | string | Yes | URI of the file to be deleted. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the URI of the file in the recycle bin. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-errorcode).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. |
| 1014000001 | Operation not permitted. |
| 1014000002 | No such file or directory. |
| 1014000003 | No space left on device. |
| 1014000004 | System inner fail. |

**Sample code:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function deleteFile() {
  // A built-in storage directory is used as an example.
  // targetUri in the sample code indicates the URI of the file in the Download directory.
  // Perform development based on the obtained URI and ensure that you have the read and write permissions on the file.
  let targetUri: string = "file://docs/storage/Users/currentUser/Download/1.txt";
  try {
    let trashUri: string = await fileManagerService.deleteToTrash(targetUri);
    console.info("trashUri: " + trashUri);
  } catch (err) {
    let error: BusinessError = err as BusinessError;
    console.error("delete failed, errCode:" + error.code + ", errMessage:" + error.message);
  }
}
```

#### fileManagerService.getFileIconSync

getFileIconSync(fileType: string): string | Resource

Obtains the file icon based on the file type.

**Required permissions:** ohos.permission.GET_FILE_ICON

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Core

**Since:** 5.0.5(17)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fileType | string | Yes | UTD-ID corresponding to the file type. For details, please refer to [Icon Format Description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-iconformat). |

**Returns:**

| Type | Description |
| --- | --- |
| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Base64 code or resource object of the file icon. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-errorcode).

| ID | Error Message |
| --- | --- |
| [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied) | Permission denied. |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified. 2.Incorrect parameter types. 3.Parameter verification failed. |
| 1014000004 | System inner fail. |

**Sample code:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { uniformTypeDescriptor } from '@kit.ArkData';

@Entry
@Component
struct Index {
  @State fileIcon: string | Resource = '';

  private getFileIconByFileExtension(filenameExtension: string): void {
    try {
      // 1. Obtain the UTD-ID of the file type based on the file name extension.
      let typeId: string = uniformTypeDescriptor.getUniformDataTypeByFilenameExtension(filenameExtension);
      // 2. Call getFileIconSync to obtain the file icon based on the UTD-ID.
      this.fileIcon = fileManagerService.getFileIconSync(typeId);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      console.error('getFileIconByFileExtension failed with err: ' + JSON.stringify(err));
    }
  }

  build() {
    RelativeContainer() {
      Column() {
        Image(this.fileIcon)
          .height(88)
          .border({ width: 1, radius: 6 })
        Button('Update FileIcon')
          .onClick(() => {
            // The TXT format is used as an example.
            this.getFileIconByFileExtension('.txt');
          })
      }
    }
    .height('100%')
    .width('100%')
  }
}
```

#### fileManagerService.getFileIcon

getFileIcon(fileType: string): Promise<string | Resource>

Obtains the file icon based on the file type. This API uses a promise to return the result.

**Required permissions:** ohos.permission.GET_FILE_ICON

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Core

**Since:** 5.0.5(17)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fileType | string | Yes | UTD-ID corresponding to the file type. For details, please refer to [Icon Format Description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-iconformat). |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource)> | Promise used to return the Base64 code or resource object of the file icon. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-errorcode).

| ID | Error Message |
| --- | --- |
| [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied) | Permission denied. |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified. 2.Incorrect parameter types. 3.Parameter verification failed. |
| 1014000004 | System inner fail. |

**Sample code:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { uniformTypeDescriptor } from '@kit.ArkData';

@Entry
@Component
struct Index {
  @State fileIcon: string | Resource = '';

  private getFileIconByFileExtension(filenameExtension: string): void {
    try {
      console.info('getFileIconByFileExtension');
      // 1. Obtain the UTD-ID of the file type based on the file name extension.
      let typeId: string = uniformTypeDescriptor.getUniformDataTypeByFilenameExtension(filenameExtension);
      // 2. Call getFileIcon to obtain the file icon based on the UTD-ID.
      fileManagerService.getFileIcon(typeId).then((retIcon: string | Resource) => {
        this.fileIcon = retIcon;
      });
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      console.error('getFileIconByFileExtension failed with err: ' + JSON.stringify(err));
    }
  }

  build() {
    RelativeContainer() {
      Column() {
        Image(this.fileIcon)
          .height(88)
          .border({ width: 1, radius: 6 })
        Button('Update FileIcon')
          .onClick(() => {
            // The TXT format is used as an example.
            this.getFileIconByFileExtension('.txt');
          })
      }
    }
    .height('100%')
    .width('100%')
  }
}
```

#### fileManagerService.parseShortcut

parseShortcut(linkUri: string): Promise<string>

Parses the URI of a shortcut file to obtain the URI of the original file. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Core

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| linkUri | string | Yes | URI of a shortcut file. The caller must have the read permission on the file. For details, please refer to [Document URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-file-uri-intro#document-uri). The URI extension of a shortcut file must be .hlink. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the URI of the original file. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-errorcode).

| ID | Error Message |
| --- | --- |
| 1014000002 | No such file or directory. |
| 1014000005 | Invalid shortcut file. |

**Sample code:**

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  @State linkUri: string = '';
  @State parseResult: string = '';
  private scroller: Scroller = new Scroller();

  build() {
    Stack() {
      Column() {
        List({ scroller: this.scroller }) {
          ListItem() {
            Column() {
              Text ("Parse a shortcut.")
                .fontSize('30fp')
                .fontWeight(FontWeight.Bold)
                .margin({ top: 20 })
                .alignRules({
                  center: { anchor: '__container__', align: VerticalAlign.Center },
                  middle: { anchor: '__container__', align: HorizontalAlign.Center }
                })
              TextInput({
                placeholder: 'Enter the URI of the shortcut to be parsed (for example, file://docs/storage/Users/currentUser/Documents/1.jpg.hlink).'
              })
                .width('90%')
                .margin({ top: 20 })
                .alignRules({
                  center: { anchor: '__container__', align: VerticalAlign.Center },
                  middle: { anchor: '__container__', align: HorizontalAlign.Center }
                })
                .onChange((value: string) => {
                  this.linkUri = value;
                })
              Button ("Parse Shortcut", { type: ButtonType.Normal })
                .backgroundColor(0x317aff)
                .width('90%')
                .height(40)
                .margin({ top: 20 })
                .onClick(async () => {
                  const linkUri: string = this.linkUri;
                  let targetUri: string = '';
                  try {
                    targetUri = await fileManagerService.parseShortcut(linkUri);
                    console.info('parseShortcut success, linkUri:' + linkUri + ', targetUri:' + targetUri);
                    this.parseResult = 'Shortcut parsed successfully. Original file URI: ' + targetUri;
                  } catch (err) {
                    let error: BusinessError = err as BusinessError;
                    console.error('parseShortcut failed, errCode:' + error.code + ', errMessage:' + error.message);
                    this.parseResult = 'errCode:' + error.code + ', errMessage:' + error.message;
                  }
                })
              Row() {
                Text('Parsing result:')
                  .textAlign(TextAlign.Start)
                  .margin({ top: 20 })
                  .fontSize('25fp')
                Text(this.parseResult)
                  .textAlign(TextAlign.Start)
                  .margin({ top: 20 })
                  .fontSize('25fp')
              }
            }
          }
          .width('100%')
        }
        .height('100%')
        .width('100%')
        .padding({left: 10, right: 10})
      }
    }
    .align(Alignment.BottomEnd)
  }
}
```

#### FileBadge

File badge information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the file associated with the badge. |
| icon | string | No | No | Icon resource ID of the badge. |

#### QueryBadgesParams

Badge query parameter. The badge is queried when the file manager app enters the directory.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dirUri | string | No | No | URI of the directory accessed by the user. |
| files | string[] | No | Yes | List of file URIs in a directory. |

#### QueryBadgesResult

Badge query result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isMemberOf | boolean | No | No | Indicates whether **FileManagerExtensionAbility** needs to manage and display file badges. **true**: The file manager app needs to display the custom badge. **false**: The file manager app does not need to display the custom badge. |
| badges | [FileBadge](#filebadge)[] | No | Yes | List of badges matching the file. When **isMemberOf** is set to **false**, this parameter is left empty. |

#### ObserveDirectoryParams

Parameters for the file manager to enter the specified directory.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dirUri | string | No | No | URI of the directory accessed by the user when opening the file manager. |

#### MenuConfig

Menu item configuration.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| icon | string | No | No | Menu item icon resource. |
| description | string | No | No | Menu item description text. |
| menuId | number | No | No | Unique ID of a menu item. |
| submenu | [MenuConfig](#menuconfig)[] | No | No | Submenu configuration list (up to three levels). |

#### QueryMenuParams

Parameters for querying a menu when it is right-clicked.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dirUri | string | No | No | URI of the current directory. |
| files | string[] | No | Yes | URI list of selected files. An empty array or an empty value indicates the right-click on a blank area. |

#### MenuActionParams

Menu click action parameter.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| menuId | number | No | No | ID of the clicked menu item. |
| dirUri | string | No | No | URI of the current directory. |
| files | string[] | No | No | URI list of selected files. An empty array indicates the right-click on a blank area. |

#### BadgeChangeNotify

Badge change notification. The app proactively pushes badge updates to the file manager.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.FileManagement.FileManagerService.Extension

**Since:** 26.0.1

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| badges | [FileBadge](#filebadge)[] | No | No | List of updated badges. The file manager replaces the old badge of the extension in the directory. |

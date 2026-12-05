---
title: "Moving a File to the Recycle Bin"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/filemanagerservice-deletetotrash
fileName: filemanagerservice-deletetotrash
lang: en
section: "Guides and API references > Guides > Application Services > File Manager Service Kit"
updated: "2026-12-02 11:48:11"
---
# Moving a File to the Recycle Bin

#### Use Cases

Move a file in the public directory to the recycle bin.

#### API Description

| API | Description |
| --- | --- |
| [deleteToTrash](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#filemanagerservicedeletetotrash)(uri: string): Promise<string> | Moves a specified file to the recycle bin and returns the URI of the file in the recycle bin. This API returns the result asynchronously through a promise. |

#### Sample Code

1. Import the File Manager Service Kit module and other related modules.

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

1. Move a specified file to the recycle bin.

```
private async deleteFile(targetUri: string) {
// The following uses a file in the Download directory of the built-in storage directory as an example. You can set targetUri to file://docs/storage/Users/currentUser/Download/1.txt.
// Perform development based on the actual URI and ensure that you have the read and write permissions on the file.
  try {
    let trashUri: string = await fileManagerService.deleteToTrash(targetUri);
    console.info('trashUri: ' + trashUri);
  } catch (err) {
    let error: BusinessError = err as BusinessError;
    console.error('delete failed, errCode:' + error.code + ', errMessage:' + error.message);
  }
}
```

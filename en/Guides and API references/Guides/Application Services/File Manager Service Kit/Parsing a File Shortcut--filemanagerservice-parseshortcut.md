---
title: "Parsing a File Shortcut"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/filemanagerservice-parseshortcut
fileName: filemanagerservice-parseshortcut
lang: en
section: "Guides and API references > Guides > Application Services > File Manager Service Kit"
updated: "2026-12-02 11:48:18"
---
# Parsing a File Shortcut

Since version 6.1.0(23), the file shortcut parsing function is supported.

#### Use Cases

Parse a shortcut file to obtain the URI of the original file. This function is often used when an app needs to open the original file through the shortcut file.

#### API Description

| API | Description |
| --- | --- |
| [parseShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#filemanagerserviceparseshortcut)(linkUri: string): Promise<string> | Parses the URI of a shortcut file to obtain the URI of the original file. This API returns the result asynchronously through a promise. |

#### Sample Code

1. Import the File Manager Service Kit module and other related modules.

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

1. Parse the URI of a shortcut file to obtain the URI of the original file.

```
private async getTargetUriByLinkUri(linkUri: string): Promise<string> {
  // linkUri in the sample code indicates the URI of a shortcut file, with the .hlink extension.
  // For example, linkUri can be set to file://docs/storage/Users/currentUser/Documents/1.jpg.hlink.
  // Perform development based on the actual URI and ensure that you have the read and write permissions on the file.
  try {
    let targetUri: string = await fileManagerService.parseShortcut(linkUri);
    console.info('targetUri is: ' + targetUri);
    return targetUri;
  } catch (err) {
    let error: BusinessError = err as BusinessError;
    console.error('parse shortcut failed, errCode:' + error.code + ', errMessage:' + error.message);
  }
  return '';
}
```

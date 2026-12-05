---
title: "File Opening"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-virusremediation-open
fileName: enterprisethreatprotection-virusremediation-open
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit > Virus Detection And Handling"
updated: "2026-12-02 11:53:05"
---
# File Opening

#### Basic Concepts

The file opening API provides a dedicated interface for security protection apps to obtain a file descriptor (FD).

#### Use Cases

When a security protection app (such as a virus scanning or malware detection app) needs to perform a security scanning on files on a device, a target file may be located outside the app sandbox and the app may not have direct read permission. In this case, the file opening API can be used to obtain the FD of the target file, enabling the security protection app to access and scan the file normally, thereby ensuring the overall security of the device.

#### API Description

For details about this API, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#openfile).

| API | Description |
| --- | --- |
| openFile(path: string): Promise<number> | Obtains the FD of a file in a specified path. |

#### Development Procedure

1. Import the required modules.
  ```
   // Import the enterprise threat protection module and file I/O module.
   import { virusRemediation } from '@kit.EnterpriseThreatProtectionKit';
   import { fileIo } from '@kit.CoreFileKit';
  ```
2. Call the [openFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#openfile) API to obtain the FD of a target file. The path parameter indicates the absolute path of a target file. Close the file after using the FD.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Obtain the file FD and view the printed result.
  function openFilePromise() {
    // Target file path. This path is used as an example. Replace it with the actual path specified by the user or pass it through a parameter.
    let targetFilePath: string = '/example/path/to/file.txt';
    virusRemediation.openFile(targetFilePath).then((fd: number) => {
      console.info(`Succeeded in opening file. Path: ${targetFilePath}, FD: ${fd}.`);
      // Close the file after using the FD.
      fileIo.closeSync(fd);
    }).catch((err: BusinessError) => {
      // Perform service processing based on the error code.
      if (err.code === 1023803001) {
        console.error('Access denied, please check if the file belongs to current user.');
      } else {
        console.error(`Failed to open file. Code: ${err.code}, message: ${err.message}.`);
      }
    });
  }
  ```

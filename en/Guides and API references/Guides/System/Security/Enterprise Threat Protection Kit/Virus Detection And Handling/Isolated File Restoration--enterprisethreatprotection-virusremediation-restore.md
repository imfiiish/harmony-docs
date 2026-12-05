---
title: "Isolated File Restoration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-virusremediation-restore
fileName: enterprisethreatprotection-virusremediation-restore
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit > Virus Detection And Handling"
updated: "2026-12-02 11:53:15"
---
# Isolated File Restoration

#### Basic Concepts

Isolated file restoration refers to restoring a file with a specified isolation ID from the isolation zone to its original storage path.

#### Use Cases

If a security protection app falsely identifies a normal file as a threat during scanning and isolates it, you can use the isolated file restoration API to restore the isolated file to its original path. This ensures the availability of normal service files and protects the integrity of user data and service continuity.

#### API Description

For details about this API, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#restoreisolatedfile).

| API | Description |
| --- | --- |
| restoreIsolatedFile(id: string): Promise<string> | Restores a file with a specified isolation ID and obtains the restoration path. |

#### Development Procedure

1. Import the required module.
  ```
  import { virusRemediation } from '@kit.EnterpriseThreatProtectionKit';
  ```
2. Call the [restoreIsolatedFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#restoreisolatedfile) API to restore a file with a specified isolation ID and obtain the restoration path. The** id** parameter is the unique identifier of an isolated file, which can be obtained by calling the [queryIsolatedFiles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#queryisolatedfiles) API.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Restore the file with specified isolation file ID and print the restored file path.
  function restoreFilePromise() {
    // Isolation ID of a file, which can be obtained by calling the queryIsolatedFiles() API.
    let isolatedFileId: string = 'example-id-12345';
    // Call the API to restore the isolated file with the specified ID.
    virusRemediation.restoreIsolatedFile(isolatedFileId).then((path: string) => {
      console.info(`Succeeded in restoring file. Restore path: ${path}, ID: ${isolatedFileId}.`);
    }).catch((err: BusinessError) => {
      // Perform service processing based on the error code.
      if (err.code === 1023802001) {
        console.error('Target file does not exist, please verify the file path.');
      } else if (err.code === 1023802002) {
        console.error('Path access denied, please check path permissions.');
      } else if (err.code === 1023802003) {
        console.error('File name conflict, please rename or delete the existing file.');
      } else {
        console.error(`Failed to restore file. Code: ${err.code}, message: ${err.message}.`);
      }
    });
  }
  ```

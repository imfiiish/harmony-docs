---
title: "Deletion of Isolated Files"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-virusremediation-remove
fileName: enterprisethreatprotection-virusremediation-remove
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit > Virus Detection And Handling"
updated: "2026-12-02 11:53:17"
---
# Deletion of Isolated Files

#### Basic Concepts

**Isolation zone**: a temporary zone in the system for storing files identified as threats.

Deletion of isolated files refers to the permanent deletion of files from the isolation zone.

#### Use Cases

As the number of files in the isolation zone increases and the disk space usage continues to grow, you can call the API for deleting isolated files to delete isolated files. This ensures efficient utilization of system resources and continuous maintenance of protection performance.

#### API Description

For details about this API, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#removeisolatedfile).

| API | Description |
| --- | --- |
| removeIsolatedFile(id: string): Promise<void> | Deletes a file with a specified isolation ID. A deleted file cannot be recovered. |

#### Development Procedure

1. Import the required module.
  ```
  import { virusRemediation } from '@kit.EnterpriseThreatProtectionKit';
  ```
2. Call the [removeIsolatedFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#removeisolatedfile) API to delete a file with a specified isolation ID. The** id** parameter is the unique identifier of an isolated file, which can be obtained by calling the [queryIsolatedFiles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#queryisolatedfiles) API.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Delete a file with a specified isolation ID.
  function removeIsolatedFilePromise() {
    // Isolation ID of a file, which can be obtained by calling the queryIsolatedFiles() API.
    let isolatedFileId: string = 'example-id-12345';
    virusRemediation.removeIsolatedFile(isolatedFileId).then(() => {
      console.info('Succeeded in removing isolated file.');
    }).catch((err: BusinessError) => {
    // Perform service processing based on the error code.
      if (err.code === 1023806001) {
        console.error('Database error, please retry or contact support.');
      } else if (err.code === 1023804003) {
        console.error('Invalid isolation ID, please verify the ID exists.');
      } else {
        console.error(`Failed to remove isolated file. Code: ${err.code}, message: ${err.message}.`);
      }
    });
  }
  ```

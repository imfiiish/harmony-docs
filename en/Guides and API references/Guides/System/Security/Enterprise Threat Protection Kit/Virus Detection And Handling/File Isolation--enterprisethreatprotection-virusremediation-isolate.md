---
title: "File Isolation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-virusremediation-isolate
fileName: enterprisethreatprotection-virusremediation-isolate
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit > Virus Detection And Handling"
updated: "2026-12-02 11:53:12"
---
# File Isolation

#### Basic Concepts

File isolation refers to the process of transferring detected threat files to a secure isolation zone.

#### Use Cases

After a security protection app detects malicious files such as viruses and Trojan horses, it can use the file isolation API to transfer the malicious files to the secure isolation zone for isolation.

#### API Description

For details about this API, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#isolatethreatfile).

| API | Description |
| --- | --- |
| isolateThreatFile(path: string): Promise<string> | Isolates a file in a specified path and obtains the isolation ID. |

#### Development Procedure

1. Import the required module.
  ```
  import { virusRemediation } from '@kit.EnterpriseThreatProtectionKit';
  ```
2. Call the [isolateThreatFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#isolatethreatfile) API to securely isolate malicious files. The path parameter indicates the absolute path of a target file.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Isolate the file and print the isolation ID of the isolated file.
  function isolateFilePromise() {
    // Path to the malicious file. This path is used as an example. Replace it with the actual file path.
    let maliciousFilePath: string = '/data/service/el2/test/test.txt';
    virusRemediation.isolateThreatFile(maliciousFilePath).then((id: string) => {
      console.info(`Succeeded in isolating file. Path: ${maliciousFilePath}, ID: ${id}.`);
    }).catch((err: BusinessError) => {
    // Perform service processing based on the error code.
      if (err.code === 1023804001) {
        console.error('Invalid file type, only single files are supported.');
      } else if (err.code === 1023804002) {
        console.error('Application bundle path detected, please uninstall the app or disable running.');
      } else {
        console.error(`Failed to isolate file. Code: ${err.code}, message: ${err.message}.`);
      }
    });
  }
  ```

---
title: "Isolation Query"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-virusremediation-query
fileName: enterprisethreatprotection-virusremediation-query
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit > Virus Detection And Handling"
updated: "2026-12-02 11:53:18"
---
# Isolation Query

#### Basic Concepts

The isolation query API helps a security protection app obtain the list of files it has currently isolated under a user.

#### Use Cases

When a security protection app is updated or uninstalled, the isolation information originally stored in the app database may be lost. In this case, you can use the isolation query API to enable the security protection app to quickly obtain the isolated file information under the current user, facilitating the restoration and deletion of isolated files.

#### API Description

For details about this API, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#queryisolatedfiles).

| API | Description |
| --- | --- |
| queryIsolatedFiles(callback: [QueryCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#querycallback), batchNum?: number): void | Obtains information about isolated files. |

#### Development Procedure

1. Import the required module.
  ```
  import { virusRemediation } from '@kit.EnterpriseThreatProtectionKit';
  ```
2. Declare **queryCallback** and call [queryIsolatedFiles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#queryisolatedfiles) to obtain information about isolated files.
  ```
  function startQueryTask() {
    // Callback for querying information about isolated files.
    let onQuery: (files: virusRemediation.IsolatedFileInfo[]) => void = (files: virusRemediation.IsolatedFileInfo[]) => {
      files.forEach((value: virusRemediation.IsolatedFileInfo, index: number) => {
        console.info(`Succeeded in getting isolated file, file id: ${value.id}.`);
      })
    };
    // Notification indicating that the query of isolated file information is complete.
    let onComplete: () => void = () => {
      console.info(`Query completed`);
    };
    // Error report for querying isolated file information.
    let onError: (code: number, message: string) => void = (code: number, message: string) => {
      console.error(`Query error, error code: ${code}, message: ${message}`);
    }
    let queryCallback: virusRemediation.QueryCallback = {
      onQuery: onQuery,
      onComplete: onComplete,
      onError: onError
    };
    try {
      virusRemediation.queryIsolatedFiles(queryCallback);
    } catch (error) {
      console.error(`Failed to get isolated file. Error: ${error}`);
    }
  }
  ```

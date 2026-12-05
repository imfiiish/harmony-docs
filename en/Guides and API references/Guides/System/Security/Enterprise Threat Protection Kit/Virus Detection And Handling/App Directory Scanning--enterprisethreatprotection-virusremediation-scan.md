---
title: "App Directory Scanning"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-virusremediation-scan
fileName: enterprisethreatprotection-virusremediation-scan
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit > Virus Detection And Handling"
updated: "2026-12-02 11:52:56"
---
# App Directory Scanning

#### Basic Concepts

The app direction scanning API enables security protection apps to obtain the app file list before scanning.

#### Use Cases

Due to app sandbox restrictions, security protection apps may fail to obtain files of installed apps on a device. The app directory scanning API enables security protection apps to obtain the file list in an app package directory and app el2 data directory, facilitating threat analysis, scanning, and handling.

#### API Description

For details about this API, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#scanbundlefiles).

| API | Description |
| --- | --- |
| scanBundleFiles(type: [ScanTargetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#scantargettype), callback: [ScanCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#scancallback), bundleName?: string, batchNum?: number): void | Scans an app package directory or app EL2 data directory and returns the list of paths in the specified directory. |

#### Development Procedure

1. Import the required module.
  ```
  import { virusRemediation } from '@kit.EnterpriseThreatProtectionKit';
  ```
2. Declare **scanFileCallback** and call the [scanBundleFiles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#scanbundlefiles) API to obtain the list of files in the target directory. The **bundleName** parameter specifies the name of the app package to be scanned. If this parameter is left empty, files of all apps that can be scanned are returned.
  ```
  // Scan files in the directory based on the target type and print the scanning result.
  function startFileScanTask() {
    // Callback function for receiving the scanning result, which is used to process the list of file paths obtained through scanning.
    let onReceive: (paths: string[]) => void = (files: Array<string>) => {
      files.forEach((value: string, index: number) => {
        console.info(`Succeeded in getting file: ${value}.`);
      })
    };
    // Callback for the scanning completion notification.
    let onComplete: () => void = () => {
      console.info(`Scan completed`);
    };
    // Callback for the scanning error report.
    let onError: (code: number, message: string) => void = (code: number, message: string) => {
      console.error(`Scan error, error code: ${code}, message: ${message}`);
    }
    let scanFileCallback: virusRemediation.ScanCallback = {
      onReceive: onReceive,
      onComplete: onComplete,
      onError: onError
    };
    // Call the scanBundleFiles method to scan files in the app installation package directory and use the scanFileCallback API to process the result.
    try {
      virusRemediation.scanBundleFiles(virusRemediation.ScanTargetType.BUNDLE, scanFileCallback);
    } catch (error) {
      console.error(`Failed to scan bundle files. Error: ${error}`);
    }
  }
  ```

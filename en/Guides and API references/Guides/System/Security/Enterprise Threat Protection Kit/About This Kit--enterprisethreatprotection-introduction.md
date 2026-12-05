---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-introduction
fileName: enterprisethreatprotection-introduction
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit"
updated: "2026-12-02 11:52:39"
---
# About This Kit

Enterprise Threat Protection Kit provides a set of core capabilities for enterprise developers to build security protection apps, aiming to help upper-layer apps quickly build a complete device security protection solution. The core functions of this Kit include **file access and handling** and **process handling**. The file access and handling function scans files in a secure and efficient manner to identify potential threats, and then quarantine, restore, or delete the identified threat files, thereby effectively protecting data security on enterprise devices. The process handling function provides core capabilities for securely managing running processes. When a malicious or suspicious process is detected, this function helps security apps accurately terminate the threat process within the specified specifications, thereby cutting off the execution path of malicious code and preventing further damage to the system or data theft.

#### Use Cases

In file access and handling scenarios, you should allow security protection apps to scan files, identify threats, isolate threat files, restore falsely isolated threat files, clear threat files, and query isolated files to implement full-process protection from detection to handling. Specifically:

- File scanning and threat identification: Opens and scans files to identify potential threat files.
- Threat file isolation: Safely transfers detected threat files to the isolation zone.
- Restoration of falsely reported threat files: Restores files that were incorrectly identified as threats from the isolation zone to their original locations.
- Threat file deletion: Permanently deletes threat files from the isolation zone.
- Query of isolated files: Queries information about isolated files.

In process handling scenarios, third-party antivirus software can terminate processes within the specified specifications.

#### Constraints

#### Supported Countries/Regions

Currently, this kit is available only in the Chinese mainland.

#### Supported Devices

This kit applies only to PCs/2-in-1 devices.

#### File Access Restrictions

**Notice**

Access and handling operations are restricted by the app type. Ensure that your app is a debug app or an enterprise app.

Currently, the file access capability can scan only user data and necessary app package bodies. The following table lists the default directories for scanning.

| Directory | Description |
| --- | --- |
| User public directory | N/A |
| Cloud directory | You are advised to access only local files. You can use [Stat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#stat) to query file details. |
| External storage directory | N/A |
| App el2 data directory | For details about the directory, please refer to [Application Sandbox](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory). |
| App installation package directory | Only debug apps and enterprise apps are supported. |
| Network shared directory | N/A |
| Compatible app data directory | N/A |

#### File Handling Restrictions

| Directory | Description |
| --- | --- |
| User public directory | N/A |
| Cloud directory | Only local files can be handled. |
| External storage directory | This kit cannot handle files in external storage directories. You are advised to handle them by yourself. |
| App el2 data directory | For details about the directory, please refer to [Application Sandbox](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory). |
| App installation package directory | This kit cannot handle files in this directory. You are advised to handle them by app. You can use [addDisallowedRunningBundlesSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanageradddisallowedrunningbundlessync) to add apps to a forbidden app list. Apps added to the forbidden app list cannot run under the current or specified user. Alternatively, uninstall the app using [bundleManager.uninstall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-bundlemanager#bundlemanageruninstall). |
| Network shared directory | This kit cannot handle files in this type of directories. You are advised to handle them by yourself. |
| Compatible app data directory | N/A |

#### Process handling restrictions

The process handling function cannot handle system processes.

#### Emulator Support

This kit is not supported on the emulator.

---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction
fileName: dataguard-introduction
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit"
updated: "2026-12-02 11:52:39"
---
# About This Kit

Enterprise Data Guard Kit provides capabilities for [mobile device management (MDM)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit) apps to identify key information asset (KIA) files and prevent their unauthorized outflow. By harnessing native sensitive data security management capabilities of HarmonyOS, it enables enterprises to construct a robust data leak prevention solution that ensures greater visibility, control, and traceability of data assets and implements the enterprise recovery key management function.

Currently, Enterprise Data Guard Kit provides two types of capabilities: hierarchical file management and enterprise recovery key management.

#### Use Cases

- Enterprise Data Guard Kit provides the file scanning and grading function. Enterprise apps can capture scanned file content, parse and recognize the data, and assign a security grade to the file, building an enterprise-grade asset map.
- Enterprise Data Guard Kit provides flexible control policy configurations, allowing enterprises to establish tiered control over files and manage permissions to send sensitive files to external recipients.
- Enterprise Data Guard Kit prohibits unauthorized activities, such as sending sensitive files to external recipients, and applies watermark protection for opened files based on predefined policies and a list of sensitive files.
- Enterprise Data Guard Kit provides the capability of managing enterprise recovery keys.

#### Constraints

#### Access Restriction

Hierarchical file management currently supports only file scanning and grading capabilities for user data. File scanning is restricted to subdirectories within the default directory range. In addition, the functions of [obtaining a file URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-get-file-url), [deleting a file from a specified path](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-delete-file), and [opening a file](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-openfile) in write-only mode are applicable only to absolute paths in the personal directory of a user.

| Directory | Description |
| --- | --- |
| /data/service/el2/ /data/app/el1/bundle/public/ /mnt/hmdfs/ /data/app/el1/ /data/app/el2/ /data/app/el3/ /data/app/el4/ /data/app/el5/ | Subdirectories within the default directory range. For details about the mapping between file paths and physical (real) paths and the differences between encryption levels, please refer to [Mappings Between Application Sandbox Paths and Physical Paths](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory#mappings-between-application-sandbox-paths-and-physical-paths) and [Obtaining and Modifying Encryption Levels](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#obtaining-and-modifying-encryption-levels). |
| /data/service/el2/{account_id}/hmdfs/account/files/ | Personal data directory of a specific user. |

#### Supported Countries and Regions

Currently, this kit is available only in the Chinese mainland.

#### Supported Devices

Currently, only PCs/2-in-1 devices are supported. The following table lists the details.

| Device Type | Device Model |
| --- | --- |
| PC/2in1 | Qingyun series |

- Hierarchical file management:
  Since API version 26.0.0, you can use the [fileGuard.isFileGuardSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#isfileguardsupported) API to check whether the current device supports hierarchical file management.
- Enterprise recovery key:
  1. Since API version 26.0.0, you can use the recoveryKey.isRecoveryKeySupported API to check whether the current device supports using a recovery key to decrypt data.
  2. Since API version 26.0.0, you can use the recoveryKey.isRecoveryKeyForResettingPinSupported API to check whether the current device supports using a recovery key to reset the screen lock password.
  3. Since API version 26.0.0, you can use the recoveryKey.isDataVolumeRecoveryKeySupported API to check whether the current device supports the data disk recovery key.

#### Emulator Support

Currently, this kit is not supported on the Emulator.

---
title: "Sharing an Application File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-app-file
fileName: share-app-file
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Application Files"
updated: "2026-12-02 11:50:01"
---
# Sharing an Application File

An application can share a file with another application based on the uniform resource identifier (URI) of the file.

#### Using startAbility to Start a File Application

Based on the sharing method of [file picker (startAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/file-processing-apps-startup), an app can share a single file and grant read-only or read/write permissions to other apps through the [wantConstant.Flags API of ohos.app.ability.wantConstant](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantconstant#flags). The receiving app can open the URI through [fileIo.open](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioopen) and perform read/write operations.

#### Shareable Application Directories

| Application Sandbox Path | Description |
| --- | --- |
| /data/storage/el1/base | Encrypted database directory under **/el1**. |
| /data/storage/el2/base | Encrypted database directory under **/el2**. |
| /data/storage/el2/distributedfiles | Distributed data directory with an account under **el2/**. |

#### File URI Specifications

The file URIs are in the following format:

file://<bundleName>/<path>

- **file**: indicates a file URI.
- bundleName: specifies the owner of the file, that is, the application that shares the file.
- path: specifies the application sandbox path of the file.

- URI processing involves encoding and decoding. The system cannot guarantee the availability of the URI address that an application combines by itself.
- You are advised to use the APIs provided by the system to obtain URIs, for example, getUriFromPath().

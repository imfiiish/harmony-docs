---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-preview
fileName: errorcode-preview
lang: en
section: "Guides and API references > API references > Application Services > Preview Kit > ArkTS APIs"
updated: "2026-12-02 11:55:02"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1017220001 Internal Failure

**Error Message**

Internal failure.

**Error Description**

An unknown internal error is returned when the API is called.

**Possible Causes**

An undefined error is returned due to a system processing exception. This error code is also returned on unsupported devices and emulators.

**Solution**

Create the service again or try again after a period of time and perform related logic judgment. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1017220002 Service Unavailable

**Error Message**

Service unavailable.

**Error Description**

An error occurred during IPC service processing.

**Possible Causes**

The system processing is abnormal, for example, system service restart or IPC exceptions.

**Solution**

Create the service again or try again after a period of time and perform related logic judgment. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1017220003 The Number of Added Files Exceeds the Upper Limit

**Error Message**

The number of files exceeds the upper limit.

**Error Description**

The number of added files exceeds the upper limit.

**Possible Causes**

1. The [openFileBoost.addFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts-openfileboost-api#openfileboostaddfiledeprecated) API is called to add a file without calling the [on('filePreloadStateChanged')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts-openfileboost-api#openfileboostonfilepreloadstatechangeddeprecated) API first.
2. The number of files added by calling the [openFileBoost.addFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts-openfileboost-api#openfileboostaddfiledeprecated) API is too large. (Currently, a maximum of 50 files can be added.)

**Solution**

1. Ensure that the [openFileBoost.addFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts-openfileboost-api#openfileboostaddfiledeprecated) API is called after the [on('filePreloadStateChanged')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts-openfileboost-api#openfileboostonfilepreloadstatechangeddeprecated) API is called.
2. Delete the listener for the preloading status of a file by calling the [openFileBoost.removeFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts-openfileboost-api#openfileboostremovefiledeprecated) API and try again.

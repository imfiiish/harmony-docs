---
title: "DeviceVerify"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-deviceverify
fileName: errorcode-devicesecurity-deviceverify
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > ArkTS APIs > ArkTS API Error Codes"
updated: "2026-12-02 12:02:06"
---
# DeviceVerify

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 201 Permission Verification Failed

**Message**

has no permission.

**Symptom**

Permission verification failed.

**Possible causes**

The required Device Security service has not been enabled for the HAP.

**Solution**

1. Enable the DeviceVerify switch in AppGallery Connect by referring to [Enabling Device Security Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-deviceverify-activateservice).
2. [Request a new debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-debugprofile-0000001914423102), and use it as the signature file of the project to try again.

#### 1003300005 Internal Error

**Message**

internal error. Possible causes: 1. IPC communication failed; 2. Memory operation error; 3. Access device certificate failed.

**Symptom**

Internal error.

**Possible causes**

An exception occurred when other system APIs are called in the API execution process.

**Solution**

Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1003300006 An Exception Occurred When Accessing the Cloud Server

**Message**

access cloud server fail.

**Symptom**

An exception occurred when accessing the cloud server.

**Possible causes**

The device is not connected to the network or the network is unstable.

**Solution**

If the device is not connected to the network, connect to the network and try again. If it is already connected, the network may be unstable. Please try again.

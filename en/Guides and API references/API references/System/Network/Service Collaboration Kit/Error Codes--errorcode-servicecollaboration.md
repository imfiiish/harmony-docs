---
title: "Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-servicecollaboration
fileName: errorcode-servicecollaboration
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit"
updated: "2026-12-02 12:00:29"
---
# Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1001202001 Process Canceled on the Remote Device

**Error Message**

The peer end cancels the operation.

**Error Description**

The calling of a device interconnectivity API is canceled by the callee.

**Possible Causes**

The calling is canceled by the remote device after the app on the remote device is started.

**Solution**

Perform function tests based on the correct process of using device interconnectivity.

#### 1001202002 Internal Error in the Collaboration Framework

**Error Message**

An error occurred within the collaborative framework.

**Error Description**

An internal error occurs in the collaboration framework.

**Possible Causes**

The calling is canceled after the app on the remote device is started.

**Solution**

Try again to use the device interconnectivity capability by tapping the device list. If the error persists after multiple attempts, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1001202003 Process Canceled on the Local Device

**Error Message**

The local end cancels the operation.

**Error Description**

The calling of a device interconnectivity API is canceled by the caller.

**Possible Causes**

The calling is canceled by the local device after the app on the remote device is started.

**Solution**

Perform function tests based on the correct process of using device interconnectivity.

#### 1001202004 Capability of Device Interconnectivity Started

**Error Message**

The device interconnectivity has been established.

**Error Description**

The capability of device interconnectivity is started.

**Possible Causes**

The capability of device interconnectivity is started.

**Solution**

This is a normal status code, and no operation is required.

#### 1001202005 All Images Have Been Sent Back

**Error Message**

All images have been successfully sent back.

**Error Description**

All images have been sent back.

**Possible Causes**

All images have been sent back.

**Solution**

This is a normal status code, indicating that all images have been sent back.

#### 1001202006 Multiple Images Are Being Sent Back.

**Error Message**

Multiple images are being sent back.

**Error Description**

Multiple images are being sent back.

**Possible Causes**

Multiple images are being sent back.

**Solution**

This is a normal status code, indicating that multiple images are being sent back.

#### 1001202007 The Number of Passed Custom Images Is Less Than or Equal to 0

**Error Message**

The number of input custom images is less than or equal to 0.

**Error Description**

The number of passed custom images is less than or equal to 0.

**Possible Causes**

The value of **canReceiveNumber** (number of custom images passed using [createCollaborationServiceMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationservice#createcollaborationservicemenuitems-1)) is less than or equal to **0**.

**Solution**

When using [createCollaborationServiceMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationservice#createcollaborationservicemenuitems-1), set **canReceiveNumber** (number of custom images) to a value ranging from 1 to 50.

#### 1001202015 Video Sent Back Successful

**Error Message**

All videos have been successfully sent back.

**Error Description**

All videos are successfully sent back.

**Possible Causes**

All videos have been successfully sent back.

**Solution**

This is a normal status code, indicating that all videos are successfully sent back.

#### 1001202016 Multiple Videos Are Being Sent Back

**Error Message**

Multiple videos are being sent back.

**Error Description**

Multiple videos are being sent back.

**Possible Causes**

Multiple videos are being sent back.

**Solution**

This is a normal status code, indicating that multiple videos are being sent back.

#### 1001202017 Failed to Send Back the Video Due to Memory Shortage

**Error Message**

Out of memory, video send back failed.

**Error Description**

Failed to send back the video due to memory shortage.

**Possible Causes**

Failed to send back the video due to memory shortage.

**Solution**

Analyze the memory and rectify the code logic.

#### 1028501001 IPC Exception

**Error Message**

IPC communication exception.

**Error Description**

IPC exception.

**Possible Causes**

A process exception has occurred on the system side.

**Solution**

[Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1028501002 Invalid Parameter

**Error Message**

Invalid parameter.

**Error Description**

Invalid parameter.

**Possible Causes**

The input parameter of the API is invalid.

**Solution**

Check whether the input parameter of the API method where the exception occurs is correct.

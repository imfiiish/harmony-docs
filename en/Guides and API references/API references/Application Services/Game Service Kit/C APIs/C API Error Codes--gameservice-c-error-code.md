---
title: "C API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-c-error-code
fileName: gameservice-c-error-code
lang: en
section: "Guides and API references > API references > Application Services > Game Service Kit > C APIs"
updated: "2026-12-02 11:54:59"
---
# C API Error Codes

This section describes only error codes related to Game Service Kit. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1010300001 Internal System Error

**Error Message**

System internal error.

**Error Description**

Internal system error.

**Possible Causes**

An internal error occurs in Game Service Kit.

**Solution**

[Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354579010004&keyWord=Game Service Kit). Huawei will get back to you as soon as possible.

#### 1010300002 Authentication Failure

**Error Message**

Auth failed.

**Error Description**

Authentication failure.

**Possible Causes**

The network connection is abnormal, or a parameter passed is invalid.

**Solution**

1. For the first sign-in on a device, check whether the network is properly connected.
2. Ensure that the parameters passed to the [HMS_GamePerformance_Init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) API are valid.

#### 1010300003 Invalid Request

**Error Message**

Invalid request.

**Error Description**

Invalid request.

**Possible Causes**

Other APIs are called when the initialization is not performed or fails.

**Solution**

Call the [HMS_GamePerformance_Init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) API first and ensure that the call is successful.

#### 1010300004 Invalid Parameter

**Error Message**

Parameter error.

**Error Description**

Invalid parameter.

**Possible Causes**

- The mandatory parameter is empty.
- Parameter verification failed.

**Solution**

Ensure that all mandatory parameters are passed and that the input parameters conform to the specifications.

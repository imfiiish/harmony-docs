---
title: "AntifraudPicker"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-antifraudpicker
fileName: errorcode-devicesecurity-antifraudpicker
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > ArkTS APIs > ArkTS API Error Codes"
updated: "2026-12-02 12:02:32"
---
# AntifraudPicker

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 201 Permission Verification Failed

**Message**

Permission denied.

**Symptom**

Permission verification failed.

**Possible causes**

The HAP has not obtained the **ohos.permission.USE_FRAUD_MESSAGES_PICKER**, **ohos.permission.USE_FRAUD_CALL_LOG_PICKER**, or **ohos.permission.USE_FRAUD_APP_PICKER** permission.

**Solution**

Only apps that meet the application scenario requirements can apply for these permissions. To use the fraudulent message picker in the fraudulent message reporting scenario, you need to apply for the **ohos.permission.USE_FRAUD_MESSAGES_PICKER** permission. To use the fraudulent call log picker in the fraudulent call reporting scenario, you need to apply for the **ohos.permission.USE_FRAUD_CALL_LOG_PICKER** permission. For details about how to apply for a restricted permission, please refer to [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).

#### 401 Parameter Check Failed

**Message**

Parameter error.

**Symptom**

Parameter check failed.

**Possible causes**

A mandatory parameter is missing, or the parameter type or specifications are invalid.

**Solution**

Make sure all the mandatory parameters are passed and the parameter types and specifications are valid.

#### 1017100001 Unknown Error

**Message**

Unknown error.

**Symptom**

Internal error.

**Possible causes**

An exception occurred when other system APIs are called in the API execution process.

**Solution**

Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1017100002 Unsupported Device Type

**Message**

The device type is not supported.

**Symptom**

The device type is not supported.

**Possible causes**

The device is not a phone or tablet.

**Solution**

Use a phone or tablet to send the request again.

#### 1017600001 Unknown Error

**Message**

Unknown error.

**Symptom**

An internal error occurred in the fraudulent app picker.

**Possible causes**

An exception occurred when other system APIs are called in the API execution process.

**Solution**

Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1017600002 Unsupported Device Type

**Message**

The device type is not supported.

**Symptom**

The device type is not supported by the fraudulent app picker.

**Possible causes**

The device is not a phone or tablet.

**Solution**

Use a phone or tablet to send the request again.

#### 1017600003 Parameter Check Failed

**Message**

Parameter verification failed.

**Symptom**

Failed to check the AntifraudPicker API parameters.

**Possible causes**

A mandatory parameter is missing, or the parameter type or specifications are invalid.

**Solution**

Make sure all the mandatory parameters are passed and the parameter types and specifications are valid.

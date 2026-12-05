---
title: "Universal Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal
fileName: errorcode-universal
lang: en
section: "Guides and API references > API references > API Reference Overview"
updated: "2026-12-02 11:53:37"
---
# Universal Error Codes

#### 201 Permission Denied

**Error Message**

Permission verification failed. The application does not have the permission required to call the API.

**Description**

This error code is reported when permission verification fails.

**Possible Causes**

The application calls an API without the required permission.

**Solution**

Check the permission required to call the API and make sure the application has the permission.

#### 202 Permission Verification Failed for Calling a System API

**Error Message**

Permission verification failed. A non-system application calls a system API.

**Description**

This error code is reported when a non-system application failed the permission verification.

**Possible Causes**

The API called by the application is a system API.

**Solution**

Check whether any system API is called. Delete it if any.

#### 203 System Function Prohibited by Enterprise Management Policies

**Error Message**

This function is prohibited by enterprise management policies.

**Description**

The enterprise management policies do not allow the use of this system function.

**Possible Causes**

You attempted to operate a system function that has been disabled by the device management application.

**Solution**

Use [getDisallowedPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-restrictions#restrictionsgetdisallowedpolicydeprecated) to check whether the system function is disabled, and use [setDisallowedPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-restrictions#restrictionssetdisallowedpolicydeprecated) to remove the disabled state.

#### 401 Parameter Check Failed

**Error Message**

Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed.

**Description**

1. A mandatory parameter is left unspecified.
2. A parameter type is incorrect.
3. Parameter verification failed. Regardless of whether the API is synchronous or asynchronous, this type of error is generally thrown in synchronous mode.

**Possible Causes**

1. A mandatory parameter is not passed.
2. A parameter type is incorrect (Type Error).
3. The number of parameters is incorrect (Argument Count Error).
4. A null parameter is incorrect (Null Argument Error).
5. A parameter format is incorrect (Format Error).
6. A value range is incorrect (Value Range Error).

**Solution**

Make sure all the mandatory parameters are passed in and the types of the passed-in parameter are valid. If parameter verification fails, read the parameter specifications and locate the fault based on the possible causes.

#### 801 API Not Supported

**Error Message**

Capability not supported. Failed to call the API due to limited device capabilities.

**Description**

The device does not support this API. Therefore, it cannot be called properly.

**Possible Causes**

The device supports Syscap associated with the API but does not support the API itself.

**Solution**

Do not use this API on the device. Alternatively, implement conditional checks in the code to mitigate the effects of the application running across various devices, particularly under abnormal circumstances.

#### 804 The API Is Not Supported on the Emulator

**Error Message**

The capability is not supported on the emulator at this time.

**Description**

This API is not currently supported on the emulator. Perform debugging on a real device instead.

**Possible Causes**

1. This API is not yet implemented on the emulator and will be supported in a future version.
2. This API involves hardware interaction, which cannot be simulated on the emulator.

**Solution**

Calling the API on a real device does not return error code 804. You do not need to handle this error code in production code. Perform debugging on a real device instead.

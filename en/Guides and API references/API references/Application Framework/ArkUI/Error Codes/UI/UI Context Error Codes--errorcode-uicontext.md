---
title: "UI Context Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-uicontext
fileName: errorcode-uicontext
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > UI"
updated: "2026-12-02 11:58:22"
---
# UI Context Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 190001 Invalid UIContext Object

**Error Message**

The uiContext is invalid.

**Description**

This error code is reported when an invalid UIContext object is detected.

**Possible Causes**

The provided UIContext object is invalid.

**Solution**

Provide a valid UIContext object.

#### 190002 Invalid Callback Function

**Error Message**

The callback function is invalid.

**Description**

This error code is reported when an invalid callback function is detected.

**Possible Causes**

The type of callback function is incorrect.

**Solution**

Pass a non-empty callback function that conforms to the requirements of the API signature.

#### 100101 Invalid Negative Parameter Value

**Error Message**

The parameter value cannot be less than 0.

**Description**

This error code is reported when the provided parameter value falls below the minimum allowed threshold of 0.

**Possible Causes**

An invalid negative parameter value is provided.

**Solution**

Pass a parameter value greater than or equal to 0.

#### 100102 Incorrect Parameter Type

**Error Message**

The parameter value cannot be a floating-point number.

**Description**

This error code is reported when the API expects integer values but receives floating-point input.

**Possible Causes**

An integer is required, but a floating-point value is passed.

**Solution**

Pass integers as required.

#### 100103 Invalid Thread Context

**Error Message**

The function cannot be called from a non-main thread.

**Description**

This error code is reported when the function is incorrectly called from a non-main thread.

**Possible Causes**

The function is called from the non-main thread.

**Solution**

Call the function from the main thread.

#### 120007 Instance Not Exist

**Error Message**

The UIContext is not available.

**Description**

This error code is reported when the UIContext is unavailable.

**Possible Causes**

The passed instance is invalid, or the corresponding instance has been destroyed.

**Solution**

Provide a valid UIContext object.

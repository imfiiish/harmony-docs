---
title: "DataShare Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-datashare
fileName: errorcode-datashare
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > Error Codes"
updated: "2026-12-02 11:55:32"
---
# DataShare Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 15700000 Internal Error

**Error Message**

Inner error.

**Description**

Internal error.

**Possible Causes**

View the error log to determine the cause of the error. Possible causes include the following:

1. Abnormal internal state.
2. Incorrect use of APIs.
3. Incorrect permission configuration.
4. System errors, such as null pointers, insufficient memory, unexpected restart of data services, I/O errors, IPC exceptions, and JS engine exceptions.

**Solution**

1. Check whether a closed object is reused.
2. Check whether the APIs are called correctly. If not, apply necessary corrections.
3. Check whether the permission configuration is correct.
4. If the problem persists, ask the user to restart or update the application or upgrade the device version.

#### 15700011 URI Does Not Exist

**Error Message**

The URI does not exist.

**Description**

This error code is generated when a template fails to be added or deleted, or an incorrect URI or path is passed in when silent access is enabled or disabled.

**Possible Causes**

1. The input URI is incorrect.
2. The input URI is in incorrect format.

**Solution**

Obtain the correct URI.

#### 15700014 Incorrect Parameters for Shared Configuration

**Error Message**

The parameter format is incorrect or the value range is invalid.

**Description**

1. This error code is reported if the parameter format is incorrect.
2. This error code is reported if the value of the parameter exceeds the expected range.

**Possible Causes**

1. The URI length exceeds 256 bytes.
2. The value length of **proxyData** (proxy data configuration item) exceeds 4096 bytes.
3. The number of elements in the URI array passed by the API exceeds 32.
4. The number of elements in the **proxyData** array passed by the API exceeds 32.
5. URI format verification fails.

**Solution**

1. Check whether the length of a URI in the URI array or **proxyData** array exceeds 256 bytes.
2. Check whether the length of a value in the **proxyData** array exceeds 4096 bytes.
3. Check whether the number of elements in the URI array exceeds 32.
4. Check whether the number of elements in the **proxyData** array exceeds 32.
5. Check whether the URIs in the URI array or **proxyData** array passed in to the API meet the format verification:
  The fixed format of a URI is "datashareproxy://{bundleName}/{path}", where bundleName is the bundle name of the application that publishes the configuration, and path can be filled in arbitrarily.

#### 15700015 Access URI Permission Error

**Error Message**

No permission to access the data specified by the URI.

**Error description**

No permission to access the data specified by the URI.

**Possible Causes**

The permission required to access the specified data has not been requested.

**Solution**

Consult the data provider about the permission required to access the specified data.

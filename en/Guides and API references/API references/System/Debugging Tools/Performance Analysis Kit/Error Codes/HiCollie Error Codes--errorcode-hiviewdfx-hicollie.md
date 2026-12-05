---
title: "HiCollie Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-hiviewdfx-hicollie
fileName: errorcode-hiviewdfx-hicollie
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > Error Codes"
updated: "2026-12-02 12:01:50"
---
# HiCollie Error Codes

**Note:**

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 29800001 Failed to Obtain the System Service

**Error Message**

Wrong thread context. The function cannot be called from main thread.

**Description**

The API is called in the wrong thread.

**Possible Causes**

The API service cannot be called from the main thread.

**Solution**

Call the API from a non-main thread.

#### 29800002 Failed to Call the Remote API

**Error Message**

Remote call failed.

**Description**

The API fails to be called for the remote service.

**Possible Causes**

The service is not started or crashes.

**Solution**

Call the API again.

#### 29800003 Invalid Timer Name

**Error Message**

Invalid timer name.

**Description**

The timer name is invalid.

**Possible Causes**

The **name** is **nullptr** or points to an empty string.

**Solution**

Check the **name** parameter and ensure that it is neither a **nullptr** nor a pointer to an empty string.

#### 29800004 Invalid Timeout Value

**Error Message**

Invalid timeout value.

**Description**

The **timeout** value is invalid.

**Possible Causes**

The **timeout** value is **0**.

**Solution**

Check the **timeout** value and ensure that it is greater than 0.

#### 29800005 Incorrect Process Context

**Error Message**

Wrong process context.

**Description**

The process context is incorrect.

**Possible Causes**

The **appspawn** or **nativespawn** process is used to access the timer.

**Solution**

Do not access HiCollie in the **appspawn** and **nativespawn** processes.

#### 29800006 Incorrect Timer ID

**Error Message**

Wrong timer id output param.

**Description**

Invalid timer ID value parameter.

**Possible Causes**

- The integer pointer ID is nullptr.
- The number of concurrent tasks in the process that accesses the HiCollie timer reaches the maximum value 128.

**Solution**

- Check the ID and ensure that it is a non-null integer pointer.
- If the maximum limit is reached, reduce the calls to the hicollie detection mechanism elsewhere in the process and try again.

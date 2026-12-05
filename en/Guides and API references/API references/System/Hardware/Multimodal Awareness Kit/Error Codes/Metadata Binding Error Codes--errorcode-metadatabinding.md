---
title: "Metadata Binding Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-metadatabinding
fileName: errorcode-metadatabinding
lang: en
section: "Guides and API references > API references > System > Hardware > Multimodal Awareness Kit > Error Codes"
updated: "2026-12-02 12:01:24"
---
# Metadata Binding Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 32100001 File Creation Failed

**Error Message**

Internal handling failed.

**Description**

This error code is reported when file creation fails while an API of the metadata binding module is being called.

**Possible Cause**

The service is abnormal.

**Solution**

1. Retry the operation at a specified interval (for example, 1s) or at an exponential increase interval.
2. If the operation fails for three consecutive retries, return the original image.

#### 32100004 Subscription Failed

**Error Message**

Subscription Failed. Possible causes: 1. Abnormal system capability. 2. IPC communication abnormality. 3. Algorithm loading exception.

**Symptom**

This error code is reported if subscription fails when the **on** API of the **metadataBinding** module is called.

**Possible Cause**

Subscription to change events has failed.

**Procedure**

1. Retry the operation at a specified interval (for example, 1s) or at an exponential increase interval.
2. If the operation fails for three consecutive times, stop the retry.

#### 32100005 Unsubscription Failed

**Error Message**

Unsubscription Failed. Possible causes: 1. Abnormal system capability. 2. IPC communication abnormality.

**Symptom**

This error code is reported if unsubscription fails when the **off** API of the **metadataBinding** module is called.

**Possible Cause**

Unsubscription from change events has failed.

**Solution**

1. Retry the operation at a specified interval (for example, 1s) or at an exponential increase interval.
2. If the operation fails for three consecutive times, stop the retry.

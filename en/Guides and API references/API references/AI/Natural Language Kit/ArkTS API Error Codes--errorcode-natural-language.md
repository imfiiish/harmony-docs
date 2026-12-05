---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-natural-language
fileName: errorcode-natural-language
lang: en
section: "Guides and API references > API references > AI > Natural Language Kit"
updated: "2026-12-02 11:53:35"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 200 Running Timeout

**Message**

Run timed out, please try again later.

**Description**

Running timed out. Please try again.

**Possible causes**

1. There are a large number of requests.
2. The CPU or NPU usage on the current device is too high.
3. The memory of the current device is insufficient.

**Solution**

Restart the device or clear background services, wait for a while, and then try again.

#### 1011200001 Running Failure

**Message**

Failed to run, please try again.

**Description**

Running failed. Please try again.

**Possible causes**

The input does not meet the requirements, or the service is abnormal.

**Solution**

Wait for a period of time and try again. Perform related logical judgement.

#### 1011200002 Service Exception

**Message**

The service is abnormal.

**Description**

The service is abnormal.

**Possible causes**

A service error occurs.

**Solution**

Restart the device and try again.

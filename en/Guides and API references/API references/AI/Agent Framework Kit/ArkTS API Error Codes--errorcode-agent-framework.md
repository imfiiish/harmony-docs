---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-agent-framework
fileName: errorcode-agent-framework
lang: en
section: "Guides and API references > API references > AI > Agent Framework Kit"
updated: "2026-12-02 11:53:35"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1022400010 Parameter Error

**Message**

Invalid parameter.

**Symptom**

The input parameters are incorrect.

**Possible causes**

The value of the input parameter is beyond the supported range or specifications.

**Solution**

Ensure that the input parameter is correct and try again.

#### 1022400011 Privacy Agreement Not Accepted

**Message**

Privacy agreement not accepted.

**Symptom**

The privacy agreement is not accepted.

**Possible causes**

The Celia privacy agreement is not accepted.

**Solution**

Ensure that the Celia privacy agreement is accepted when Celia is launched after the agent button is tapped.

#### 1022400012 HUAWEI ID Not Signed In

**Message**

HUAWEI ID not signed in.

**Symptom**

No HUAWEI ID is signed in.

**Possible causes**

No HUAWEI ID is signed in.

**Solution**

Sign in to a HUAWEI ID on the device.

#### 1022400013 Network Error

**Message**

Internet error.

**Symptom**

Network error.

**Possible causes**

The device is not connected to the network or under poor network conditions.

**Solution**

Connect to the network and try again.

#### 1022400014 Internal Error

**Message**

Internal error.

**Symptom**

Internal error.

**Possible causes**

Internal connection failed. The current Celia version is not supported.

**Solution**

Download the latest version of the Celia app from AppGallery.

#### 1022420001 Memory Allocation Failed

**Message**

Memory allocation failed.

**Symptom**

Memory allocation failed during object creation.

**Possible causes**

The device memory is insufficient.

**Solution**

Check the device memory usage and restart the Agent's host app.

---
title: "BusinessRiskIntelligentDetection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-brid
fileName: errorcode-devicesecurity-brid
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > ArkTS APIs > ArkTS API Error Codes"
updated: "2026-12-02 12:02:27"
---
# BusinessRiskIntelligentDetection

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1012500001 Internal Error

**Message**

- Internal error.
- Internal error. API call limit exceeded.
- Internal error. Internal interface invocation exception.

**Symptom**

Internal error.

**Possible causes**

The number of API calls exceeds the upper limit, or an exception occurred when other system APIs are called in the API execution process.

**Solution**

Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1012500002 Device Network Error

**Message**

The network is unreachable.

**Symptom**

Device network error.

**Possible causes**

The device is not connected to the network.

**Solution**

Connect to the network and send the request again.

#### 1012500003 An Exception Occurred When Accessing the Cloud Server

**Message**

Access cloud server fail.

**Symptom**

An exception occurred when accessing the cloud server.

**Possible causes**

The cloud service is unstable or faulty.

**Solution**

Send the request again.

#### 1012500004 Capability Verification Failure

**Message**

Verify capability fail.

**Symptom**

Capability verification failed.

**Possible causes**

The corresponding BusinessRiskIntelligentDetection service is not enabled for the app.

**Solution**

Enable the BusinessRiskIntelligentDetection service of Device Security Kit in AppGallery Connect by referring to [Enabling Device Security Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-deviceverify-activateservice). Then try again.

#### 1012500005 API Calls Reaching Upper Limit

**Message**

The interface access frequency exceeds the limit.

**Symptom**

The number of API calls exceeds the upper limit.

In 6.0.0(20) and later versions, this error code is returned if the number of API calls exceeds the upper limit.

**Possible causes**

The number of times that an API is called by an app exceeds the upper limit in the current period. For details, please refer to [Service Quota](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-quota).

**Solution**

Call the API again in the next period.

#### 1012500006 API Call Timeout

**Message**

Internal timeout.

**Symptom**

The API call times out.

**Possible causes**

The call to the specific API times out.

**Solution**

Send the request again.

#### 1012500007 Parameter Check Failed

**Message**

Invalid parameters.

**Symptom**

Parameter check failed.

This error code is added since version 6.0.0(20).

**Possible causes**

A mandatory parameter is missing, or the parameter type or value is incorrect.

**Solution**

Make sure all the mandatory parameters are passed and the parameter types and values are correct.

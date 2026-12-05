---
title: "RiskControlEngine"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-riskcontrolengine
fileName: errorcode-devicesecurity-riskcontrolengine
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > ArkTS APIs > ArkTS API Error Codes"
updated: "2026-12-02 12:02:20"
---
# RiskControlEngine

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1010800004 Capability Verification Failure

**Message**

Verify capability fail.

**Symptom**

The app has not enabled the RiskControlEngine service.

**Possible causes**

The app has not enabled the RiskControlEngine service.

**Solution**

1. Enable the RiskControlEngine service in AppGallery Connect by referring to [Enabling Device Security Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-deviceverify-activateservice).
2. [Request a new profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-profile-0000002270709473), and use it as the signature file of the project to try again.

#### 1010800005 Number of API Calls Exceeds Concurrency Limit

**Message**

The number of calls exceeds the parallel threshold.

**Symptom**

The number of concurrent API calls exceeds the upper limit.

**Possible causes**

1. Your app or other apps concurrently call the API, resulting in that the number of API calls exceeds the upper limit.
2. A maximum of five concurrent calls are supported on each device.

**Solution**

Retry after a while, for example, 1 second.

#### 1010800006 API Call Frequency Exceeds Upper limit

**Message**

The invoking frequency exceeds the threshold.

**Symptom**

The number of times that the API is called within the specified time exceeds the upper limit.

**Possible causes**

The app calls this API too many times.

**Solution**

Adjust your API call frequency based on the frequency limit. Call the API again in the next statistical period.

#### 1010800007 Operation Timeout

**Message**

Operation timeout.

**Symptom**

The API execution timed out.

**Possible causes**

The system is heavily loaded.

**Solution**

Send the request again.

#### 1010800009 Failed to Import Risk Factor Data

**Message**

Failed to import risk factor data.

**Symptom**

Failed to import risk factor data.

**Possible causes**

The imported factor is not configured, the type of the imported factor data does not match the configured data type, or the imported factor data cache is duplicate.

**Solution**

Ensure that the factor data value is incorrect based on the factor configuration or change the nonce value, and try again.

#### 1010800010 Failed to Calculate the Risk Control Score

**Message**

Risk score calculation failed.

**Symptom**

Failed to calculate the risk control score.

**Possible causes**

The risk policy configuration or risk factor obtaining is abnormal.

**Solution**

Ensure that the risk policy is correctly configured.

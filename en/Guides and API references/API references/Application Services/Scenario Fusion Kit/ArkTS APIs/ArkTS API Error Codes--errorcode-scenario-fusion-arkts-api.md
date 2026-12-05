---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion-arkts-api
fileName: errorcode-scenario-fusion-arkts-api
lang: en
section: "Guides and API references > API references > Application Services > Scenario Fusion Kit > ArkTS APIs"
updated: "2026-12-02 11:55:02"
---
# ArkTS API Error Codes

For details about the error codes, please refer to the following references:

[Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal)

[ArkUI Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkui-arkts-errcode)

[Connectivity Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/connectivity-arkts-errcode)

[Location Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/location-arkts-errcode)

[Utils Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-utils)

#### 1009601001 Invalid Business Account ID

**Message**

Invalid service account id.

**Description**

Invalid business account ID.

**Possible causes**

1. The input business account ID is incorrect or has expired.
2. The business account is in frozen state.

**Solution**

1. Ensure that the business account ID is correct.
2. Ensure that the business account is in active. You can view the business account status on the [Huawei Business Touch page](https://developer.huawei.com/consumer/cn/console/service/FastService/service/1063), and then restore the service based on the exception cause and operation guide.

#### 1009601002 User Has Not Signed In to HUAWEI ID

**Message**

The user has not logged in with HUAWEI ID.

**Description**

The user has not signed in with their HUAWEI ID.

**Possible causes**

The user has not signed in with their HUAWEI ID.

**Solution**

Ensure that the user has signed in with their HUAWEI ID.

#### 1009601003 Request Failed to Be Sent to Business Touch Cloud

**Message**

Request server failed.

**Description**

Failed to send the request to Business Touch Cloud.

**Possible causes**

1. An input parameter is invalid.
2. An error occurred on Business Touch Cloud.

**Solution**

1. Ensure that the passed [FollowComponentParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice#followcomponentparams) is valid.
2. Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1009601004 Unable to Connect to the Network

**Message**

Network connection error.

**Description**

Network connection failed.

**Possible causes**

The mobile network is not connected, or another network exception occurred.

**Solution**

Check the network connection.

#### 1009601005 Other Exception

**Message**

Other error.

**Description**

An unknown exception occurred.

**Possible causes**

The system is abnormal or API calls are too frequent.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

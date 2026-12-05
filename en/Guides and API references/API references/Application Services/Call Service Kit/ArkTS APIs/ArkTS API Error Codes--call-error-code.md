---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-error-code
fileName: call-error-code
lang: en
section: "Guides and API references > API references > Application Services > Call Service Kit > ArkTS APIs"
updated: "2026-12-02 11:55:05"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1007200001 Invalid Parameter

**Error Message**

Invalid parameter value.

**Error Description**

The parameter is invalid.

**Possible Causes**

1. Incorrect number of parameters, for example, mandatory parameters are not passed.
2. Incorrect call status. The most common error is that an outgoing call fails to be reported because its status is not set to **VOIP_CALL_STATE_DIALING**.
3. The call type is incorrect. Currently, only **VOIP_CALL_VOICE** (voice calls) and **VOIP_CALL_VIDEO** (video calls) are supported.
4. The call ID does not match the call. For example, when a call status change or audio status change is reported, if the passed call ID cannot be found in the call record, the report will fail.
5. The call is repeatedly reported. For example, if an outgoing call is reported twice, the second report fails.

**Solution**

1. Ensure that the preceding parameters are correctly passed.
2. [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1007200002 Service Not Started

**Error Message**

Operation failed. Cannot connect to service.

**Error Description**

Call Service Kit is not started.

**Possible Causes**

Call Service Kit fails to be started after the API is called.

**Solution**

[Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1007200003 Internal Error

**Error Message**

System internal error.

**Error Description**

Call Service Kit encounters an internal error.

**Possible Causes**

1. The number of calls exceeds the upper limit. A maximum of three incoming calls and one outgoing call are allowed. Otherwise, an error will be reported.
2. The call conflicts with a carrier call. For example, an outgoing in-app call cannot be initiated when a carrier call is in progress.

**Solution**

[Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1007200004 No VoIP Call Can Be Controlled

**Error Message**

No VoIP call is available for control.

**Error Description**

No VoIP call can be controlled.

**Possible Causes**

When the VoIP call control API (such as answering, rejecting, or ending a call) is called, no VoIP call can be controlled in the system. For example, there is no incoming call or the call has ended.

**Solution**

1. Ensure that there is a VoIP call that can be controlled before calling the API.
2. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1007200999 Unknown Error

**Error Message**

Unknown error code.

**Error Description**

Call Service Kit encounters an unknown error.

**Possible Causes**

Unknown.

**Solution**

[Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

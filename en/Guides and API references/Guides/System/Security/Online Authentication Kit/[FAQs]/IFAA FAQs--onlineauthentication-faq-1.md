---
title: "IFAA FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-faq-1
fileName: onlineauthentication-faq-1
lang: en
section: "Guides and API references > Guides > System > Security > Online Authentication Kit > [FAQs]"
updated: "2026-12-02 11:52:56"
---
# IFAA FAQs

#### Failed to Enable IFAA Passwordless Authentication

**Symptom**

Failed to enable IFAA passwordless authentication.

**Possible Causes**

The mobile device is not connected to the Internet.

**Solution**

Connect the mobile device to a Wi-Fi or hotspot and try again.

#### IFAA Authentication Timeout Failure

**Symptom**

The error message "The service is abnormal" is displayed during IFAA authentication.

**Possible Causes**

The IFAA process is a non-resident process and has a time limit after being started. The keepalive time is 1 minute only when the IFAA process is started by the [preAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-ifaa-api#ifaapreauth) API. For other APIs, the keepalive time is 10 seconds. If other APIs such as [getAnonymousId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-ifaa-api#ifaagetanonymousid) are called between **preAuth** and **auth**, the keepalive time is updated to 10 seconds. As a result, if the interval between **preAuth** and **auth** exceeds 10 seconds, the IFAA process exits and the **auth** API call times out.

**Solution**

Ensure that [preAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-ifaa-api#ifaapreauth) and [auth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-ifaa-api#ifaaauth) are called consecutively. Do not invoke other IFAA APIs, such as [getAnonymousId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-ifaa-api#ifaagetanonymousid), between **preAuth** and **auth**. Otherwise, the keepalive time is updated to 10 seconds, causing timeout.

You can use the HiLog to locate the fault:

- Check the "ifaa delay unload time is" field in the log to determine the keepalive time of the current IFAA process.
- If the log contains "Service unloaded successfully.", the IFAA process has exited, and subsequent calls to the auth API will fail.

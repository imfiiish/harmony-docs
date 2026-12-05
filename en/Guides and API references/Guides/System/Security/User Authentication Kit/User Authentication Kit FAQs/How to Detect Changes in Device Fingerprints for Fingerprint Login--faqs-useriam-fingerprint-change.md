---
title: "How to Detect Changes in Device Fingerprints for Fingerprint Login"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/faqs-useriam-fingerprint-change
fileName: faqs-useriam-fingerprint-change
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit > User Authentication Kit FAQs"
updated: "2026-12-02 11:52:57"
---
# How to Detect Changes in Device Fingerprints for Fingerprint Login

#### Symptom

To meet security risk control requirements, the system must disable the fingerprint login feature when the device fingerprint information changes. This topic describes how to detect fingerprint changes.

#### Context

- [User Authentication Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-authentication-overview) provides user authentication based on the lock screen password, facial characteristics, and fingerprints enrolled on a device.
- The [userAuth.getEnrolledState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetenrolledstate12) API provides the capability of querying the credential registration status. The return value [EnrolledState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#enrolledstate12) indicates the credential registration status. The structure is as follows:
  | Name | Type | Description |
  | --- | --- | --- |
  | credentialDigest | number | Credential digest, which is randomly generated when a credential is added. |
  | credentialCount | number | Number of enrolled credentials. |

#### Solution

1. When fingerprint login is enabled for the first time, the authentication type ([UserAuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8)) is specified. The [getEnrolledState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetenrolledstate12) API is called to query the status of the user's credentials and store the status.
2. If the caller needs to detect changes in credentials, it can compare the stored credential status with the credential status obtained by the **getEnrolledState** API. If they are different, the fingerprints have changed. After the processing is complete, update the stored credential status to overwrite the original status. The rules for comparing credential statuses are as follows:
  - If both credentialDigest and credentialCount are the same, the fingerprints on the device have not changed.
  - If credentialDigest changes, regardless of whether credentialCount remains the same, the fingerprints on the device have been added or changed.
  - If credentialDigest remains unchanged but credentialCount decreases, fingerprints on the device have been deleted.

For details about the complete code example for user authentication, see [How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-authentication#how-to-develop).

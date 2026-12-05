---
title: "Updating the Enterprise Public Key Certificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-update
fileName: recoverykey-update
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Enterprise Recovery Key"
updated: "2026-12-02 11:53:17"
---
# Updating the Enterprise Public Key Certificate

#### Use Cases

Enterprise Data Guard Kit allows an app to update the enterprise public key certificate timely in scenarios such as certificate leakage or expiration.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey).

| API | Description |
| --- | --- |
| [updateEnterpriseCertificate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeyupdateenterprisecertificate)(signature: Uint8Array, cert: Uint8Array): Promise<number> | Updates the enterprise public key certificate using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { recoveryKey } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [getAuthChallenge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetauthchallenge) API to obtain a challenge and [sign it](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-signature). Then call the [updateEnterpriseCertificate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeyupdateenterprisecertificate) API and pass the challenge signature and enterprise public key certificate to update the certificate.
  ```
  const TAG: string = 'EnterpriseRecoveryKey_Update';
  const DOMAIN: number = 0x0000;
  
  function testUpdateEnterpriseCertificate() {
    // Replace signature with the real signature generated using the enterprise's public key, private key, and challenge.
    let signature: Uint8Array = new Uint8Array([0]);
    // Replace cert with the real enterprise certificate data.
    let cert: Uint8Array = new Uint8Array([0]);
    recoveryKey.updateEnterpriseCertificate(signature, cert).then((ret: number) => {
      hilog.info(DOMAIN, TAG, `Succeeded in updating certificate. result is: ${ret}`);
    }).catch((error: BusinessError) => {
      hilog.error(DOMAIN, TAG, `Failed to update certificate. Code: ${error.code}, message: ${error.message}`);
    });
  }
  ```

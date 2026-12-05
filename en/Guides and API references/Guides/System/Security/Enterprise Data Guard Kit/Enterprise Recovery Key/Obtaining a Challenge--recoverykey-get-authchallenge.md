---
title: "Obtaining a Challenge"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-get-authchallenge
fileName: recoverykey-get-authchallenge
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Enterprise Recovery Key"
updated: "2026-12-02 11:53:12"
---
# Obtaining a Challenge

#### Use Cases

Your app needs to obtain and sign a challenge before initiating the process to update the enterprise public key certificate or delete an existing enterprise recovery key to verify the enterprise's identity.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey).

| API | Description |
| --- | --- |
| [getAuthChallenge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetauthchallenge)(): Promise<Uint8Array> | Obtains a challenge using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { buffer } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { recoveryKey } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [getAuthChallenge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetauthchallenge) API to obtain a challenge.
  ```
  const TAG: string = 'EnterpriseRecoveryKey_GetChallenge';
  const DOMAIN: number = 0x0000;
  
  /**
   * Obtain a challenge and return the result asynchronously using a promise.
   */
  function getAuthChallenge() {
    recoveryKey.getAuthChallenge().then((challenge: Uint8Array) => {
      hilog.info(DOMAIN, TAG, `Succeeded in getting challenge. challenge is: ${buffer.from(challenge).toString('hex')}`);
    }).catch((error: BusinessError) => {
      hilog.error(DOMAIN, TAG, `Failed to get challenge. Code: ${error.code}, message: ${error.message}`);
    });
  }
  ```

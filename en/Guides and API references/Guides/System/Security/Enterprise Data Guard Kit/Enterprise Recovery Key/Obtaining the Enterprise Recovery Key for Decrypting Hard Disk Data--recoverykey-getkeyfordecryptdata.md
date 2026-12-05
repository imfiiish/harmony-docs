---
title: "Obtaining the Enterprise Recovery Key for Decrypting Hard Disk Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-getkeyfordecryptdata
fileName: recoverykey-getkeyfordecryptdata
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Enterprise Recovery Key"
updated: "2026-12-02 11:52:56"
---
# Obtaining the Enterprise Recovery Key for Decrypting Hard Disk Data

#### Use Cases

Enterprise Data Guard Kit allows apps to obtain an enterprise recovery key. After successful configuration of the enterprise public key certificate, the enterprise recovery key can be directly obtained to decrypt hard disk data that has been encrypted.

An enterprise recovery key can only be obtained once. After it is obtained, it can be decrypted and stored on a device that holds the enterprise private key. If an enterprise recovery key needs to be obtained again, you need to [delete the recovery key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-delete) first and then perform the export.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey).

| API | Description |
| --- | --- |
| [getEnterpriseRecoveryKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetenterpriserecoverykey)(userId: number): Promise<[EnterpriseRecoveryKeyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#enterpriserecoverykeyinfo)> | Obtains an enterprise recovery key using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { buffer } from '@kit.ArkTS';
  import { osAccount, BusinessError } from '@kit.BasicServicesKit';
  import { recoveryKey } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [getEnterpriseRecoveryKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetenterpriserecoverykey) API, pass the ID of the user whose enterprise recovery key needs to be obtained, and obtain the enterprise recovery key.
  ```
  const TAG: string = 'EnterpriseRecoveryKey_GetRecoveryKey';
  const DOMAIN: number = 0x0000;
  
  /**
   * Obtain the enterprise recovery key for decrypting hard disk data and return the result asynchronously using a promise.
   */
  function getEnterpriseRecoveryKey() {
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    accountManager.getOsAccountLocalId().then((userId: number) => {
      hilog.info(DOMAIN, TAG, `getEnterpriseRecoveryKey userId: ${userId}.`);
      recoveryKey.getEnterpriseRecoveryKey(userId).then((info: recoveryKey.EnterpriseRecoveryKeyInfo) => {
        hilog.info(DOMAIN, TAG, `Succeeded in getting enterprise recovery key.`);
        hilog.info(DOMAIN, TAG,
          `EnterpriseRecoveryKeyInfo enterpriseRecoveryKey: ${buffer.from(info.enterpriseRecoveryKey)
            .toString('hex')}`);
        hilog.info(DOMAIN, TAG,
          `EnterpriseRecoveryKeyInfo exportPublicKey: ${buffer.from(info.exportPublicKey).toString('hex')}`);
        hilog.info(DOMAIN, TAG, `EnterpriseRecoveryKeyInfo iv: ${buffer.from(info.iv).toString('hex')}`);
        hilog.info(DOMAIN, TAG, `EnterpriseRecoveryKeyInfo tag: ${buffer.from(info.tag).toString('hex')}`);
      }).catch((error: BusinessError) => {
        hilog.error(DOMAIN, TAG,
          `Failed to get enterprise recovery key. Code: ${error.code}, message: ${error.message}`);
      });
    });
  }
  ```

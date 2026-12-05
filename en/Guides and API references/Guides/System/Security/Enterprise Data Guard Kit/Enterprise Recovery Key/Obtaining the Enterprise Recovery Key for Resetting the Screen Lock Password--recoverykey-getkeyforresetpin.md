---
title: "Obtaining the Enterprise Recovery Key for Resetting the Screen Lock Password"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-getkeyforresetpin
fileName: recoverykey-getkeyforresetpin
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Enterprise Recovery Key"
updated: "2026-12-02 11:53:05"
---
# Obtaining the Enterprise Recovery Key for Resetting the Screen Lock Password

#### Use Cases

Enterprise Data Guard Kit allows enterprise users to obtain the enterprise recovery key to reset the screen lock password when they forget it.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey).

| API | Description |
| --- | --- |
| [verifyUserIdentityEnterprise](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeyverifyuseridentityenterprise)(userId: number, userType: number, pinCode: string): Promise<void> | Verifies the identity of an enterprise user using a promise. |
| [verifyUserByDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeyverifyuserbydialog)(userId: number): Promise<void> | Verifies the identity of an enterprise user through a dialog pop-up. |
| [getEnterpriseRecoveryKeyForResettingPin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetenterpriserecoverykeyforresettingpin)(userId: number, userType: number): Promise<[EnterpriseRecoveryKeyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#enterpriserecoverykeyinfo)> | Obtains the enterprise recovery key used for resetting the screen lock password using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { buffer } from '@kit.ArkTS';
  import { osAccount, BusinessError } from '@kit.BasicServicesKit';
  import { recoveryKey } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Verify the screen lock password to obtain the recovery key for resetting the screen lock password. Call the [verifyUserIdentityEnterprise](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeyverifyuseridentityenterprise) API and pass the user ID, user type, and screen lock password to verify the screen lock password. Then call the [getEnterpriseRecoveryKeyForResettingPin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetenterpriserecoverykeyforresettingpin) API within 30 seconds to obtain the enterprise recovery key for resetting the screen lock password. If this API is called after the timeout interval, [1014400001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard#section1014400001-system-service-error) is returned.
  ```
  const TAG: string = 'EnterpriseRecoveryKey_ResetPinCodeRecoveryKey';
  const DOMAIN: number = 0x0000;
  
  /**
   * Verify the screen lock password to obtain the recovery key for resetting the screen lock password, and return the result asynchronously using a promise.
   * @param pinCode screen lock password entered by the user.
   */
  async function testGetEnterpriseRecoveryKeyForPin(pinCode: string) {
    try {
      let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
      let userId: number = await accountManager.getOsAccountLocalId();
      let accountType: osAccount.OsAccountType = await accountManager.getOsAccountType();
      hilog.info(DOMAIN, TAG, `getOsAccountType,userId: ${userId}, accountType: ${accountType}`);
      let userType: number = accountType.valueOf();
  
      recoveryKey.verifyUserIdentityEnterprise(userId, userType, pinCode).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in verifying user identity.`);
        recoveryKey.getEnterpriseRecoveryKeyForResettingPin(userId, userType)
          .then((info: recoveryKey.EnterpriseRecoveryKeyInfo) => {
            hilog.info(DOMAIN, TAG, `Succeeded in getting enterprise recovery key for resetting pin.`);
            hilog.info(DOMAIN, TAG,
              `EnterpriseRecoveryKeyInfo enterpriseRecoveryKey: ${buffer.from(info.enterpriseRecoveryKey)
                .toString('hex')}`);
            hilog.info(DOMAIN, TAG,
              `EnterpriseRecoveryKeyInfo exportPublicKey: ${buffer.from(info.exportPublicKey).toString('hex')}`);
            hilog.info(DOMAIN, TAG, `EnterpriseRecoveryKeyInfo iv: ${buffer.from(info.iv).toString('hex')}`);
            hilog.info(DOMAIN, TAG, `EnterpriseRecoveryKeyInfo tag: ${buffer.from(info.tag).toString('hex')}`);
          })
          .catch((err: BusinessError) => {
            hilog.error(DOMAIN, TAG,
              `Failed to get enterprise recovery key for resetting pin. Code: ${err.code}, message: ${err.message}`);
          })
      }).catch((error: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to verify user identity. Code: ${error.code}, message: ${error.message}`);
      })
    } catch (e) {
      hilog.error(DOMAIN, TAG, `Failed to getEnterpriseRecoveryKeyForPin. Code: ${e.code}, message: ${e.message}`);
    }
  }
  ```
3. Verify the screen lock password through a pop-up to obtain the recovery key for resetting the screen lock password. Call the [verifyUserByDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeyverifyuserbydialog) API to display a pop-up for the user to enter the screen lock password within 5 minutes. After the user enters the password and confirms the input, call the [getEnterpriseRecoveryKeyForResettingPin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetenterpriserecoverykeyforresettingpin) API within 30 seconds to obtain the enterprise recovery key for resetting the screen lock password. If this API is called after the timeout interval, [1014400001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard#section1014400001-system-service-error) is returned.
  ```
  const TAG: string = 'EnterpriseRecoveryKey_ResetPinCodeRecoveryKey';
  const DOMAIN: number = 0x0000;
  
  // ...
  /**
   * Verify the screen lock password using a pop-up to obtain the recovery key for resetting the screen lock password, and return the result asynchronously using a promise.
   */
  async function testGetEnterpriseRecoveryKeyForPinByDialog() {
    try {
      let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
      let userId: number = await accountManager.getOsAccountLocalId();
      let accountType: osAccount.OsAccountType = await accountManager.getOsAccountType();
      hilog.info(DOMAIN, TAG, `getOsAccountType,userId: ${userId}, accountType: ${accountType}`);
      let userType: number = accountType.valueOf();
  
      recoveryKey.verifyUserByDialog(userId).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in verifying user identity by dialog.`);
        recoveryKey.getEnterpriseRecoveryKeyForResettingPin(userId, userType)
          .then((info: recoveryKey.EnterpriseRecoveryKeyInfo) => {
            hilog.info(DOMAIN, TAG, `Succeeded in getting enterprise recovery key for resetting pin.`);
            hilog.info(DOMAIN, TAG,
              `EnterpriseRecoveryKeyInfo enterpriseRecoveryKey: ${buffer.from(info.enterpriseRecoveryKey)
                .toString('hex')}`);
            hilog.info(DOMAIN, TAG,
              `EnterpriseRecoveryKeyInfo exportPublicKey: ${buffer.from(info.exportPublicKey).toString('hex')}`);
            hilog.info(DOMAIN, TAG, `EnterpriseRecoveryKeyInfo iv: ${buffer.from(info.iv).toString('hex')}`);
            hilog.info(DOMAIN, TAG, `EnterpriseRecoveryKeyInfo tag: ${buffer.from(info.tag).toString('hex')}`);
          })
          .catch((err: BusinessError) => {
            hilog.error(DOMAIN, TAG,
              `Failed to get enterprise recovery key for resetting pin. Code: ${err.code}, message: ${err.message}`);
          })
      }).catch((error: BusinessError) => {
        hilog.error(DOMAIN, TAG,
          `Failed to verify user identity by dialog. Code: ${error.code}, message: ${error.message}`);
      })
    } catch (e) {
      hilog.error(DOMAIN, TAG,
        `Failed to getEnterpriseRecoveryKeyForPinByDialog. Code: ${e.code}, message: ${e.message}`);
    }
  }
  ```

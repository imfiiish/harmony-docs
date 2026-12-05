---
title: "System Certificate Credential Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/certmanager-system-credential-guidelines
fileName: certmanager-system-credential-guidelines
lang: en
section: "Guides and API references > Guides > System > Security > Device Certificate Kit > Certificate Management Service"
updated: "2026-12-02 11:53:17"
---
# System Certificate Credential Development

A system certificate credential is used for device identity authentication when a system service (such as WLAN or VPN) connects to a server. The system certificate credential feature provides system-level secure storage and signing capabilities for certificate credentials (including certificate chains and private keys). The public-private key pair of a system certificate credential is stored in [Universal Keystore Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-overview).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/8DZATAYmRF2-_DYTqKvm-Q/en-us_image_0000002828549695.png?HW-CC-KV=V1&HW-CC-Date=20261205T130433Z&HW-CC-Expire=31536000000&HW-CC-Sign=34FF6A49456E1BFD09EA792BF4D734BDD08AC23032AC5AED1CD02EE47AF5C9B1)

A system certificate credential can be installed and managed by the device user, or installed by an app that calls an API to bring up the certificate manager dialog and guide the user through the installation.

This development guide applies to SDK version 23 or later.

A system certificate credential can only be read and used by system services.

After a system certificate credential is installed, the user must configure it in the system Settings app before system services such as WLAN and VPN can use it.

#### Constraints

The installation, signing, and signature verification of system certificate credentials depend on the [Key Management Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-overview) (HUKS) capabilities.

#### How to Develop

1. Apply for and declare the permissions.
  Permission required: ohos.permission.ACCESS_CERT_MANAGER
  For details about declaring permissions, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).
2. Import the related modules.
  ```
  import { certificateManagerDialog } from '@kit.DeviceCertificateKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  import { UIContext } from '@kit.ArkUI';
  import { util } from '@kit.ArkTS';
  ```
3. Install the system certificate credential.
  Call the openInstallCertificateDialog API to bring up the system certificate credential installation dialog (with the certType parameter set to CREDENTIAL_SYSTEM). On the installation page, you need to enter the correct keystore file password.
  The system certificate credential feature currently supports only certificates and private keys of RSA, ECC, and SM2 algorithm types.
  The openInstallCertificateDialog API currently supports only P12-format keystore files.

#### Code Example

```
import { certificateManagerDialog } from '@kit.DeviceCertificateKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import { UIContext } from '@kit.ArkUI';
import { util } from '@kit.ArkTS';

function systemCredSample(): void {
  /* context is the context information of the application. The caller obtains it on their own. This is only an example.*/
  let context: common.Context = new UIContext().getHostContext() as common.Context;

  /* The credential data to be installed must be assigned by the service. The data in this example is not real credential data.*/
  let keystoreBase64Str = 'MIIMJgIBAzCCC+AGCSqGSIb3DQEHAaCCC9EEggvNMIILyTCCBW4GCSqGSIb3DQEH' +
    // ...
    'G615kxCjeS6uixCHuij3pgQUhHiChcSeohRPrVkVPSPmYr9tjAYCAgQA';
  /* Convert the credential data to Uint8Array. The credential data is in DER format.*/
  let keystore: Uint8Array = new util.Base64Helper().decodeSync(keystoreBase64Str);

  try {
    /* Install the system certificate credential.*/
    certificateManagerDialog.openInstallCertificateDialog(
      context,
      certificateManagerDialog.CertificateType.CREDENTIAL_SYSTEM,
      certificateManagerDialog.CertificateScope.CURRENT_USER,
      keystore
    ).then((keyUri: string) => {
      console.info(`Install system credential success, keyUri: ${keyUri}`);
    }).catch((error: BusinessError) => {
      console.error(`Failed to install system credential. Code: ${error.code}, message: ${error.message}`);
    });
  } catch (error) {
    console.error(`Failed to install system credential. Code: ${error.code}, message: ${error.message}`);
  }
  return;
}
```

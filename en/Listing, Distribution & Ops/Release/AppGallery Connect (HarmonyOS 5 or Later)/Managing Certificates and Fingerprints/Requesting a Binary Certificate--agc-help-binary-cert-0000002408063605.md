---
title: "Requesting a Binary Certificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-binary-cert-0000002408063605
fileName: agc-help-binary-cert-0000002408063605
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Certificates and Fingerprints"
updated: "2026-06-01 04:04:32"
---
# Requesting a Binary Certificate

A binary program can run on a HarmonyOS PC only after being signed with a binary certificate issued by Huawei.

Binary certificates can be used only by enterprise developers. Each developer account can request a maximum of three binary certificates.

#### Requesting the Permission

Currently, binary certificates are available with restrictions. If you want to try them, please contact us by [submitting a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

Set **Issue category** to **AppGallery Connect** > **App management** > **App infringement/transfer**, and provide the following information in **Description**:

- Enterprise name and developer ID
- App name and app ID
- Business scenarios and purposes of the app
- Desired certificate type: binary certificate

#### Making Preparations

- Prepare a CSR file.
- Obtain the permission to access release certificates for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates and click New certificate.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/TXKwxdIcSfuM5oIaAH1qiQ/en-us_image_0000002527829486.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A19395D8891AACDD79DB56877556833FBE3C7CCBBA12A82F15F39FAD3125DE1)
3. Enter the certificate information in the New certificate window, and click Submit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/SFpTrHSrT32NTUk3ITSMTQ/en-us_image_0000002449517929.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFDE60BD6C861F5A30BB18737D182ED15A36711671A99A5AE75837C3CB70248F)
  | Parameter | Description |
  | --- | --- |
  | Certificate name | Custom certificate name, which contains a maximum of 100 characters. |
  | Certificate type | Select **Binary certificate**. |
  | CSR file | Upload the CSR file you have prepared. |
4. After the certificate request is approved, check information like the certificate name on the Certificates page. Click Download to save the generated certificate to the local device for subsequent signing and release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/sAYaYufqTkajvmR1vK0Hqw/en-us_image_0000002416039722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=80ED130606117ACE052FCA69D5A15BAF07A0354813991825CD5A872D2E8CA609)
  - A certificate becomes valid once it is successfully requested. If the certificate becomes invalid or revoked, it will no longer be available. In this case, you need to request a new certificate.
  - A revoked certificate cannot be restored. Exercise caution when performing this operation.

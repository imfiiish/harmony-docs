---
title: "Requesting a Release Certificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-releasecert-0000001946273961
fileName: agc-help-add-releasecert-0000001946273961
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App > Releasing an App (APP)"
updated: "2026-06-01 03:30:18"
---
# Requesting a Release Certificate

A digital certificate configures signing information for a HarmonyOS app or atomic service. It is used to ensure software code integrity and identity authenticity of the person that releases the app or atomic service. The certificate file is in .cer format and contains information such as the public key and certificate fingerprint (digest).

Certificates are classified into debug certificates and release certificates based on application scenarios.

- Debug certificate: used for debugging an app or atomic service. If only one debugging device is required and automatic signing is supported, you are advised to use automatic signing provided by DevEco Studio. In this case, you do not need to obtain a debug certificate. If you use multiple debugging devices or perform debugging when the network is disconnected, then manual signing is needed. In this case, you need to request a debug certificate and download it.
- Release certificate: used for releasing an app or atomic service. To release an app or atomic service on AppGallery, you need to request a release certificate and download it, which will be used for packaging.

Each account can request up to three release certificates.

#### Before You Start

- Prepare a CSR file.
- Obtain the permission to access release certificates for your account role.

#### Procedure

1. In the navigation tree on the left, choose Profiles. On the page displayed, click Add in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/ie3F39OIRjmFIZWDj3ZFcQ/en-us_image_0000002489379312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=3ED299633708EEAB3D0248E21747A8B25E65203AA71319B14F8ABCAB42216B08)
2. In the navigation tree on the left, choose Certificates and click New certificate.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/uD2am8eFR_yp6DAKcr3aUQ/en-us_image_0000002527832916.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=77D4D96002B9E14BA15D31C59ED2C87144DD9EC20C83D68FE86F7116666AC75E)
3. Enter the certificate information in the New certificate window, and click Submit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/Dr-z2GwdQp-FwB2nYZGbKg/en-us_image_0000001918704064.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F89CCA6BEFC8BCF8A9A1322B0C7CBDBEF539DF8962F36193527135DE89B52C9F)
  | Parameter | Description |
  | --- | --- |
  | Certificate name | Enter no more than 100 characters. |
  | Certificate type | Select **Release certificate**. |
  | CSR file | Upload the CSR file you have prepared. |
4. After the certificate request is approved, check information like the certificate name on the Certificates page. Click Download to save the generated certificate to the local device for subsequent signing and release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/YzSMIb1LRKSMAGQ4qSiKOw/en-us_image_0000002005730221.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=0237D320CDCBB4679312A5558FBF527AE3362544D37EEF14CCEEABE91B36A65D)
  - A certificate becomes valid once it is successfully requested. Currently, for a developer who has completed identity verification, a release certificate is valid for three years. Currently, certificate expiration does not affect apps that have been released. However, if a package signed by an expired certificate is uploaded for a version update, the update will fail. You are advised to replace the certificate and profile in a timely manner.
  - If the certificate becomes invalid or is revoked, it will no longer be available, and all profiles requested using the certificate will also become invalid or revoked. In this case, you need to request a new certificate and profile.
  - A revoked certificate cannot be restored and all profiles requested using the certificate will become invalid. Exercise caution when performing this operation. Revoking a certificate does not affect apps that have been released.
  - When updating your app version, you must use a certificate generated from the same CSR file, and update the profile with the new certificate.
5. (Optional) If you have used the debug certificate to configure a fingerprint, replace the debug certificate fingerprint with the release certificate fingerprint before releasing the app. For details, please refer to Configuring the App Signing Certificate Fingerprint.

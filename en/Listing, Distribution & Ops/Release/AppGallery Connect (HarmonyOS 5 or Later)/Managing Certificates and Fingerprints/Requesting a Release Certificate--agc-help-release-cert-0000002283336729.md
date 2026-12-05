---
title: "Requesting a Release Certificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729
fileName: agc-help-release-cert-0000002283336729
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Certificates and Fingerprints"
updated: "2026-06-01 04:04:30"
---
# Requesting a Release Certificate

In the release phase, you need to perform manual signing again using a release certificate and a release profile before compiling and building the package for release. You can request a release certificate and download it by referring to this document. For details about how to perform manual signing, please refer to [Configuring Signature Information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app#section280162182818).

Each account can request up to three release certificates.

#### Before You Start

- Prepare a CSR file.
- Obtain the permission to access release certificates for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates and click New certificate.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/R6woFVtqSIeD6OhMfHNEvA/en-us_image_0000002527970046.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E3C20384503C6470A0DCBE78DB4A5A960C243180C9A464B083BAFFE5A670AEB)
3. Enter the certificate information in the New certificate window, and click Submit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/keEgyC70RTSOMhlzG8PVzg/en-us_image_0000002430007905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F3E10BA3BF8B1388FAA708378B9255EAC98FF667153BF82FD2D60178559F238)
  | Parameter | Description |
  | --- | --- |
  | Certificate name | Custom certificate name, which contains a maximum of 100 characters. |
  | Certificate type | Select **Release certificate**. |
  | CSR file | Upload the CSR file you have prepared. |
4. After the certificate request is approved, check information like the certificate name on the Certificates page. Click Download to save the generated certificate to the local device for subsequent signing and release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/cg54FpGJQmaloNpIqW59wg/en-us_image_0000002396528182.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=A730AFDC714B0BDB64726CF4F618379C3C7C42C0AD6AE6A937DC524AD7DEB96F)
  - A certificate becomes valid once it is successfully requested. Currently, for a developer who has completed identity verification, a release certificate is valid for three years. Currently, certificate expiration does not affect apps that have been released. However, if a package signed by an expired certificate is uploaded for a version update, the update will fail. You are advised to replace the certificate and profile in a timely manner.
  - If you update the release certificate in the release phase, you also need to update the release profile.
  - If the certificate becomes invalid or is revoked, it will no longer be available, and all profiles requested using the certificate will also become invalid or revoked. In this case, you need to request a new certificate and profile.
  - A revoked certificate cannot be restored and all profiles requested using the certificate will become invalid. Exercise caution when performing this operation. Revoking a certificate does not affect apps that have been released.
  - When updating your app version, you must use a certificate generated from the same CSR file, and update the profile with the new certificate.
5. (Optional) If you have used a debug certificate to configure a public key fingerprint, replace the debug certificate fingerprint with the release certificate fingerprint before releasing your app. For details, please refer to Configuring a Public Key Fingerprint.

---
title: "Requesting an Enterprise App Re-signing Certificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-enterprise-resign-cert-0000002470232220
fileName: agc-help-enterprise-resign-cert-0000002470232220
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Certificates and Fingerprints"
updated: "2026-06-01 04:04:31"
---
# Requesting an Enterprise App Re-signing Certificate

Currently, enterprise apps distributed via an enterprise MDM app or offline installer are signed only using the developer's own certificate, which poses security risks. To improve the security of enterprise app distribution, AppGallery Connect provides the enterprise app re-signing certificate, which is used to perform security check and signing for enterprise apps.

When releasing an enterprise app, you need to sign the app package using the enterprise app re-signing certificate. You can request an enterprise app re-signing certificate and download it by referring to this document.

The enterprise app re-signing certificate can be used only by enterprise developers. Each developer account can request a maximum of two enterprise app re-signing certificates.

#### Requesting the Permission

You can request an enterprise app re-signing certificate only after you have completed the following operations:

1. Register a developer account and complete enterprise developer identity verification.
2. Request the permission as follows:
  - Email address: agconnect@huawei.com
  - Email subject: [Request enterprise app re-signing certificate]-[App name]-[App package name]-[App ID]-[Developer ID]. For details about how to query the developer ID, please refer to Viewing App Information.
  - Email body: Please specify the reason of your request.

#### Making Preparations

- Prepare a CSR file.
- Obtain the permission to access release certificates for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates and click New certificate.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/pKYoh-Y0Q5WY5qW1J0zT4w/en-us_image_0000002516811599.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=57E47432EAAAF673F1CD95DB7000BCAE2C13E5233927EF37D06765B3A14316FE)
3. Enter the certificate information in the New certificate window, and click Submit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/zWj2hqkURFCT0Xjyphir8A/en-us_image_0000002516692407.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FB2FD3713049FB48A1EBE3F4425F39EA6D5A4A73494EFB05C0AA04D81D4CD0C)
  | Parameter | Description |
  | --- | --- |
  | Certificate name | Custom certificate name, which contains a maximum of 100 characters. |
  | Certificate type | Select **Enterprise app re-signing certificate**. |
  | CSR file | Upload the CSR file you have prepared. |
4. After the certificate request is approved, check information like the certificate name on the Certificates page. Click Download to save the generated certificate to the local device for subsequent signing and release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/w6iLg2WJStW6fpujc1mQHA/en-us_image_0000002484773476.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB00955509F82229F94EBCE1ABE2F9DC9A4FAF2D7E7CDC62F1B1DDEA261CC7C7)
  - A certificate becomes valid once it is successfully requested. If the certificate becomes invalid, it will no longer be available. In this case, you need to request a new certificate.
  - A revoked certificate cannot be restored. Exercise caution when performing this operation.

---
title: "Requesting an In-House Release Certificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-inhouse-cert-0000002248337770
fileName: agc-help-inhouse-cert-0000002248337770
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Certificates and Fingerprints"
updated: "2026-06-01 04:04:31"
---
# Requesting an In-House Release Certificate

To release an in-house app, you need to perform manual signing using an in-house release certificate and an in-house release profile before compiling and building the package for release. You can request an in-house release certificate and download it by referring to this document.

Each account can only request one in-house release certificate.

#### Before You Start

- Prepare a CSR file.
- Request and obtained the in-house distribution qualification.
- Obtain the permission to access release certificates for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates and click New certificate.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/GVloMO4sSRKNt7f_W9Pt2A/en-us_image_0000002527985194.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2F3F27932F37474D27FF9A340A2766622A7E0311A9A55ADCDA2A18848CF50A9)
3. Enter the certificate information in the New certificate window, and click Submit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/ox6s0IhcQT-lEVQfTpp8bw/en-us_image_0000002385637149.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AD2D886E9293DD4F71C7D3E4CF77EE155A8C03A63D904E9DEA7EC109A9BBFD4)
  | Parameter | Description |
  | --- | --- |
  | Certificate name | Custom certificate name, which contains a maximum of 100 characters. |
  | Certificate type | Select **In-house release certificate**. |
  | CSR file | Upload the CSR file you have prepared. |
4. After the certificate request is approved, check information like the certificate name on the Certificates page. Click Download to save the generated certificate to the local device for subsequent signing and release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/gVOBYOFwS2a3zq2aBAqY8g/en-us_image_0000002351998788.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE5611722F44766A6F9A27E2886ADDDB458BC532CF074952F2FED1D7F4BC5D06)
  - A certificate becomes valid once it is successfully requested. If the certificate becomes invalid or is revoked, it will no longer be available, and all profiles requested using the certificate will also become invalid or revoked. In this case, you need to request a new certificate and profile.
  - A revoked certificate cannot be restored and all profiles requested using the certificate will become invalid. Exercise caution when performing this operation.

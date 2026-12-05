---
title: "Requesting a Debug Certificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-debugcert-0000001914263178
fileName: agc-help-add-debugcert-0000001914263178
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Debugging Your App (HarmonyOS)"
updated: "2026-06-01 03:30:07"
---
# Requesting a Debug Certificate

A digital certificate configures signing information for a HarmonyOS app or atomic service. It is used to ensure software code integrity and identity authenticity of the person that releases the app or atomic service. The certificate file is in .cer format and contains information such as the public key and certificate fingerprint (digest).

Certificates are classified into debug certificates and release certificates based on application scenarios.

- Debug certificate: used for debugging an app or atomic service. If only one debugging device is required and automatic signing is supported, you are advised to use automatic signing provided by DevEco Studio. In this case, you do not need to obtain a debug certificate. If you use multiple debugging devices or perform debugging when the network is disconnected, then manual signing is needed. In this case, you need to request a debug certificate and download it.
- Release certificate: used for releasing an app or atomic service. To release an app or atomic service on AppGallery, you need to request a release certificate and download it, which will be used for packaging.

Each account can request up to three debug certificates.

#### Before You Start

- Prepare a CSR file.
- Obtain the permission to access debug certificates for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates and click New certificate.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/LIrUgpRqQLudUwt5ij98mw/en-us_image_0000002527832916.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=C991600EB6434528243A1994B8B752CBEAEA48310D4419030B9138F72BEE5C7F)
3. Enter the certificate information in the New certificate window, and click Submit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/SpeXhCIwSamxzP9ragzfXg/en-us_image_0000001948277617.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFDC569FA9BEBC3B05369881A26BC0CA4E4256650797B91C18FE065AB2B5C743)
  | Parameter | Description |
  | --- | --- |
  | Certificate name | Enter no more than 100 characters. |
  | Certificate type | Select **Debug certificate**. |
  | CSR file | Upload the CSR file you have prepared. |
4. After the certificate request is approved, check information like the certificate name on the Certificates page. Click Download to save the generated certificate to the local device for subsequent signing and debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/DhR1VBQ-RAuo5lPKAX3qjA/en-us_image_0000001969075458.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=30BCB8F93325D411DE25C4F53B9F0E5E656637A03F5992AA27704051E01F6123)
  - A certificate becomes valid once it is successfully requested. Currently, for a developer who has completed identity verification, the debug certificate is valid for one year. For a developer who has not completed identity verification, the debug certificate is valid for 14 days.
  - If the certificate becomes invalid or is revoked, it will no longer be available, and all profiles requested using the certificate will also become invalid or revoked. In this case, you need to request a new certificate and profile.
  - A revoked certificate cannot be restored and all profiles requested using the certificate will become invalid. Exercise caution when performing this operation.

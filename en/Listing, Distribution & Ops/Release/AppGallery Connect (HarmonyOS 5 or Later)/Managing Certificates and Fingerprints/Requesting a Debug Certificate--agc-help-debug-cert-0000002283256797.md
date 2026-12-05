---
title: "Requesting a Debug Certificate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-cert-0000002283256797
fileName: agc-help-debug-cert-0000002283256797
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Certificates and Fingerprints"
updated: "2026-06-01 04:04:30"
---
# Requesting a Debug Certificate

In the debugging phase, you need to configure a debug certificate to perform manual signing. You can request a debug certificate and download it by referring to this document. For details about how to perform manual signing, please refer to [Signing Your App/Atomic Service Manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing#section297715173233).

Each account can request up to three debug certificates.

#### Before You Start

- Prepare a CSR file.
- Obtain the permission to access debug certificates for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates and click New certificate.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/yLkL4p8rSCuHt5bEJhLcEw/en-us_image_0000002527970046.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F33D222926B12056EAE71D608FACA5A95A9AD4BD978ECE8340B6E90BC2208E0)
3. Enter the certificate information in the New certificate window, and click Submit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/ru1vSunVSqC24aF0np_s6w/en-us_image_0000002396365842.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=44CE5889E21412650A5C9F4D40C19BF0C42DB235EC1B85D1DF23B9085CD5864D)
  | Parameter | Description |
  | --- | --- |
  | Certificate name | Custom certificate name, which contains a maximum of 100 characters. |
  | Certificate type | Select **Debug certificate**. |
  | CSR file | Upload the CSR file you have prepared. |
4. After the certificate request is approved, check information like the certificate name on the Certificates page. Click Download to save the generated certificate to the local device for subsequent signing and debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/CCpfTWk4QA2xd-wFm9q2TQ/en-us_image_0000002396525742.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=F07C453946EA52F081A4E42A9D44EB9FFA6443DA3DF3F6FA5F0B74C1FF3462BF)
  - Currently, for a developer who has completed identity verification, the debug certificate is valid for one year. For a developer who has not completed identity verification, the debug certificate is valid for 14 days. If issues such as the app launch being blocked or an app expiration message occur during debugging, first check whether the debug certificate has expired. Once the certificate expires, the app can no longer be properly signed for debugging.
  - In the debugging phase, if you update the debug certificate or configure a public key fingerprint, you need to update the debug profile.
  - If the certificate becomes invalid or is revoked, it will no longer be available, and all profiles requested using the certificate will also become invalid or revoked. In this case, you need to request a new certificate and profile.
  - A revoked certificate cannot be restored and all profiles requested using the certificate will become invalid. Exercise caution when performing this operation.

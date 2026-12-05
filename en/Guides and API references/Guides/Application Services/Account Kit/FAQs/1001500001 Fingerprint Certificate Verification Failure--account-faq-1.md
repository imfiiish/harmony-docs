---
title: "1001500001 Fingerprint Certificate Verification Failure"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-1
fileName: account-faq-1
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:48:27"
---
# 1001500001 Fingerprint Certificate Verification Failure

**Symptom**

Error code 1001500001 is reported upon an API call, indicating a failed fingerprint certificate verification.

**Possible Causes**

1. **client_id** has an incorrect value. (For example, it is set to the project's client ID.)
2. The certificate fingerprint of the app is not configured or incorrectly configured.
3. You have not configured a new certificate fingerprint after replacing the certificate.
4. The public key fingerprint has not taken effect after you have added the fingerprint certificate.
5. The app package signed with a debug certificate is installed, followed by the installation of the same version signed with a release certificate, or vice versa.
6. When the app is running on a HarmonyOS version earlier than HarmonyOS 6.0.0(20), automatic signing is used rather than manual signing.
7. A package signed with a release certificate is used to call the API in the Emulator.

**Solution**

1. Make sure that the client ID in the **module.json5** file of the module whose **module type** is **entry** is correctly set by referring to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/5Kpj9NkMQ_mRKar64bQaXA/en-us_image_0000002828550173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6835A17C6C3782F0960092BE41626F47EB39753A063AB00D758DDC555A6425F)
2. Ensure that the fingerprint certificate of the app is correctly configured in AppGallery Connect. For details, please refer to [Adding a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section7398154810570).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/cg1hTAHiSvSwNcgooS9GrA/en-us_image_0000002800270190.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E8A1E87E72963BF513156AEBB813A715E99923F2C4BF7B67B6B3D9915906856)
3. After the certificate is replaced, reconfigure the new certificate fingerprint.
4. Ten minutes after configuring the public key fingerprint, you can change the value of **versionCode** in the project's **app.json5** file to validate the fingerprint. The following figures show how to change the value of **versionCode**.
5. After the debug certificate is replaced with the release certificate or vice versa, the app version number needs to be updated (by changing the value of **versionCode** in the project's **app.json5** file). The following figures show how to change the value of **versionCode**.
  **Figure 1** Before
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/_Fw2tm27SKC4bfwch3kS-w/en-us_image_0000002800270188.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C42ACAB43BBBBE9A2FF9DC6E624FF6DDBB4F320849AACB5C427F8C4D5CC5CBBF)
  **Figure 2** After
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/ac0iUnOmRLa60j0Buky9dg/en-us_image_0000002800110256.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFE962314CE4C40C3D292F5954C4E20B571970A88AACD1A57079EEB0839F30AD)
6. When the app is running on a HarmonyOS version earlier than HarmonyOS 6.0.0(20), configure signing using the manual signing method. For details, please refer to [Configuring Signing Information and Adding a Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints).
7. Use a package signed with a release certificate to call the API in the Emulator.

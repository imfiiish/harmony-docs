---
title: "1001502014 Necessary Scopes Not Requested"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2
fileName: account-faq-2
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:48:39"
---
# 1001502014 Necessary Scopes Not Requested

**Symptom**

Error code 1001502014 is reported upon an API call, indicating that the app does not have the required scope.

**Possible causes**

1. You have not requested the necessary scope.
2. Once your requested scope is approved, it will take effect within 25 hours.
3. The capability of [obtaining the risk level](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-introduction) is used, but the relevant scope has not been requested.

**Solution**

1. Apply for the necessary scope. For details, please refer to [Requesting Scopes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-config-permissions).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/1SlPTbRXRzyOYOQ2hrU_wQ/en-us_image_0000002828550149.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=22E4333118CCDBAD6E6BC62A1F217CB66DAD42FAF2D538E63C73465EEBF3BE3D)
2. After the scope request is approved, you can change the value of **versionCode** in **app.json5** of your app project to validate the scope.
  **Figure 1** Before
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/JurhTm2UQRqRNODR53N2eA/en-us_image_0000002800270188.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=63CFDC9342682B53F48C62EF21C69E4A5DE2B737DF7B227E4D4652123262C197)
  **Figure 2** After
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/ZsSTX9zmRx27wb12y-jAJw/en-us_image_0000002800110256.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9089225D91B5C8DC9CB1CB2FC2DF1E14DD99351595BDBF0C02C0C6CFF38B8D49)
3. Check whether the capability of obtaining the risk level is required. If yes, apply for the relevant scope by referring to [Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-introduction).

---
title: "Map Not Displayed"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-faq-1
fileName: map-faq-1
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > FAQs"
updated: "2026-12-02 11:48:34"
---
# Map Not Displayed

**Symptom**

The map cannot be loaded.

**Possible causes**

1. Network unavailable.
2. The app identity verification failed or the Map Kit permission is not enabled.
3. Basic preparations are not completed.

**Solution**

1. Check whether the "get network status error, code: 201, message:Permission denied" log entry exists. If the log exists, the app does not have the permission to obtain the network status.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/joeR_Qw8QiS08arzaJbsqg/en-us_image_0000002828550425.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8B8805776B1DA42FC0570BFCDD7116EF93B9B4DBE1E616E8B49A7E1C140298B)
  Add the permission to obtain the network status in the **module.json5** file of your app.
  ```
  {
    "module" : {
      // ...
      "requestPermissions": [
        {
          "name": "ohos.permission.INTERNET",
          "usedScene": {
            "when": "always"
          }
        },
        {
          "name": "ohos.permission.GET_NETWORK_INFO",
          "usedScene": {
            "when": "always"
          }
        }
      ]
    }
  }
  ```
  Search your app logs for "The network is unavailable". If this log entry exists, the device network is faulty. Check the network status.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/MVmwtOrxRwmw1Y_jBjMvsA/en-us_image_0000002828670357.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0702CC3A801DFCD7991D93B4E168AEBC77FF048A63E2E406BE3CE4C89690E28)
2. Search your app logs for "The app does not have map permission". If this log entry exists, the app identity verification failed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/XbWttlR4T_eDtSQcTCsjEA/en-us_image_0000002800270468.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=9941D9B3A2042DA206E9FF04B5595DA8FDEB0741F56B4CBD4F9CCA32C84C909F)
  Search the logs of the **com.huawei.hms.mapservice** process for "App authentication failed. code: 1002600003." If this log entry exists, refer to [1002600003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-map#section1002600003-app-identity-verification-failed) to complete app identity verification.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/Etj6GsCQSIeO3xNaD9Mwxg/en-us_image_0000002800110532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=166F4CA211CD51780C1C33780636039DD8DDDA5C79565A93D470923522D5957D)
3. Complete the basic preparations by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview).

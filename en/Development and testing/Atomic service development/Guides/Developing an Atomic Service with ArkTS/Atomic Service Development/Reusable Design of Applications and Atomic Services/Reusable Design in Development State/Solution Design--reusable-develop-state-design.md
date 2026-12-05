---
title: "Solution Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/reusable-develop-state-design
fileName: reusable-develop-state-design
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Reusable Design of Applications and Atomic Services > Reusable Design in Development State"
updated: "2026-11-19 02:50:18"
---
# Solution Design

#### Multi-team Development

If an application and an atomic service are developed by different teams, build them in separate projects while enabling code reuse.

- Recommended Code Reuse Solution Without Atomic Service Bundle Splitting

- Recommended Code Reuse Solution with Atomic Service Bundle Splitting

#### Solution Without Atomic Service Bundle Splitting

For scenarios where atomic service bundles are not split, this solution is recommended for code reuse.

Using [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package): In an atomic service project, build reusable function modules using HAR. The application then reuses the atomic service's code via the HAR. The solution is designed as in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/b8H7Pd4MT2-FOytwhN5oDQ/en-us_image_0000002152728180.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=02293355194437B38CB0BF42963D3681B5BFC101FBD173B258BD51F7853D7D8C)

#### Solution with Atomic Service Bundle Splitting

In this scenario, there are two code reuse solutions: use solution 1 if the application supports on-demand loading; otherwise, use solution 2.

- Solution 1: Using the [Integrated HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp)
  In the atomic service project, build reusable function modules using the integrated HSP. The application then reuses the atomic service's code via the HSP. The solution is designed as in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/rYOM8ogYSEutqKV8U9F7TA/en-us_image_0000002188087305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=44F77C1B2CC6C4C47FC487ABBAE951CFD2117A731566480BD2B6E15B85FDD25F)
- Solution 2: Using [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package)
  In the atomic service project, build reusable function modules using HAR. The application then reuses the atomic service's code via the HAR. The solution is designed as in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/LVQSM29pRHmRMUoIVlB0Pw/en-us_image_0000002152728176.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=857650650257432554B1522C3B1457730C7D06CF16C294F6CC7E8ACF82E7F5F2)

#### Single-team Development

If an application and an atomic service are developed by the same team, it is recommended to use [multi-target builds](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products) in DevEco Studio to develop both within the same project simultaneously.

- Recommended Code Reuse Solution Without Atomic Service Bundle Splitting

- Recommended Code Reuse Solution with Atomic Service Bundle Splitting

#### Solution Without Atomic Service Bundle Splitting

For scenarios where atomic service bundles are not split, this solution is recommended for code reuse.

Using [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package): In the project, build reusable function modules using HAR. The application then reuses the atomic service's code through this shared HAR. The solution is designed as in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/N5YIpQkUSVOxfkmOBFwtnA/en-us_image_0000002152728172.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=28600992D1F674B4ABBFCA0325071E52C1EF8A7FE47814CB00E8E23A51AA81F6)

#### Solution with Atomic Service Bundle Splitting

In this scenario, there are two code reuse solutions: use solution 1 if the application supports on-demand loading; otherwise, use solution 2.

- Solution 1: Using [HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp)
  In the project, build reusable function modules using HSP. The application then reuses the atomic service's code through this shared HSP. The solution is designed as in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/HXWgRcxWTLei-1g7ovxTtA/en-us_image_0000002188087297.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2F58F150ACBA7139A130A6D9067F5A3903B504A6EAD13AB128B32587765DDDB)
- Solution 2: Using [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package)
  In the project, build reusable function modules using HAR. The application then reuses the atomic service's code through this shared HAR. The solution is designed as in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/Yp1rVAK9TV6K2f9eRequsg/en-us_image_0000002188087301.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA3C83B103FCABE8A1B8A69B8D1B12AE1F6C72F292B0E515E5F9BCED1212E26A)

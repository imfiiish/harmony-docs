---
title: "Using Enhanced Detection for Exception Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ark-exception-detection
fileName: bpta-stability-ark-exception-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > ArkCompiler: Detecting Issues"
updated: "2026-11-23 13:53:47"
---
# Using Enhanced Detection for Exception Information

#### Overview

During ArkTS project development, there may be scenarios where native modules need to be loaded. To obtain more information from the error messages caused by loading these native modules to facilitate your native code issue diagnosis, you can enable the Enhanced Error Info feature.

#### Using Enhanced Error Info

To enable Enhanced Error Info, use either of the following methods:

- Method 1
  Choose **Run** > **Edit Configurations** > **Diagnostics** and select **Enhanced Error Info**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/X6Vh2xZ8QraOgXErZ2ctRA/en-us_image_0000002824005657.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=B983B49EA39E471287F9EF4B0F02C899067C502CB5565B2406B87F2061F54898)

- Method 2
  Run the following command:
  ```
  aa start {abilityName} {bundleName} -E
  ```

#### Using Enhanced Error Info

1. Run or debug the app.
2. With Enhanced Error Info enabled, error messages due to native module loading display more detailed and accurate information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/RCzylJbIQnio8x1MNJAi6g/en-us_image_0000002823965671.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=21ABBF3D7B0DF048166AAEC3B3EFA1667DC0D839CDBCD5F66F817A0122DAF967)

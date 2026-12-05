---
title: "Open Data Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-data-overview-as
fileName: health-data-overview-as
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Health > Development"
updated: "2026-11-19 02:50:24"
---
# Open Data Overview

This section lists the data provided by Health Service Kit. You can request data permissions for your app as needed. In the **Openness Level** column, ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/mkbwZgn6QXOTJNCt7RTiEQ/en-us_image_0000002816266827.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D046C6A56A342AC62D7BC9A1B886EE3D4D9DE279ABC88A40DC4FF16D6498CB5) indicates advanced data that is not open to individual developers. You can access such data by registering as an enterprise developer and requesting the relevant permissions. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/5U6psTT9RHWbbbmAOB36xA/en-us_image_0000002816146905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=F18FA03BD02CBE3BD35ED363A1ACA8EBF2F59AAEF2607C1512DF8D2660E0C114) indicates basic data that is open both to individual and enterprise developers.

Data timeliness depends on actual user behavior. If the wearable is not connected to the phone via Bluetooth or the HUAWEI Health app is not kept alive in the background, data timeliness cannot be ensured. During the development, you need to take extreme situations that may affect data timeliness into consideration, and determine the appropriate data usage scenarios, to ensure the stability of your product/service.

| Category | Sub-Category | Data Item | Openness Level | Data Timeliness | Read Supported | Write Supported |
| --- | --- | --- | --- | --- | --- | --- |
| Sample data | [Daily activities](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-daily-activities-as) | Daily activity data such as step count, calories, and distance | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/L64Aj8GvTN-SbPD5PYgL-A/en-us_image_0000002816146905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF8C40024E8032864F915782049F211B1C7E6C740086B4DB394A5D63BC9A3B2D) | Hourly | Y | N |

For details about the permissions corresponding to each data type, please refer to [Permission Description](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-permission-description-as).

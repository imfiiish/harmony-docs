---
title: "Open Data and Permission Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-permission-description
fileName: health-permission-description
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types"
updated: "2026-12-02 11:49:38"
---
# Open Data and Permission Overview

#### Open Data Overview

This section lists the data provided by Health Service Kit. You can request data permissions for your app as needed. In the **Openness Level** column, ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/A9u7qTYtRTeGhXXCI1zwwQ/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=995B06E687576DD252F0731AE916FE8E453CE2C0F9F4145635C4E627E1B7324D) indicates advanced data that is not open to individual developers. You can access such data by registering as an enterprise developer and requesting the relevant permissions. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/MdWLhqy4TPuhl1EZKgXGcA/en-us_image_0000002828670213.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BEA5F59FFC8A640663DE7441A0E4B02203F29C7D73592355FF55E5BC07FF894) indicates basic data that is open both to individual and enterprise developers.

- Data timeliness depends on actual user behavior. If the wearable is not connected to the phone via Bluetooth or the HUAWEI Health app is not kept alive in the background, data timeliness cannot be ensured. During the development, you need to take extreme situations that may affect data timeliness into consideration, and determine the appropriate data usage scenarios, to ensure the stability of your product/service.
- For details about the permissions corresponding to each data type, please refer to [Permission Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-permission-description).

**Table 1** **Sample data**

| Sub-Category | Data Item | Openness Level | Data Timeliness | Read Supported | Write Supported |
| --- | --- | --- | --- | --- | --- |
| [Daily activities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-daily-activities) | Daily activity data such as step count, calories, and distance | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/mw2E6rifRVin-FZnyKt5AA/en-us_image_0000002828670213.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=35DDF36BD20EA63B4921FE2EEA28F98A9C122FA580C29691403591BFAB341C56) | Hourly | Y | Y |
| [Heart rate](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-heart-rate) | Dynamic heart rate, resting heart rate, and heart rate variability | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/rzEBoUa7SzilSOu1a09cFw/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F0ACA32A4E5475DAF383206062F3D490CAB6E6054AB1CD6B9D42671E3DBD5EB) | Hourly | Y | Y |
| [SpO2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-blood-oxygen) | Instantaneous blood oxygen saturation | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/hUBvmdwHQyKtkvIZ1orG0w/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=E24DE24234CE7541E9A9B5AE0892BF83B4494B5514AB1A82F3BA037F744A8ECF) | Hourly | Y | Y |
| [Stress](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-stress) | Stress score | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/p1DFHz_LTQa68brsnGpQQg/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A939CC4EFAC745E57D3A89CDA2F70F1BB0EB09649E0C28854A2E7040C5AF058) | Hourly | Y | Y |
| [Body temperature](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-body-temperature) | Body temperature and skin temperature | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/AmdGWOCRSguC9R8iOU5x-g/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=A38F76B1C0FF7F27270EFF850DDD3160E72DE02C99AE903A4BF9291011E5A15D) | Minute-level | Y | Y |
| [Blood pressure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-blood-pressure) | Systolic and diastolic blood pressure, pulse, and so on | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/GC0BV71lSpKK_IZENIvLOw/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2FAD6D5D3C823D7805BAA8A7AFDF38BE08ABF751A47719BCD9FAA3CBA11E9D4) | Minute-level | Y | Y |
| [Weight](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-weight) | Weight, body fat rate, BMI, and so on | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/7EZfEfYgRaWrldM8rtin8Q/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=F156DC322DE75B19151FAFBD3F0E394AAF088E50574E2AF70D2E2B09FBCB70EC) | Minute-level | Y | Y |
| [Height](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-height) | Height | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/cxrqx70ESQWn4EYv9JeeEQ/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=85B664A0DC1CF94ADF23BE1912A214715DB9DC0678DD123199784895EB606938) | Minute-level | Y | Y |
| [Emotion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-emotion) | Emotion data | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/s4VSerQiS5ymiV5FwG24NQ/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=3154293A738FED56B978C2E70B7D809DDBEA65987C32BA0B518C2B76620D6AD0) | Hourly | Y | Y |

**Table 2** **Health and workout records**

| Sub-Category | Data Item | Openness Level | Data Timeliness | Read Supported | Write Supported |
| --- | --- | --- | --- | --- | --- |
| [Sleep](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-sleeprecord) | Segment-based sleep sample data and sleep records | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/MPuh9C81Q4GK3t5ZPUGDQg/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=04ADADDA0F4F33FE57E808C7262179D36BFA038C11AAC7A737695D687C888450) | Minute-level | Y | Y |
| [Menstrual cycle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-menstrualcycle) | Menstrual flow, dysmenorrhea severity, physical symptoms, mood, skin condition, ovulation test result, and vaginal spotting | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/JSt9SRteRNKzAclE3jWljg/en-us_image_0000002828550283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=A02FFDCD88545B42FBB3E3D9C10A0543B3B1017A8DF7AC9E592628294576CBC3) | Hourly | Y | N |
| [Workout record data](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-exercisesequence-summary) | Workout records for different modes such as running, cycling, walking, jump rope, and treadmill | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/VfFkgqEDT9mM02Nfjnbvxg/en-us_image_0000002828670213.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F059C78300A1F619C038D402F788BADFB2D0E16E86DB0650073CF63C5AAB79D) | Minute-level | Y | Y |

#### Permission Description

Permissions are required for reading and writing health and fitness data and for managing workout linkage. For details about how to apply for the permissions, please refer to [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply). The following lists the permissions for each data type.

| Data Type | Constant in the HarmonyOS SDK | Read | Write |
| --- | --- | --- | --- |
| Daily activities | [samplePointHelper.dailyActivities.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-3) | Daily activity data (read) | Daily activity data (write) |
| Dynamic heart rate | [samplePointHelper.heartRate.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-5) | Heart rate data (read) | Heart rate data (write) |
| Resting heart rate | [samplePointHelper.restingHeartRate.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-8) | Heart rate data (read) | Heart rate data (write) |
| SpO2 | [samplePointHelper.bloodOxygenSaturation.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant) | SpO2 data (read) | SpO2 data (write) |
| Stress | [samplePointHelper.stress.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-10) | Stress data (read) | Stress data (write) |
| Body temperature | [samplePointHelper.bodyTemperature.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-2) | Body temperature data (read) | Body temperature data (write) |
| Skin temperature | [samplePointHelper.skinTemperature.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-9) | Body temperature data (read) | Body temperature data (write) |
| Blood pressure | [samplePointHelper.bloodPressure.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-1) | Blood pressure data (read) | Blood pressure data (write) |
| Height | [samplePointHelper.height.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-7) | Body fat data (read) | Body fat data (write) |
| Weight | [samplePointHelper.weight.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-11) | Body fat data (read) | Body fat data (write) |
| Emotion | [samplePointHelper.emotion.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-4) | Emotion data (read) | Emotion data (write) |
| Heart rate variability | [samplePointHelper.heartRateVariability.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-6) | Heart rate data (read) | Heart rate data (write) |
| Sleep | [healthSequenceHelper.sleepRecord.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthsequencehelper#constant) [healthSequenceHelper.sleepNapRecord.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthsequencehelper#constant-1) | Sleep data (read) | Sleep data (write) |
| Workout records | [exerciseSequenceHelper.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant) | Workout summary (read) Workout details (read) Workout location details (read) | Workout summary (write) Workout details (write) Workout location details (write) |

- To read/write workout records, apply for the workout summary read/write permission.
- To read/write workout records and associate them with the corresponding details, apply for both the workout summary read/write permission and the workout details read/write permission.
- To read/write workout records where the associated detailed data includes location details, apply for the workout summary read/write permission, workout details read/write permission, and workout location details read/write permission.

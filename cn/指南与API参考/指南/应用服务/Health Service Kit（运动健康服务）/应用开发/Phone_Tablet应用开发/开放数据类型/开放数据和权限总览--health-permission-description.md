---
title: "开放数据和权限总览"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-permission-description
fileName: health-permission-description
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Phone/Tablet应用开发 > 开放数据类型"
updated: "2026-11-30 07:09:25"
---
# 开放数据和权限总览

#### 开放数据总览

当前提供如下Health Service Kit数据，开发者可申请对应数据权限进行应用开发。开放等级中，![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/ekEa9ht9TzOr0x1ySKg7rQ/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AB76D56DE6125D78FE7716861C79C0E57AF2F84B0F2699A38A551FE12AB7135)表示该数据权限为高阶数据，暂不对个人开发者开放。如需使用，请使用企业账号重新注册并申请权限；![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/0LKrgnHdSFmYIx9YMbf9VA/zh-cn_image_0000002826632601.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECC59C09C21A4DA8A26484C4A79DEC41CB1AF31B15CA2E1B951B37AE5C1058C9)表示该数据权限为基础数据，个人及企业开发者均可申请查询/使用。

- 数据及时性体验依赖用户使用方式，若穿戴设备未连接至手机蓝牙、华为运动健康App未设置后台保活等情况下，将无法保证数据及时性体验。开发者需考虑数据及时性体验各类极端情况，综合判断合适的数据使用场景，确保给用户提供的产品/服务的稳定性，保证用户体验。
- 相关数据类型对应权限参考[权限说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-permission-description)。

**表1** **采样数据**

| 数据子类 | 数据项 | 开放等级 | 数据及时性 | 支持读 | 支持写 |
| --- | --- | --- | --- | --- | --- |
| [日常活动](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-daily-activities) | 步数、热量、距离等日常活动数据 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/Oa4wJ4AiTi-X5PzT2O7P8w/zh-cn_image_0000002826632601.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=792FC2CB3BA23FE60C4E4EF7F2CC9096E04171965871A3FFE644DF153D5DB291) | 小时级 | Y | Y |
| [心率](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-heart-rate) | 动态心率、静息心率、心率变异性 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/vZbvPm8QSHWrRXbPP--1nQ/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=D90408F9A196CCA36256552823BC7938864B99ACECE83478F3A41EE425F3B403) | 小时级 | Y | Y |
| [血氧](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-blood-oxygen) | 瞬时血氧饱和度 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/dgEvxyRKSVOsPBtoMDHFIA/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=2536C0ED5524464A3CFB743F3DDA6E313E0E4334CC41039DFDA839FCA0381840) | 小时级 | Y | Y |
| [压力](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-stress) | 压力得分 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/0BclADKHQ2qh6wODnjJ_XQ/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=B292CD30EBCA8903C698D4CFD9FF053D0141CA7746DC5BEBE7EC2A7844C990FB) | 小时级 | Y | Y |
| [体温](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-body-temperature) | 体温、皮肤体温 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/v9x_Ok06Tq-ym8oFuZRE1A/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=38D36A5E21DE41E4052464AD43106052BEADD52944427337865F98BE6E1CA396) | 分钟级 | Y | Y |
| [血压](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-blood-pressure) | 收缩压、舒张压、脉搏等 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/KiGXfJ7PTEaE0NzY7kaKhw/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=552BC3C969111053F2B9950514CA07A62E4267DDCE7B19230877D103DC764994) | 分钟级 | Y | Y |
| [体重](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-weight) | 体重、体脂、BMI等 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/JfeIuGjMQRu0f5D-SLx5JA/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=EABBDB37B6334C933DCB0E28160330E7B492F8C00C4E6FAFE741FD7938B7A2F0) | 分钟级 | Y | Y |
| [身高](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-height) | 身高 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/aywbeDSaTAyu7dSyiboTgw/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2D51B9A084E85CA45B1EA89A4F575C19687FEAD71FE7AD1B30EBF0F12FD73B5) | 分钟级 | Y | Y |
| [情绪](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-emotion) | 情绪数据 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/aNp4a54iQgac0nIkshZj4Q/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0FAF517AF5F561E5EBB49FEDD138A8EB063029938043A23E9256C7FD7841AFD) | 小时级 | Y | Y |

**表2** **健康记录和锻炼记录**

| 数据子类 | 数据项 | 开放等级 | 数据及时性 | 支持读 | 支持写 |
| --- | --- | --- | --- | --- | --- |
| [睡眠](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-sleeprecord) | 睡眠分期采样数据、睡眠记录 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/EjTnsPdsQ-CL0LmYK-Dhvg/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC29FEFA4305DBC27FD17654B5F8FC64D1C64DD324B686E97F0EAB3771265E32) | 分钟级 | Y | Y |
| [生理周期](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-menstrualcycle) | 月经量、痛经程度、身体状况、心情、皮肤状态、排卵检测结果、阴道斑点 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/-4ZxbKMoRvyjgAYIG8ypdg/zh-cn_image_0000002797992734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADD39F20AFE2959B2E3476CC4AD6B36DF8B09EF227FEB66FF15D173C40981A57) | 小时级 | Y | N |
| [锻炼记录数据](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-exercisesequence-summary) | 跑步、骑行、健走、跳绳、跑步机等运动和健身类型 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/9zbDNmauSOmoikwIqmVcCw/zh-cn_image_0000002826632601.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=09CDEC6C18928EFCB7D962997F92B59D1FAD7E74F905BEDA06306DD3761CDDD5) | 分钟级 | Y | Y |

#### 权限说明

运动健康数据读写以及运动联动接口调用需要相应的权限，权限申请参考[申请运动健康服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-apply)，数据类型对应权限如下：

| 数据类型 | Harmony SDK类型常量 | 读权限 | 写权限 |
| --- | --- | --- | --- |
| 日常活动 | [samplePointHelper.dailyActivities.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-3) | 日常活动数据（读） | 日常活动数据（写） |
| 动态心率 | [samplePointHelper.heartRate.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-5) | 心率数据（读） | 心率数据（写） |
| 静息心率 | [samplePointHelper.restingHeartRate.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-8) | 心率数据（读） | 心率数据（写） |
| 血氧 | [samplePointHelper.bloodOxygenSaturation.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量) | 血氧数据（读） | 血氧数据（写） |
| 压力 | [samplePointHelper.stress.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-10) | 压力数据（读） | 压力数据（写） |
| 体温 | [samplePointHelper.bodyTemperature.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-2) | 体温数据（读） | 体温数据（写） |
| 皮肤体温 | [samplePointHelper.skinTemperature.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-9) | 体温数据（读） | 体温数据（写） |
| 血压 | [samplePointHelper.bloodPressure.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-1) | 血压数据（读） | 血压数据（写） |
| 身高 | [samplePointHelper.height.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-7) | 体脂数据（读） | 体脂数据（写） |
| 体重 | [samplePointHelper.weight.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-11) | 体脂数据（读） | 体脂数据（写） |
| 情绪 | [samplePointHelper.emotion.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-4) | 情绪数据（读） | 情绪数据（写） |
| 心率变异性 | [samplePointHelper.heartRateVariability.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-6) | 心率数据（读） | 心率数据（写） |
| 睡眠 | [healthSequenceHelper.sleepRecord.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthsequencehelper#常量) [healthSequenceHelper.sleepNapRecord.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthsequencehelper#常量-1) | 睡眠数据（读） | 睡眠数据（写） |
| 锻炼记录 | [exerciseSequenceHelper.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量) | 锻炼记录概要（读） 锻炼记录详情数据（读） 锻炼记录位置详情数据（读） | 锻炼记录概要（写） 锻炼记录详情数据（写） 锻炼记录位置详情数据（写） |

- 如需读/写锻炼记录，请申请锻炼记录概要的读/写权限。
- 如需读/写锻炼记录且关联对应的详情数据，则需同时申请锻炼记录概要读/写权限、锻炼记录详情数据的读/写权限。
- 如需读/写锻炼记录且关联的详情数据包含位置详情，则需同时申请锻炼记录概要读/写权限、锻炼记录详情数据读/写、锻炼记录位置详情数据的读/写权限。

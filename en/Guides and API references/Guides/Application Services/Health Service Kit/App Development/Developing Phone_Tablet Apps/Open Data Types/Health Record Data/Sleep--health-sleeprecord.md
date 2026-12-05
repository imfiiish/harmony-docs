---
title: "Sleep"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-sleeprecord
fileName: health-sleeprecord
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Health Record Data"
updated: "2026-12-02 11:49:40"
---
# Sleep

#### Nighttime Sleep

This data refers to a complete record lasting more than 3 hours, from falling asleep to waking up, which includes nighttime sleep data and sleep status sample data at each timestamp.

The following table lists the types of health records.

| **Constant** | **Description** | Data Source |
| --- | --- | --- |
| [healthSequenceHelper.sleepRecord.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthsequencehelper#constant) | Nighttime sleep. | Some watches, bands, and so on |

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Sleep** on the Console of HUAWEI Developers.

#### Nighttime Sleep Data Types

Field definition: [healthSequenceHelper.sleepRecord.Fields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthsequencehelper#fields)

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| fallAsleepTime | Earliest sleep onset time for sleep stages. | number | Yes | Millisecond | [0, ∞) |
| wakeupTime | Latest sleep offset time for sleep stages. | number | Yes | Millisecond | [0, ∞) |
| duration | Nighttime/Regular sleep duration (excluding naps). | number | Yes | Second | [0, ∞) |
| bedTime | Earliest bedtime. | number | No | Millisecond | [0, ∞) |
| risingTime | Latest wake-up time. | number | No | Millisecond | [0, ∞) |
| prepareSleepTime | Time when lying down to sleep. | number | No | Millisecond | [0, ∞) |
| shallowDuration | Light sleep duration. | number | No | Second | [0, ∞) |
| deepDuration | Deep sleep duration. | number | No | Second | [0, ∞) |
| dreamDuration | REM duration. | number | No | Second | [0, ∞) |
| wakeDuration | Awake duration. | number | No | Second | [0, ∞) |
| wakeCount | Number of awakenings. | number | No | - | [0, ∞) |
| onBedDuration | Time in bed. | number | No | Second | [0, ∞) |
| recordDuration | Sleep record duration (or the total duration of a manually entered sleep record). | number | No | Second | [0, ∞) |
| sleepEfficiency | Sleep efficiency. | number | No | - | [0,100] |
| sleepScore | Sleep score. | number | No | - | [0,100] |
| deepSleepContinuity | Deep sleep continuity. | number | No | - | [0,100] |
| respiratoryQualityScore | Respiratory quality score. | number | No | - | [0,100] |
| turnOverCount | Rollover count. | number | No | - | [0, ∞) |
| sleepEndReason | Sleep end reason. | number | No | - | [0, ∞) The options are as follows: **0**: sleep monitoring ended manually **1**: sleep monitoring ended automatically **2**: sleep monitoring interrupted **3**: sleep monitoring ended due to a low battery level |
| sleepSymptoms | Sleep symptoms. | string | No | - | - |
| sleepType | Sleep data type. | number | No | - | **1**: TruSleep **2**: regular sleep **3**: manually recorded **4**: recorded by phone If this field is not set, the default value **2** is used. |

#### Associated Detailed Data

Field definition: [healthSequenceHelper.sleepRecord.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthsequencehelper#detailfields)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| sleepSegment | Sleep status sample. | [SleepSegment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#sleepsegment)[] | No |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata-2) | Minute-level | Some watches, bands, and so on |

#### Naps

This data records daytime naps, including nap data and moment-by-moment sleep status sample data.

The following table lists the types of health records.

| **Constant** | **Description** | Data Source |
| --- | --- | --- |
| [healthSequenceHelper.sleepNapRecord.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthsequencehelper#constant-1) | Naps. | Some watches, bands, and so on |

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Sleep** on the Console of HUAWEI Developers.

#### Nap Data Types

- Field definition: healthSequenceHelper.sleepNapRecord.Fields

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| noonDuration | Nap duration. | number | Yes | Second | [0, ∞) |
| noonRecordDuration | Nap record duration. | number | No | Second | [0, ∞) |

#### Associated Detailed Data

- Field definition: healthSequenceHelper.sleepNapRecord.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| sleepSegment | Sleep status sample. | [SleepSegment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#sleepsegment)[] | No |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata-2) | Minute-level | Some watches, bands, and so on |

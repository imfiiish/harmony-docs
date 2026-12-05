---
title: "Reading Health Record Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-healthsequence-manage
fileName: health-wearable-healthsequence-manage
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Managing Health and Fitness Data"
updated: "2026-12-02 11:49:40"
---
# Reading Health Record Data

#### Use Cases

Starting from version 5.1.1(19) Release, the latest health record can be read.

#### API Description

| API | Description |
| --- | --- |
| [readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata-2)<T extends [HealthSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthsequence)>(request: [HealthSequenceReadRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthsequencereadrequest)): Promise<T[]> | Queries the latest health record. |

Currently, the time parameters in **HealthSequenceReadRequest** do not take effect. Only the latest data record on the watch can be returned.

#### Before Getting Started

- Complete the operations in [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply) and [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-configuration-client-id).
- Before calling an API for the first time, call the [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreinit) method to perform initialization.
- Make sure that you have obtained users' authorization for your app to access specific data types by calling the API for [requesting user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-add-permissions#requesting-user-authorization).
- For details about error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice). For FAQs, please refer to [FAQs About Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-faqs).

#### Development Procedure

1. Import the Health Service Kit functional module and related common modules.
  ```
  import { healthStore } from '@kit.HealthServiceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Create a request for querying health records.
  ```
  let healthSequenceReadRequest: healthStore.HealthSequenceReadRequest = {
    healthSequenceDataType: healthStore.healthSequenceHelper.sleepRecord.DATA_TYPE,
    startTime: 1695740400000,
    endTime: 1695769200000,
    readOptions: {
      withDetails: true
    }
  }
  ```
3. Call [readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata-2) to query the data and process the returned result.
  ```
  try {
    const healthSequences = await healthStore.readData(healthSequenceReadRequest);
    hilog.info(0x0000, 'testTag', 'Succeeded in reading data.');
    healthSequences.forEach((healthSequence) => {
      hilog.info(0x0000, 'testTag', `the start time is ${healthSequence.startTime}.`);
      hilog.info(0x0000, 'testTag', `the end time is ${healthSequence.endTime}.`);
      Object.keys(healthSequence.summaries).forEach((key) => {
        hilog.info(0x0000, 'testTag', `the summaries of ${key} is ${healthSequence.summaries[key]}.`);
      });
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag', `Failed to read data. Code: ${err.code}, message: ${err.message}`);
  }
  ```

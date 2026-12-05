---
title: "Managing Workout Records"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-exercisesequence-manage
fileName: health-wearable-exercisesequence-manage
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Managing Health and Fitness Data"
updated: "2026-12-02 11:49:40"
---
# Managing Workout Records

#### Use Cases

Starting from version 5.1.1(19) Release, the latest workout record can be read.

Starting from version 26.0.1, a single workout record can be saved.

#### API Description

| API | Description |
| --- | --- |
| [saveData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoresavedata-1)(exerciseSequence: [ExerciseSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#exercisesequence)[] \| [ExerciseSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#exercisesequence)): Promise<void> | Saves workout records. The input parameter can be a single [ExerciseSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#exercisesequence) or an [ExerciseSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#exercisesequence) array. |
| [readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata-1)<T extends [ExerciseSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#exercisesequence)>(request: [ExerciseSequenceReadRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#exercisesequencereadrequest)): Promise<T[]> | Queries the latest workout record. |

Currently, the time parameters in **ExerciseSequenceReadRequest** do not take effect. Only the latest data record on the watch can be returned.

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
2. Create a query request.
  ```
  // Query the running record.
  const sequenceReadRequest:
    healthStore.ExerciseSequenceReadRequest<healthStore.exerciseSequenceHelper.running.DetailFields> = {
    startTime: 1698040800000,
    endTime: 1698042600000,
    exerciseType: healthStore.exerciseSequenceHelper.running.EXERCISE_TYPE,
    count: 1,
    sortOrder: 1,
    readOptions: {
      withPartialDetails: ['exerciseHeartRate', 'altitude']
    }
  };
  ```
3. Call [readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata-1) to query the data and process the returned result.
  ```
  try {
    const runningSequences =
      await healthStore.readData<healthStore.exerciseSequenceHelper.running.Model>(sequenceReadRequest);
    hilog.info(0x0000, 'testTag', 'Succeeded in reading data.');
    runningSequences.forEach((runningSequence) => {
      hilog.info(0x0000, 'testTag', `the start time is ${runningSequence.startTime}.`);
      hilog.info(0x0000, 'testTag', `the end time is ${runningSequence.endTime}.`);
      Object.keys(runningSequence.summaries).forEach((key) => {
        Object.keys(runningSequence.summaries[key]).forEach((fieldName) => {
          hilog.info(0x0000, 'testTag',
            `the summaries of ${key} field ${fieldName} is ${runningSequence.summaries[key][fieldName]}.`);
        });
      });
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag', `Failed to read data. Code: ${err.code}, message: ${err.message}`);
  }
  ```
4. Call [saveData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoresavedata-1) to save the data and process the returned result.
  ```
  try {
    await healthStore.saveData(runningSequence);
    hilog.info(0x0000, 'testTag', 'Succeeded in saving data.');
  } catch (err) {
    hilog.error(0x0000, 'testTag', `Failed to save data. Code: ${err.code}, message: ${err.message}`);
  }
  ```

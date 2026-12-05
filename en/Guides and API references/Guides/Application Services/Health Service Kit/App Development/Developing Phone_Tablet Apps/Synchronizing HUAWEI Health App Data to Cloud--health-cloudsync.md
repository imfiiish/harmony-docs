---
title: "Synchronizing HUAWEI Health App Data to Cloud"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-cloudsync
fileName: health-cloudsync
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps"
updated: "2026-12-02 11:49:37"
---
# Synchronizing HUAWEI Health App Data to Cloud

#### Use Cases

The HUAWEI Health app may fail to synchronize data to the cloud in a timely manner. As a result, your app may not obtain the user's latest health and fitness data from the Health Service Kit cloud promptly. To address this issue, we allow users to manually trigger data synchronization once your app obtains their authorization.

#### OAuth Scope

To apply for the required scopes, go to **Data Synchronization** > **Manual Data Synchronization** on the Console of HUAWEI Developers.

| Scope | Description |
| --- | --- |
| https://www.huawei.com/healthkit/huaweihealthdata.cloudsync | Allows HUAWEI Health to synchronize personal data to the cloud (based on data synchronization settings in HUAWEI Health). |

This scope is available only to enterprise developer accounts.

#### API Description

| API | Description |
| --- | --- |
| [syncAll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoresyncall)(): Promise<void> | Synchronizes data as proactively triggered by the user. |

#### Before Getting Started

- Complete the operations in [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply) and [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-configuration-client-id).
- Before calling an API for the first time, call the [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreinit) method to perform initialization.
- Use the API for [requesting user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-add-permissions#requesting-user-authorization) to guide the user to grant authorization. For details, please refer to the **scopes** parameter in [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationrequest). Call the manual data synchronization API after the user has authorized data synchronization.
- For details about error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice). For FAQs, please refer to [FAQs About Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-faqs).

#### Development Procedure

1. Import the Health Service Kit functional module and related common modules.
  ```
  import { healthStore } from '@kit.HealthServiceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call [syncAll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoresyncall) to synchronize data and process the returned result.
  ```
  try {
    await healthStore.syncAll();
    hilog.info(0x0000, 'testTag', 'Succeeded in synchronizing data.');
  } catch (err) {
    hilog.error(0x0000, 'testTag', `Failed to synchronize data. Code: ${err.code}, message: ${err.message}`);
  }
  ```

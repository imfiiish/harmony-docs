---
title: "Managing User Authorization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-add-permissions
fileName: health-add-permissions
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps"
updated: "2026-12-02 11:49:35"
---
# Managing User Authorization

#### Use Cases

Your app can initiate the HUAWEI ID sign-in and authorization screens, where users can grant the required data access permissions. Users can choose which data types to authorize and grant only part of the available data permissions.

The user data that your app can operate on is limited to the intersection of the permissions approved by Health Service Kit and those granted by the user.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/AMWRSNfCT_Oq8EyHdjGEYg/en-us_image_0000002800110390.png?HW-CC-KV=V1&HW-CC-Date=20261205T130459Z&HW-CC-Expire=31536000000&HW-CC-Sign=3789FC94DBD3C5E61C87450D8CEAC7825ECC273CCB00A4FE910F1A804F8DF015)

#### API Description

| API | Description |
| --- | --- |
| [requestAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorerequestauthorizations)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#uiabilitycontext-1), request: [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationrequest)): Promise<[AuthorizationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationresponse)> | Requests user authorization. When calling this API, pass the UIAbility context and [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationrequest). Add the data types to be read and written, display the HUAWEI ID authorization screen, and instruct users to complete the authorization. The permissions corresponding to the returned list of data types are the intersection of the permissions [your app has applied for](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply) and those granted by the user. |
| [getAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoregetauthorizations)(request: [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationrequest)): Promise<[AuthorizationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationresponse)> | Queries user authorization. When calling this API, pass [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationrequest) and add data types to query whether users have granted the authorization for these data types. The permissions corresponding to the returned list of data types are the intersection of the permissions [your app has applied for](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply) and those granted by the user. |
| [cancelAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorecancelauthorizations)(): Promise<void> | Cancels all authorization. |

#### Before Getting Started

- Complete the operations described in [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply) and [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-configuration-client-id).
- An API must be called within the lifecycle of a page or custom component. Before calling an API for the first time, call the [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreinit) method to perform initialization.
- For details about error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice). For FAQs, please refer to [FAQs About Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-faqs).

#### Development Procedure

#### Requesting User Authorization

1. Import the Health Service Kit functional module and related common modules.
  ```
  import { healthStore } from '@kit.HealthServiceKit';
  import { common } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Create an authorization request. Ensure that the permissions specified in the authorization parameters have been selected when you applied for Health Service Kit. For details about the permissions, please refer to the [description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-permission-description).
  ```
  let authorizationParameter: healthStore.AuthorizationRequest = {
    readDataTypes: [healthStore.exerciseSequenceHelper.DATA_TYPE, healthStore.samplePointHelper.heartRate.DATA_TYPE],
    writeDataTypes: [healthStore.exerciseSequenceHelper.DATA_TYPE, healthStore.samplePointHelper.heartRate.DATA_TYPE]
  }
  ```
3. Call [requestAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorerequestauthorizations) to request sign-in authorization and process the returned result.
  ```
  try {
    // Obtain the context from the component and ensure that the return value of this.getUIContext().getHostContext() is UIAbilityContext.
    let authorizationResponse =
      await healthStore.requestAuthorizations(this.getUIContext().getHostContext() as common.UIAbilityContext,
        authorizationParameter);
    hilog.info(0x0000, 'testTag', 'Succeeded in requesting authorization.');
    authorizationResponse.writeDataTypes.forEach(dataType => {
      hilog.info(0x0000, 'testTag', `grantedWriteDataType is : ${dataType.name}`);
    });
    authorizationResponse.readDataTypes.forEach(dataType => {
      hilog.info(0x0000, 'testTag', `grantedReadDataTypes is : ${dataType.name}`);
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag', `Failed to request authorization. Code: ${err.code}, message: ${err.message}`);
  }
  ```

#### Querying Authorization

1. Import the Health Service Kit functional module and related common modules.
  ```
  import { healthStore } from '@kit.HealthServiceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Create a permission query request.
  ```
  let queryAuthorizationRequest: healthStore.AuthorizationRequest = {
    readDataTypes: [healthStore.exerciseSequenceHelper.DATA_TYPE, healthStore.samplePointHelper.heartRate.DATA_TYPE],
    writeDataTypes: [healthStore.exerciseSequenceHelper.DATA_TYPE, healthStore.samplePointHelper.heartRate.DATA_TYPE]
  }
  ```
3. Call [getAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoregetauthorizations) to query the permissions and process the returned result.
  ```
  try {
    let queryAuthorizationResponse = await healthStore.getAuthorizations(queryAuthorizationRequest);
    hilog.info(0x0000, 'testTag', 'Succeeded in getting authorization.');
    queryAuthorizationResponse.writeDataTypes.forEach(dataType => {
      hilog.info(0x0000, 'testTag', `grantedWriteDataType is : ${dataType.name}`);
    });
    queryAuthorizationResponse.readDataTypes.forEach(dataType => {
      hilog.info(0x0000, 'testTag', `grantedReadDataTypes is : ${dataType.name}`);
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag', `Failed to get authorization. Code: ${err.code}, message: ${err.message}`);
  }
  ```

#### Canceling Authorization

1. Import the Health Service Kit functional module and related common modules.
  ```
  import { healthStore } from '@kit.HealthServiceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call [cancelAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorecancelauthorizations) to cancel the authorization and process the returned result.
  ```
  try {
    await healthStore.cancelAuthorizations();
    hilog.info(0x0000, 'testTag', 'Succeeded in canceling authorization.');
  } catch (err) {
    hilog.error(0x0000, 'testTag', `Failed to cancel authorization. Code: ${err.code}, message: ${err.message}`);
  }
  ```

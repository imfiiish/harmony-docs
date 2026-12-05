---
title: "Managing User Authorization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-add-permissions-as
fileName: health-add-permissions-as
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Health > Development > Developing the App"
updated: "2026-11-19 02:50:31"
---
# Managing User Authorization

#### Use Cases

Your app can initiate the HUAWEI ID sign-in and authorization screens, where users can grant the required data access permissions. Users can choose which data types to authorize and grant only part of the available data permissions.

The user data that your app can operate on is limited to the intersection of the permissions approved by Health Service Kit and those granted by the user.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/qlgGM1QzQgeoybD_0O07DQ/en-us_image_0000002816266833.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AA77518DE7B374FDD09916C36376139BFD9B80CC61AB606325386E4EEDA4F88)

#### API Description

| API | Description |
| --- | --- |
| [requestAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorerequestauthorizations)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#uiabilitycontext-1), request: [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationrequest)): Promise<[AuthorizationResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationresponse)> | Requests user authorization. When calling this API, pass the UIAbility context and [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#authorizationrequest). Add the data types to be read and written, display the HUAWEI ID authorization screen, and instruct users to complete the authorization. The permissions corresponding to the returned list of data types are the intersection of the permissions [your app has applied for](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-apply-as) and those granted by the user. |
| [cancelAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorecancelauthorizations)(): Promise<void> | Cancels all authorization. |

#### Before Getting Started

- Complete the operations described in [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-apply-as) and [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-configuration-client-id-as).
- Ensure that the permissions specified in the authorization parameters have been selected when you applied for Health Service Kit. For details about the permissions, please refer to the [description](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-permission-description-as).
- An API must be called within the lifecycle of a page or custom component. Before calling an API for the first time, call the [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreinit) method to perform initialization.
- For more information about error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice).

#### Development Procedure

#### Requesting User Authorization

1. Import the Health Service Kit functional module and related public modules.

```
import { healthStore } from '@kit.HealthServiceKit';
import { common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
```

1. Create an authorization request.

```
let authorizationParameter: healthStore.AuthorizationRequest = {
  readDataTypes: [healthStore.samplePointHelper.dailyActivities.DATA_TYPE],
  writeDataTypes: []
}
```

1. Call requestAuthorizations to request sign-in authorization and process the returned result.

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

#### Canceling Authorization

1. Import the Health Service Kit functional module and related public modules.

```
import { healthStore } from '@kit.HealthServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
```

1. Call cancelAuthorizations to cancel the authorization and process the returned result.

```
try {
  await healthStore.cancelAuthorizations();
  hilog.info(0x0000, 'testTag', 'Succeeded in canceling authorization.');
} catch (err) {
  hilog.error(0x0000, 'testTag', `Failed to cancel authorization. Code: ${err.code}, message: ${err.message}`);
}
```

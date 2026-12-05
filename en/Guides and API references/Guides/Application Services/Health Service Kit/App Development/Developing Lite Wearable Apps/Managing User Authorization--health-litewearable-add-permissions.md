---
title: "Managing User Authorization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-add-permissions
fileName: health-litewearable-add-permissions
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps"
updated: "2026-12-02 11:49:31"
---
# Managing User Authorization

#### Use Cases

Starting from version 6.1.1(24), user authorization management is supported.

Your app can initiate the HUAWEI ID synchronization and authorization screens, where users can grant the required data access permissions. Users can choose which data types to authorize and grant only part of the available data permissions. The user data that your app can operate on is limited to the intersection of the permissions approved by Health Service Kit and those granted by the user.

#### API Description

| API | Description |
| --- | --- |
| [requestAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#healthstorerequestauthorizations)(request: AuthorizationRequest): AuthorizationResponse | Requests user authorization. When calling this API, pass [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#authorizationrequest). Add the data types to be read and written, display the HUAWEI ID authorization screen, and instruct users to complete the authorization. The permissions corresponding to the returned list of data types are the intersection of the permissions [your app has applied for](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-permission-description) and those granted by the user. |
| [getAuthorizations](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#healthstoregetauthorizations)(request: AuthorizationRequest): AuthorizationResponse | Queries user authorization. When calling this API, pass [AuthorizationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#authorizationrequest) and add data types to query whether users have granted authorization for these data types. The permissions corresponding to the returned list of data types are the intersection of the permissions [your app has applied for](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-permission-description) and those granted by the user. |

#### Before Getting Started

- [Apply for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply).
- Refer to [Health Service Kit FAQs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-faqs) if needed.

#### Development Procedure

1. Import the Health Service Kit functional module.
  ```
  import healthStore from '@hms.health.store';
  ```
2. Query authorization status.
  ```
  function getAuthorizations() {
    let queryAuthorizationRequest = {
      readDataTypes: [healthStore.healthDataTypes.WORKOUT_SUMMARY],
      writeDataTypes: [healthStore.healthDataTypes.WORKOUT_SUMMARY],
      scopes: ['https://www.huawei.com/healthkit/workout']
    }
  
    try {
      let queryAuthorizationResponse = healthStore.getAuthorizations(queryAuthorizationRequest);
    } catch (err) {
      // Handle the exception.
    }
  }
  ```
3. Initiate a request for user authorization.
  ```
  function requestAuthorizations() {
    let authorizationParameter = {
      readDataTypes: [healthStore.healthDataTypes.WORKOUT_SUMMARY],
      writeDataTypes: [healthStore.healthDataTypes.WORKOUT_SUMMARY],
      scopes: ['https://www.huawei.com/healthkit/workout']
    }
    try {
      let authorizationResponse = healthStore.requestAuthorizations(authorizationParameter);
    } catch (err) {
      // Handle the exception.
    }
  }
  ```

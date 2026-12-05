---
title: "Parsing Want Parameters"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-want-parameter-parsing
fileName: develop-want-parameter-parsing
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Process > Building a Project into the ASCF Paradigm Using a Third-Party Framework (Such as uni-app and Taro)"
updated: "2026-11-19 02:50:16"
---
# Parsing Want Parameters

**Want** is the core object for communication between app components. It is used to launch the target app or atomic service and pass information.

**Figure 1** Want usage

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/MbiPDAguS3qW9DIDHGFsFg/en-us_image_0000002789195638.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=62572F9E95DE4B1D3BB7B47A7322AF9C5CD92F6524A8E88F77069294BCABE540)

#### How to Use

The process of opening a specified page in an ASCF atomic service using **Want** is similar to that of [starting a specified page of a UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-intra-device-interaction#specifying-a-startup-page). However, the ASCF atomic service only receives the **Want** content in a specified format. Therefore, special processing is required when constructing **Want**.

#### Constructing Want

When constructing **Want** in an ArkTS project to launch an ASCF atomic service, you need to set the content in **want.parameters** to follow the structure **{ ascfPara: [key: string]: Object }**.

**ascfPara** data structure

| Parameter | Type | Description | Remarks |
| --- | --- | --- | --- |
| path | string | URL of the page to be redirected to. | 1. If the page specified by **path** does not exist, the home page of the atomic service is displayed. 2. You can pass data by appending URL parameters to **path**. |

Example:

```
let wantInfo: Want = {
  bundleName: 'com.example.app',  // Bundle name of the target atomic service.
  abilityName: 'DetailAbility',   // Name of the target ability.
  parameters: {                   // Parameters to pass.
    ascfPara: {
      "path": "pages/index?data=testData", // Navigate to the pages/index page with the data set to testData.
    }
  }
};
```

#### Passing Parameters

You can launch an atomic service through APIs, App Linking, service notifications, and other methods. The way **Want** parameters are passed varies depending on the launch method. For details, please refer to [Starting Other Atomic Services](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/start-other-atomicservices).

#### Parsing Parameters

You can obtain the passed **Want** parameters in the **onLaunch** or **onLoad** lifecycle of the ASCF atomic service.

```
App({
  onLaunch(options) {        // Listen for the ASCF loading. This callback is triggered when the ASCF initialization is complete to obtain Want parameters.
    let path = options.path;  // Parse Want parameters.
    let data = options.query;
    console.info('data', data);
    console.info('path', path);
  }
});
```

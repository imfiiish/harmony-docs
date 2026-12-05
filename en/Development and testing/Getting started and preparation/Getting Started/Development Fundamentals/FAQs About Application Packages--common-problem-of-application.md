---
title: "FAQs About Application Packages"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application
fileName: common-problem-of-application
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals"
updated: "2026-12-02 11:47:02"
---
# FAQs About Application Packages

#### How Do I Obtain the Fingerprint in the Signature Information?

- Call an API.

You can call [bundleManager.getBundleInfoForSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfoforself) to obtain the application's own **BundleInfo**. **BundleInfo** contains **signatureInfo**, which includes fingerprint information generated using the SHA-256 hash algorithm.

```
import { bundleManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION |
  bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
try {
  bundleManager.getBundleInfoForSelf(bundleFlags).then((bundleInfo:bundleManager.BundleInfo) => {
    console.info('testTag', 'getBundleInfoForSelf successfully. fingerprint: ', bundleInfo.signatureInfo.fingerprint);
  }).catch((err: BusinessError) => {
    console.error('testTag', 'getBundleInfoForSelf failed. Cause: ', err.message);
  });
} catch (err) {
  let message = (err as BusinessError).message;
  console.error('testTag', 'getBundleInfoForSelf failed: %{public}s', message);
}
```

- Use Bundle Manager to obtain the fingerprint information. The fingerprint information is generated using the SHA-256 hash algorithm.

```
hdc shell
# Replace **com.example.myapplication** with the actual bundle name.
bm dump -n com.example.myapplication | grep fingerprint
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/xxKYVG1DTJKR-6lP0P2pQg/en-us_image_0000002800268562.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C46AD34DE997C299BF5622E16279A0FED721E1A27B7070CF39BCAD3A1E2FE16)

- Obtain fingerprint information from the **.cer** certificate file. The fingerprint information is generated using the SHA-1 hash algorithm.
- Obtain fingerprint information using the keytool tool. For details, see [Generating a Signing Certificate Fingerprint](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/appgallerykit-preparation-game-0000001055356911#section147011294331). The fingerprint information is generated using the SHA-256 hash algorithm.

#### What Is appIdentifier?

**appIdentifier**, generated during application signing, is a field in the [profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) and is the unique identifier of an application. There are two ways to generate an application identifier:

1. Randomly generate the appIdentifier field through automatic signing on DevEco Studio. Signing on different devices or re-signing will result in different values of appIdentifier.
2. The appIdentifier field in the debug profile or release profile is fixed if you manually sign and request a profile in AppGallery Connect. This field comes from the App ID generated when the application is created in AppGallery Connect and is distributed by the cloud. In this case, the appIdentifier field does not change along the application lifecycle, including version updates, certificate changes, public and private key changes, and application transfers.

Therefore, manual signing is recommended in scenarios where **appIdentifier** must remain unchanged, such as cross-device debugging, cross-application interaction debugging, or multi-user development with a shared key. For details, see [Configuring a Debug Signature](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing).

#### How Do I Obtain appIdentifier from Application Information?

- You can call bundleManager.getBundleInfoForSelf to obtain the bundle information, which contains the signature information, and signature information in turn contains the appIdentifier.

```
import { bundleManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION |
  bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
try {
  bundleManager.getBundleInfoForSelf(bundleFlags).then((bundleInfo:bundleManager.BundleInfo) => {
    console.info('testTag', 'getBundleInfoForSelf successfully. appIdentifier:', bundleInfo.signatureInfo.appIdentifier);
  }).catch((err: BusinessError) => {
    console.error('testTag', 'getBundleInfoForSelf failed. Cause:', err.message);
  });
} catch (err) {
  let message = (err as BusinessError).message;
  console.error('testTag', 'getBundleInfoForSelf failed:', message);
}
```

- Use the bm tool.

```
hdc shell
# Replace **com.example.myapplication** with the actual bundle name.
bm dump -n com.example.myapplication | grep appIdentifier
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/uzFmIDIDQFCxdbsp1b3GFA/en-us_image_0000002800108624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C67E7CD7EB2948E672E20EB86736B747C94E52729A10261A94F37AA425ADA1F)

If **appIdentifier** is empty, for example, because the signing file is outdated, you can use [appId](#what-is-appid) as the unique identifier of the application.

#### What Is appId?

**appId**, the unique identifier of an application, consists of a bundle name, underscore (_), and Base64-encoded public key of the certificate. Since it changes with the public key of the signing certificate, you are advised to use [appIdentifier](#what-is-appidentifier) as the unique identifier of an application.

#### How do I obtain appId from application information?

- You can call bundleManager.getBundleInfoForSelf to obtain the bundle information, which contains the signature information, and signature information in turn contains the appId.

```
import { bundleManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION |
  bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
try {
  bundleManager.getBundleInfoForSelf(bundleFlags).then((bundleInfo:bundleManager.BundleInfo) => {
    console.info('testTag', 'getBundleInfoForSelf successfully. appId:', bundleInfo.signatureInfo.appId);
  }).catch((err: BusinessError) => {
    console.error('testTag', 'getBundleInfoForSelf failed. Cause:', err.message);
  });
} catch (err) {
  let message = (err as BusinessError).message;
  console.error('testTag', 'getBundleInfoForSelf failed:', message);
}
```

- Use the bm tool.

```
hdc shell
# Replace **ohos.app.hap.myapplication** with the actual bundle name.
bm dump -n ohos.app.hap.myapplication |grep '"appId":'
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/TeIVp77-QlGbOd7duVLiEA/en-us_image_0000002828548519.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=68C0224B4C670F17C1E5C587D451136DF27665B92016AD00BF1E850A16CB9092)

#### Application UID

A UID is a unique identifier used by the system for [application sandbox](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/access-token-overview#application-sandbox) isolation. It is assigned to each application process to ensure runtime isolation between applications, such as file system isolation and memory space isolation.

The UID is generated as follows: uid = userId * 200000 + (bundleId % 200000). Here, % is the modulo operation, which calculates the remainder of bundleId divided by 200000. userId indicates the user ID where the app is to be installed, and can be obtained through the [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9) API. bundleId indicates the unique ID of the app, an integer ranging from 10000 to 65535 that is used only within the system. It can be obtained by reverse calculation from uid and userId.

#### How to Obtain the Application UID?

- Use the bm tool.

```
hdc shell
# Replace **ohos.app.hap.myapplication** with the actual bundle name.
bm dump -n ohos.app.hap.myapplication |grep uid
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/x7e3-RCnT7GF3gALkwQ45Q/en-us_image_0000002828668445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=64B11A9198BF5BD3C383C053EEF6A406587F53A2151E4F68F21A7043D59C85D2)

- You can call bundleManager.getBundleInfoForSelf to obtain its own BundleInfo application package information. For sample code, see How do I obtain appId from application information?. The value is obtained through bundleInfo.appInfo.uid.

#### What is the difference if the called module is an HSP or HAR?

When the HSP module and HAR module are called, the main difference lies in that the input parameters for calling napi_load_module_with_info to load the module are different when the Module2 (HSP/HAR) module Native calls the Module2 (HSP/HAR) module ArkTS. Other processes are the same.

1. If the called module (Module 2) is a HAR:
  As shown in the figure, after compilation and building, the HAR module is packaged into each module. Therefore, the entry module is still the HAP module. The module name of the second parameter in **napi_load_module_with_info** must be the name of the dependent HAR defined in the **oh-package.json5** file of the HAP module, not the actual name of the HAR module.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/cVeinF-1TSeUqPrPSEJwVQ/en-us_image_0000002800268564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=5847C9D0FF94A7C4AE10C589945A3380CBE624EF978CA4A579AB40AFD662F846)
2. If the called module (Module 2) is an HSP:
  When the called module Module2 is an HSP, the HSP is an independent module and its entry module is the HSP itself. Therefore, the module name of the second parameter in **napi_load_module_with_info** is the name of the HSP itself.

#### What can I do if the ArkTS file of the HAR or HSP module cannot be found?

**Symptom**

When the ArkTS file of a HAR/HSP module is called, the following error message is displayed:

```
Error message:Cannot find module 'staticModule/src/main/ets/utils/Util' imported from 'com.xxxx.crossmodulereference/entry'.
```

**Possible Causes**

The **useNormalizedOHMUrl** settings parameter in the project-level **build-profile.json5** file is set to false.

**Solution**

Add the following configuration to **build-profile.json5** of the calling module:

```
// ...
  "buildOption": {
    // ...
    "arkOptions" : {
      "runtimeOnly" : {
        "packages": [
          "static_module"
        ]
      }
    }
  },
  // ...
```

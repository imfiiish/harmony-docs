---
title: "Making Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-prepare-0000002306311921
fileName: agc-help-release-app-prepare-0000002306311921
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS App"
updated: "2025-07-28 08:10:30"
---
# Making Preparations

Before releasing your app, learn about the AppGallery review requirements and prepare the required documents and resources in advance to ensure a smooth and quick review process.

1. Go to AppGallery Review Guidelines to learn about the rules and requirements for releasing an app on AppGallery.
2. Complete the self-check on your package and ensure that it meets the following requirements.
  | Item | Description |
  | --- | --- |
  | APP package name | The value of **bundleName** configured in the package must be the same as that you have set when [creating the HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506) in AppGallery Connect. |
  | APP package signature | When compiling a release package in DevEco Studio, use a [release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729) and a [release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) to sign the package. |
  | APP package size | The size cannot exceed 4 GB. |
  | Size of the HAP in the APP package | After you upload your APP package, AppGallery Connect will verify the size of each HAP in the APP package and determine whether the size meets the requirements of the device types that the HAP declares to support. If the APP package size is valid but an HAP size is too large, the system will display a message. In this case, the APP package will also fail to be uploaded. Therefore, you need to ensure that each HAP meets the size requirements: Restrictions on the HAP size limit for different device types:4 GB for phones, tablets, or PCs/2-in-1 devices2 GB for smart watches and Vision devices20 MB for sports watches For a HarmonyOS app package that supports only one device type, the size of an HAP cannot exceed the upper limit supported by that device type. For example, if a HarmonyOS app package supports only sports watches, the size of the HAP cannot exceed 20 MB.For a HarmonyOS app package that supports multiple device types, if an HAP in the APP package supports a single device type, the size of the HAP cannot exceed the upper limit supported by that device type. If an HAP in the APP package supports multiple device types, the size of the HAP cannot exceed the smallest upper limit supported by these device types. |
  | Type of the HAP in the APP package | All HAPs in a HarmonyOS app package must be non-installation-free. Specifically speaking: For an app adopting the FA model, ensure that the **installationFree** field in **src/main/config.json** of every HAP is set to **false**.For an app adopting the stage model, ensure that **bundleType** in **AppScope/app.json5** is set to **app**. (If **bundleType** does not exist in the file, then the app is regarded as an app by default.) |
  | API version | The API version of the APP package must be 10 or later. |
  | Content in the APP package | If the API version is 11 or later, the package must not contain debug information. Check the **module.json** file of each HAP/HSP in the package and ensure that **debug** is not set to **true**.The value of **label** in the **app.json5** file cannot be empty, and same-level folders and files under the **entry** directory cannot have the same name. |
3. Prepare materials and information required for release in advance.
  | Item | Description | Needed for Apps Released in the Chinese Mainland | Needed for Apps Released Outside the Chinese Mainland |
  | --- | --- | --- | --- |
  | Assets for supported languages | Prepare the icon, screenshots, and videos to be displayed on the app details page. For details, please refer to [Asset Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-app-visual-asset-spec-0000002277607976). | Yes | Yes |
  | Privacy permission description | Before submitting your app, check whether it needs to access users' personal information. If so, prepare the permission description, device scope, usage scenario video, permission usage reason, and so on. | Yes | Yes |
  | Privacy statement | If you have a website that describes your privacy policy, provide its URL. Alternatively, you can use the [privacy statement hosting service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-privacy-policy-overview-0000002316881805) to generate your privacy statement in advance. | Yes | Yes |
  | Electronic copyright certificate | Prepare the electronic copyright certificate for your app. | Yes | No |
  | App copyright certificate or agency certificate | Prepare required qualification documents based on the category of your app by referring to [Business License and Certificate Review Requirements for Apps](https://developer.huawei.com/consumer/en/doc/app/80301). | Yes | No |

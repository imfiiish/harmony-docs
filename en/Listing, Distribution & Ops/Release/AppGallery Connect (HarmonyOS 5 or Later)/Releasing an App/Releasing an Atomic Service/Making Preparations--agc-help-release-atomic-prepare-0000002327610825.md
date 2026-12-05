---
title: "Making Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-prepare-0000002327610825
fileName: agc-help-release-atomic-prepare-0000002327610825
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing an Atomic Service"
updated: "2025-07-28 08:10:30"
---
# Making Preparations

Before releasing your atomic service, learn about the AppGallery review requirements and prepare the required documents and resources in advance to ensure a smooth and quick review process.

1. Go to Atomic Service Review Guidelines to learn about the rules and requirements for releasing an atomic service on AppGallery.
2. Complete the self-check on your package and ensure that it meets the following requirements.
  | Item | Description |
  | --- | --- |
  | APP package signature | When compiling a release package in DevEco Studio, use a [release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729) and a [release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) to sign the package. |
  | APP package size | 10 MB or less. |
  | Size of each module in the APP package | For an atomic service adopting the stage model:The size of each module of any type in your atomic service must not exceed 2 MB.The total size of a module and the [Harmony Shared Packages (HSPs)](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hsp) it depends on via the dependency mechanism is 2 MB at most. NOTE: **If an HSP is required by both an entry package and subpackages, it is only counted in the size of the entry package and not again in the subpackages.** For example, if an atomic service contains an **entry** package and subpackage 1, the **entry** package depends on HSP 1 and HSP 2, and subpackage 1 depends on HSP 1 and HSP 3, then the size of the **entry** package = **entry** package itself + HSP 1 + HSP 2, and the size of subpackage 1 = subpackage 1 itself + HSP 3. The total size of all modules for a device type of an atomic service is 10 MB at most. For an atomic service adopting the FA model: The size of each HAP is 10 MB at most. |
  | Type of the HAP in the APP package | All HAPs in an atomic service package must be installation-free. Specifically speaking:For an atomic service adopting the stage model, ensure that the **bundleType** field in **AppScope/app.json5** is set to **atomicService**.For an atomic service adopting the FA model, ensure that the **installationFree** field in **src/main/config.json** of every HAP is set to **true**. |
  | Number of modules in the APP package | For an atomic service adopting the stage model: For a device type, there can be only one **entry** package and 0 to *N* **feature** packages or HSPs.For an atomic service adopting the FA model: For a device type, there can be only one **entry** package and no **feature** package or HSP. |
  | API version | The API version of the APP package must be 10 or later. |
  | Content in the APP package | If the API version is 11 or later, the package must not contain debug information. Check the **module.json** file of each HAP/HSP in the package and ensure that **debug** is not set to **true**.The value of **label** in the **app.json5** file cannot be empty, and same-level folders and files under the **entry** directory cannot have the same name.Starting from API version 11, atomic services can use only atomic service APIs. Other APIs (such as C APIs) are not allowed. Ensure that the package does not contain .so files. |
3. Prepare materials and information required for release in advance.
  | Item | Description |
  | --- | --- |
  | Assets for supported languages | Prepare the icon, screenshots, and videos to be displayed on the atomic service details page. For details, please refer to [Asset Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-app-visual-asset-spec-0000002277607976). |
  | Privacy permission description | Before submitting your atomic service, check whether it needs to access users' personal information. If so, prepare the permission description, device scope, usage scenario video, permission usage reason, and so on. |
  | Privacy statement | Use the [privacy statement hosting service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-privacy-policy-overview-0000002316881805) to generate a privacy statement in advance. |
  | Qualification documents | Prepare required qualification documents based on the category of your atomic service by referring to [Business License and Certificate Review Requirements for Atomic Services](https://developer.huawei.com/consumer/en/doc/app/80302). |

---
title: "How do I resolve the 'Incorrect settings found in the build-profile.json5 file' error during a project check?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-2
fileName: faqs-project-management-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:17"
---
# How do I resolve the "Incorrect settings found in the build-profile.json5 file" error during a project check?

**Solution**

1. Check the project-level build-profile.json5 file against the following specifications. Pay special attention to the positions and formats of compatibleSdkVersion, targetSdkVersion, and runtimeOS.
  ```
  {
    "app": {
      "signingConfigs": [],
      "products": [
        {
          "name": "default",
          "signingConfig": "default",
          "compatibleSdkVersion": "4.0.0(10)", //Specify the minimum version compatible with HarmonyOS applications/services. The version number needs to be changed to "4.0.0 (10)", please use English carefully And ()
          "targetSdkVersion": "4.0.0(10)",     //Specify the target version for HarmonyOS applications/services. If not set, the default is compatibleSdkVersion
          "runtimeOS": "HarmonyOS",            //Designated as HarmonyOS/OpenHarmony
        }
      ],
      // ...
  }
  ```
2. Make sure runtimeOS is configured under products in the project-level build-profile.json5 file. Check for and delete the runtimeOS configuration from all module-level build-profile.json5 files.

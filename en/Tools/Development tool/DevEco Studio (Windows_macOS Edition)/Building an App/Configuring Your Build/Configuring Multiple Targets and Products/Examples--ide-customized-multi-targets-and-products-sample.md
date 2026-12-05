---
title: "Examples"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products-sample
fileName: ide-customized-multi-targets-and-products-sample
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Configuring Your Build > Configuring Multiple Targets and Products"
updated: "2026-12-03 06:51:21"
---
# Examples

Assume that you want your app to come in the following editions:

1. Community edition: a free edition that provides most essential features for individual developers, but does not support certain customized features or technical support.

2. Ultimate edition: a paid edition that offers complete access to all essential features, plus customized features and technical support, for individual, government, and enterprise developers.

As the Community and Ultimate editions share some features while each also has its own unique features, you may want to implement them through one-time development with differentiated configurations so that they can be developed, previewed, packaged, and debugged in multiple specific running environments.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/4GNQYZrVQQu3NlGyW8Kpmw/en-us_image_0000002821743149.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C54406EEEE767135BC07C5253E5F72D3C089B5A12B79266E23666E7E3FE16BA)

1. App editions may differ in various aspects, including name, icon, and version statement. To add differentiators, add products under app{} > products[] in the project-level build-profile.json5 file. In this example, products Community and Ultimate are added, and fields customized as required.
  ```
  {
    "name": "Ultimate",
    // Configure the signature information for the Ultimate edition.
    "signingConfig": "Ultimate",
    // Bundle name for the Ultimate edition
    "bundleName": "com.example.ultimate.app",
    // App icon for the Ultimate edition
    "icon": "$media:app_icon",
    // App label for the Ultimate edition
    "label": "$string:app_name",
    "versionCode": 10000,
    "versionName": "1.0.0",
    // Resource directories for the Ultimate edition
    "resource": {
      "directories": [
        "./AppScope/ultimateRes"
      ]
    },
    // Product name for the Ultimate edition
    "output": {
      "artifactName": "ultimate_version"
    },
    "bundleType": "app",
    "compatibleSdkVersion": "26.0.1",
    "runtimeOS": "HarmonyOS"
  },
  {
    "name": "Community",
    "signingConfig": "Community",
    // Configure the signature information for the Community edition.
    "bundleName": "com.example.community.app",
    // Bundle name for the Community edition
    "icon": "$media:app_icon",
    // App icon for the Community edition
    "label": "$string:app_name",
    // App label for the Community edition
    "versionCode": 10000,
    "versionName": "1.0.0",
    // Resource directories for the Community edition
    "resource": {
      "directories": [
        "./AppScope/communityRes"
      ]
    },
    // Product name for the Community edition
    "output": {
      "artifactName": "community_version"
    },
    "bundleType": "app",
    "compatibleSdkVersion": "26.0.1",
    "runtimeOS": "HarmonyOS",
  }
  ```
2. You may want your app editions to deliver scenario-specific features. For example, in the Ultimate edition, feature A is free of charge on phones and paid on TVs; in the Community edition, the splash screen for feature B renders differently on 2-in-1 devices and wearables. In this case, you can define two targets in the module-level build-profile.json5 file: vip and free.
  ```
  {
    "name": "vip",
    // Product name for the vip target
    "output": {
      "artifactName": "vipVersion"
    },
    // Source code file for a specific page of the vip target
    "source": {
      "pages": [
        "pages/vipIndex"
      ]
    },
    // Resource directories for the vip target
    "resource": {
      "directories": [
        "./src/main/ultimateRes"
      ]
    },
    "config": {
      // Device types to which the vip target applies
      "deviceType": [
        "phone",
        "tablet",
        "2in1"
      ]
    }
  },
  {
    "name": "free",
    // Product name for the free target
    "output": {
      "artifactName": "freeVersion"
    },
    // Source code file for a specific page of the free target
    "source": {
      "pages": [
        "pages/freeIndex"
      ]
    },
    // Resource directories for the free target
    "resource": {
      "directories": [
        "./src/main/communityRes"
      ]
    },
    "config": {
      // Device types to which the free target applies
      "deviceType": [
        "phone",
        "tablet"
      ]
    }
  }
  ```
3. After adding products and targets, specify the mappings in applyToProducts under targets[] of modules[] in the project-level build-profile.json5 file. to specify which products to which the current target applies.
  ```
  "targets": [
    {
      "name": "default",
      "applyToProducts": [
        "default",
        "Community",
        "Ultimate"
      ]
    },
    {
      "name": "free",
      "applyToProducts": [
        "default",
        "Community"
      ]
    },
    {
      "name": "vip",
      "applyToProducts": [
        "default",
        "Ultimate"
      ]
    }
  ]
  ```
  According to the preceding configuration:
  - The default target applies to products default, Ultimate, and Community.
  - The vip target applies to products default and Ultimate.
  - The free target applies to products default and Community.
4. Before starting a build, you can change the product-target mapping from the UI to create the required App Pack or HAP.
  For example, to build an app of the Ultimate edition with the VIP features, set **product** to **Ultimate** and **target** to **vip**, and then click **Apply**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/bpyjcyrYTsabDN7HCVWN-A/en-us_image_0000002793023206.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B67F30842BACCA074C77BEB913F3B33F7C738B4FCABA77D3818CE94624B5FEA)
  View the build product.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/pBTscbS8QqeSGfZnEnr1HA/en-us_image_0000002792863240.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF2442C12B07E0262BCF2E074042DADB1E00D064703E50336CDD99644E5B2FAD)

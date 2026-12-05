---
title: "Introduction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-config-ohos-guide
fileName: ide-hvigor-config-ohos-guide
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Customizing Your Build > Dynamically Modifying the Build Configuration"
updated: "2026-12-03 06:51:17"
---
# Introduction

Hvigor supports the reception of some build configurations in the **hvigorfile.ts** file to achieve dynamic modification of the build configurations and to apply them into the build process and results.

Currently, there are two implementation methods:

- (Recommended) Based on the Hvigor hook capability, dynamically configure settings through the plugin context.
- (Not recommended) Export dynamic configurations in hvigorfile.ts using the overrides keyword.

#### Using Hooks and Plug-in Context to Implement Dynamic Configuration

For the stage model, Hvigor allows operations on the following configuration files read from the disk.

- build-profile.json5 file for each hvigorNode
- module.json5 file
- app.json5 file
- dependency, devDependency, dynamicDependency, and version settings in the module-level oh-package.json5 files

Currently, you can directly access and dynamically modify configurations through the context provided by the Hvigor object, and apply them to the build process and results.

In **hvigorfile.ts** or **hvigorconfig.ts** files, you can use the APIs provided by Hvigor to implement this capability.

Compared with the **overrides** capability mentioned below, dynamically modifying the build configurations through hooks and plugin context is more flexible, easier to understand, and more comprehensive in functionality. This method is recommended. For details, see [(Recommended) Using Hooks and Plugin Context to Implement Dynamic Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-config-ohos-sample#section67131365449).

#### Exporting Dynamic Configurations in hvigorfile.ts Using the overrides Keyword

In **hvigorfile.ts**, receive build configurations in the **config.ohos** property of the exported object:

```
export default {  
    system: hapTasks,  
    config: {  
        ohos: {
            // ...
        }    
    }
}
```

Currently, the **config.ohos** property in the project-level **hvigorfile.ts** file provides the following fields:

- overrides: defines the fields that will override the corresponding existing configurations during the build process.
  - signingConfig: indicates signing configuration and corresponds to signingConfigs in build-profile.json5.
    - type
    - material
      - certpath
      - storePassword
      - keyAlias
      - keyPassword
      - profile
      - signAlg
      - storeFile
  - appOpt: corresponds to the configuration field in app.json5.
    - bundleName
    - bundleType
    - icon
    - label
    - vendor
    - versionCode
    - versionName

Currently, the **config.ohos** property in the module-level **hvigorfile.ts** file provides the following fields:

- overrides: defines the fields that will override the corresponding existing configurations during the build process.
  - buildOption: corresponds to buildOption in build-profile.json5.
    - arkOptions
    - externalNativeOptions
    - napiLibFilterOption
    - nativeLib
    - resOptions
    - sourceOption

Parameters configured in **overrides** are given a higher priority than the corresponding parameters in other configuration items.

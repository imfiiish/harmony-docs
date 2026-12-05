---
title: "Converting HSP to HAR"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hsp-to-har
fileName: hsp-to-har
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals > Typical Scenarios Development"
updated: "2026-12-02 11:47:04"
---
# Converting HSP to HAR

The HSP has requirements on the consistency of bundle names and signatures. Installing an HSP file in the debugging phase may cause many integration issues during multi-module development. In this case, you are advised to use the HAR file instead. This topic describes how to convert an HSP project to an HAR project by changing the configuration items.

Before reading this topic, you should learn the following concepts first: [HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp), [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package), [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file), [hvigorfile.ts](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-config-ohos-guide), [oh-package.json5](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-oh-package-json5), and [build-profile.json5](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app).

There are differences when some components and modules are integrated and used in the HAP, HSP, and HAR. For example, separate constraints are provided on loading the Worker thread file in the HAR compared with that in the HSP. For details, see [Precautions for File URLs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-introduction#precautions-for-file-urls). Therefore, after HSP is converted to HAR by performing the following steps, pay attention to the corresponding components and modules and perform adaptation.

#### How to Convert

1. In the **module.json5** file of the HSP module, change the value of the **type** field to **har** and delete the **deliveryWithInstall** and **pages** fields.
  ```
  {
    "module": {
      "name": "har",
      "type": "har",
      "deviceTypes": [
        "tablet",
        "2in1"
      ]
    }
  }
  ```
2. Delete the **main_pages.json** file from the **resource\base\profile** folder.
3. Replace the content in the **hvigorfile.ts** file of the HSP module with the following:
  ```
  // MyApplication\library\hvigorfile.ts
  import { harTasks } from '@ohos/hvigor-ohos-plugin';
  
  export default {
    system: harTasks,  // Change this field to harTasks.
    plugins:[]
  }
  ```
4. Delete the **packageType** configuration from the **oh-package.json5** file.
5. Delete **targets** from the HSP configuration of the **modules** module in the project-level **build-profile.json5** configuration file.

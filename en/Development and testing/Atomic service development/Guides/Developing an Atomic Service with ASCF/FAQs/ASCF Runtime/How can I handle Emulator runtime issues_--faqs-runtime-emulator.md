---
title: "How can I handle Emulator runtime issues?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-runtime-emulator
fileName: faqs-runtime-emulator
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Runtime"
updated: "2026-11-19 02:50:14"
---
# How can I handle Emulator runtime issues?

**Symptom**

The ASCF fails to start properly on the Emulator, and the error message "Failed to install the HAP or HSP because the dependent module does not exist." is displayed.

The error information is as follows:

```
Install Failed: error: failed to install bundle.

code:9568305

error: Failed to install the HAP or HSP because the dependent module does not exist.
```

**Possible causes**

The version of the runtime on which the project depends may be later than that on the Emulator.

**Solution**

The ASCF runtime on the Emulator cannot be installed or upgraded. Therefore, the version specified by the framework cannot be later than the version preset on the Emulator. You need to modify the project configuration.

1. Obtain the version number of the ASCF runtime on the Emulator.
  For details about how to configure the hdc environment, see [(Optional) Running hdc on CLI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc#optional-running-hdc-on-cli). Run the following command to obtain the version number:
  ```
  hdc shell bm dump-shared -n com.huawei.hms.ascfruntime
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/AV6T__wYSTGeJ13y1tXsoQ/en-us_image_0000002789195664.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=9426070C59CD8FA6407BAB2E119931E1BA3942C1630009481A56CF070860D7CA)
2. Modify the project configuration.
  For example, when **versionName** is **1.0.10.300**, change **"@atomicservice/ascfapi": "^1.0.6"** in the **entry/oh-package.json5** configuration file to **"@atomicservice/ascfapi": "1.0.10"**, and then synchronize the project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/Zwsw3w9MQEGeJAnqLKNhZg/en-us_image_0000002818195129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=79E5B1202EEBBBE8201A2E19B826F3EB24643A5AA1ED039F82FBADAE0787E98F)

To check whether the current environment is the Emulator environment, run the following command:

```
hdc shell param get const.product.model
```

If the result is **emulator**, the current environment is the Emulator environment.

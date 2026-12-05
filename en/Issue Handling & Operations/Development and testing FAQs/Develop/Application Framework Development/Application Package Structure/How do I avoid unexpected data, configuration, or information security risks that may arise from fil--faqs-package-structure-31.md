---
title: "How do I avoid unexpected data, configuration, or information security risks that may arise from files under the module being packaged into a HAR file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-31
fileName: faqs-package-structure-31
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:33"
---
# How do I avoid unexpected data, configuration, or information security risks that may arise from files under the module being packaged into a HAR file?

1. Configure the .ohpmignore file: If certain source files or directories in your project do not need to be included in the HAR package, create a .ohpmignore file in the module directory. Add the names or paths of the files and folders you want to exclude during packaging. During the build process, DevEco Studio will automatically ignore the listed files and folders.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/QCDqCmHaTqKtdSWcXcgW-g/en-us_image_0000002194318100.png?HW-CC-KV=V1&HW-CC-Date=20261205T130703Z&HW-CC-Expire=31536000000&HW-CC-Sign=F979DD9F1FCF8912632DE168219C6C22852E5406717AB27F1238A1DB640124CF)
  After modifying the .ohpmignore configuration, delete the module's **build** folder; alternatively, in DevEco Studio, choose **Build** > **clean project**, and then package the module.
2. Build a closed-source HAR, which has its code obfuscated. Without sharing its source code, a closed-source HAR enables sharing of components and resources with other modules and even projects. For details, see Building in Release Mode.
3. Enable code obfuscation to protect code assets: There are constraints on using code obfuscation: It is supported only in projects developed based on the stage model; takes effect when the build mode is release; requires that neither the module nor the HAR and HSP it depends on have obfuscation disabled.
  To use code obfuscation, open the module-level **build-profile.json5** file and configure the obfuscation settings in the **obfuscation** field.
  - enable: whether to enable obfuscation.
  - files: path of the obfuscation rule file.
  The following is a configuration example:
  ```
  {
    "apiType": "stageMode",
    "buildOption": {
    },
    "buildOptionSet": [
      {
        "name": "release",
        "arkOptions": {
          "obfuscation": {
            "ruleOptions": {
              "enable": true,
              "files": [
                "./obfuscation-rules.txt"
              ]
            }
          }
        }
      },
    ],
    // ...
  }
  ```
  For details, see [Using Obfuscation for Code Hardening](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-obfuscation).

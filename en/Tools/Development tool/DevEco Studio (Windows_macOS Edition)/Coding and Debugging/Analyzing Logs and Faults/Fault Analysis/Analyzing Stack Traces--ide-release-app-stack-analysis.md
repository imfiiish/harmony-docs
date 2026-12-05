---
title: "Analyzing Stack Traces"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-release-app-stack-analysis
fileName: ide-release-app-stack-analysis
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:31"
---
# Analyzing Stack Traces

For release apps, to reduce the app size and improve runtime efficiency, the code is optimized and debugging information is removed. As a result, the specific source files and line numbers cannot be directly located based on the stack information of the release app, making it difficult to quickly pinpoint and resolve issues.

To address this challenge, DevEco Studio provides a stack trace analysis feature for release apps. By leveraging build files with debugging information (such as .so, sourceMap, and nameCache files), you can restore C++ stack traces and ArkTS stack traces of release apps, as well as obfuscated method names and file names in ArkTS stack traces. For details about the build products and stack parsing principles, see [Exception Stack Trace Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle).

To analyze the stack trace, perform the following steps:

1. Choose **Code** > **Analyze Stack Trace** on the menu bar, or right-click the stack information on the **FaultLog** page and choose **Analyze Stack Trace** from the shortcut menu.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/O2oZwp8NTXGS0jSNDoEKLg/en-us_image_0000002793022492.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=21C5C471ABA9A2AC33A5282FD714D82D05BA5900FC9C5E7105286AA4732B7351)
2. In the dialog box that is displayed, paste the stack information of the release app.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/rtcNVym0TiuZ0ccPWcmPaw/en-us_image_0000002821742433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=40C865FD073A2DDDE657D233E379D034413E72F5D01CA6E2ACF4C4D9E98BCD4E)
3. If the current project is the project of the app where the stack is located and there is a release build, click **Start Analyze** to parse the project.
  If the current project is not the one corresponding to the app where the stack trace resides, select **Unscramble stack trace**, add the sourceMap, .so, and nameCache files of the app, and click **Start Analyze**.
  The parsed stack information is displayed in the right pane.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/FCVOG8a_T8-wws_kwrxIiw/en-us_image_0000002821822431.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8F8E24C53D29B6D305E401B2580B80AFC05766CE44DBECFF90D67F0ACB7CEEB)
  When a release app is built, the .so file does not contain symbol table information by default. To generate a .so file that contains symbol table information, set **buildOption** in the module's [build-profile.json5](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-cpp) file as follows:
  ```
  "buildOption": {
    "externalNativeOptions": {
      "arguments": "-DCMAKE_BUILD_TYPE=RelWithDebInfo"
    }
  }
  ```
  When analyzing an exception stack trace from native methods in a referenced release HAR module, check **Unscramble stack trace** and select the .so file with symbol information in the HAR module. The .so file of the HAR in the referencing project's build product does not contain symbol information. The relative path of the .so file in the module is **build/default/intermediates/libs/default/{*CPU type*}/libxxx.so**.

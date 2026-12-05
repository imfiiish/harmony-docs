---
title: "ArkCompiler: Detecting Runtime Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-multi-thread-check
fileName: ide-multi-thread-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:35"
---
# ArkCompiler: Detecting Runtime Issues

#### Multi Thread Check

In the JavaScript runtime environment, the safety of multi-threading is an important consideration. Since the JavaScript main thread is single-threaded, JS objects created in the main thread (especially DOM-related ones) can only be operated within it. Violating this rule can lead to multi-threading safety issues. This is where Multi Thread Check comes into the picture. Multi Thread Check is integrated in DevEco Studio, and displays error stack details and problematic code lines in **FaultLog**. For details about the principles of Multi Thread Check, see [Technical Overview](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ark-runtime-detection#section18515155816101).

Enabling Multi Thread Check can introduce significant performance overhead. Enable it only when necessary.

#### Enabling Multi Thread Check

You can enable Multi Thread Check in any of the following ways:

- Method 1
  Choose **Run** > **Edit Configurations** > **Diagnostics** and select **Multi Thread Check**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/F3qIrjG3TxWL5li5cFEP9A/en-us_image_0000002821743875.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE07ABDBF23E68EC8758B037D24DCD49B96D289093D90AA156190D9969897154)

- Method 2
  Run the following command:
  ```
  hdc shell aa start -a {abilityName} -b {bundleName} -R
  ```

- Method 3
  Call the [setMultithreadingDetectionEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-util#setmultithreadingdetectionenabled23) API.

#### Using Multi Thread Check

1. Run or debug the app.
2. When a multi-threading safety issue occurs, the crash log message will be displayed. You can click the link provided in the message to navigate to the code that causes the issue. For details about how to analyze multi-threading safety issues, see [Analyzing Error Logs and Crashes Triggered by Using Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-crash).
  If Multi Thread Check is enabled via the **setMultithreadingDetectionEnabled** API (method 3), the API supports two modes for handling multithreading security issues: crash mode and non-crash mode. In crash mode, the app exits with a **cppcrash** log generated. In non-crash mode, the app does not exit with an **arktsenvsan** log generated. In this mode, the app can [subscribe to address sanitizer events via hiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events-arkts) to detect multithreading security issues, and **hilog** logs will also be generated.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/0XDkc0-WQ7WoVLMVSAaPvw/en-us_image_0000002821823883.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EB807EA8ABF3E3063F956A046380E4C12B95AE5D5DA0DDF32DCEB883BF96B83)

#### Enhanced Error Info

During ArkTS project development, native modules may need to be loaded. The Enhanced Error Info feature enriches error messages arising from native module loading, facilitating more accurate native issue troubleshooting.

#### Enabling Enhanced Error Info

You can enable Enhanced Error Info in either of the following ways:

- Method 1
  Choose **Run** > **Edit Configurations** > **Diagnostics** and select **Enhanced Error Info**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/yfiSRpHoSg-tj2nh8bB0vw/en-us_image_0000002821743873.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=617A063965EBE1C13F64F559E2E0CA7A3577462FAFCCA7D195CF1EE58A010E22)

- Method 2
  Run the following command:
  ```
  hdc shell aa start {abilityName} {bundleName} -E
  ```

#### Using Enhanced Error Info

1. Run or debug the app.
2. With Enhanced Error Info enabled, error messages due to native module loading display more detailed and accurate information.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/LNm3_X4lSE2RGgMPDJIxMw/en-us_image_0000002792863970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B23621E66C942F1DE2C3A1A99C7388B19105E2F49BB7C8E5D3F9DEA21C6560F0)

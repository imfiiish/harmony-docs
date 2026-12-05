---
title: "TSan: Detecting Thread Errors"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-tsan
fileName: ide-tsan
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:35"
---
# TSan: Detecting Thread Errors

ThreadSanitizer (TSan) is a tool for detecting data races. It consists of a compiler instrumentation module and a runtime library. When TSan is enabled, it can reduce performance by 5 to 15 times and increase memory usage by 5 to 10 times.

#### Constraints

- ASan, TSan, UBSan, and HWASan cannot be enabled simultaneously; only one of these sanitizers can be enabled at a time.
- Enabling TSan could lead to significant virtual memory allocation, which potentially impacts other memory-intensive features, such as GPU-based graphics rendering.
- TSan does not support static linking with the libc or libc++ libraries.

#### Enabling TSan

You can enable TSan in either of the following ways.

#### Method 1

1. Choose **Run** > **Edit Configurations** > **Diagnostics** and select **Thread Sanitizer**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/K3y5EsyZR5-3TXvwrauQaQ/en-us_image_0000002793023756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF57606E45EABEF0FFBAE2940FA18AD1D607D8C81FDC316DE35BA32AB8C0C8AF)
2. If a local library is referenced, set **arguments** to **-DOHOS_ENABLE_TSAN=ON** in the **build-profile.json5** file of the library module. This allows the .so file to be compiled in TSan mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/MpN-bc4mRQKqh2lBPDojFQ/en-us_image_0000002821743707.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC5A1696B1726BFF5EB5C5D2238BA7BE429BED611B134066C07E316F9FA17B8A)

#### Method 2

1. In the **AppScope/app.json5** file of the project, add the TSan configuration.
  ```
   "tsanEnabled": true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/aar2Zu2wQXWhQAPMuR2uHw/en-us_image_0000002792863800.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=913F978BAABACAD220699614D83964B823406E3A2E6AE0D047BCA2FAD78D9FF1)
2. Add build parameters to enable TSan instrumentation for the module.
  In the module where TSan needs to be enabled, add build parameters to enable TSan instrumentation. Specifically, in the **build-profile.json5** file of the module, add the following:
  ```
  "arguments": "-DOHOS_ENABLE_TSAN=ON"
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/1yL3cRZ4Tn6T6hf0tTKqLQ/en-us_image_0000002821743705.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B380ECF199B01866C760CF955EB3D2E3BC477B50E5906EF0A5F57ADBCEAC53C)

#### Using TSan

1. Run or debug the app.
2. When a thread error occurs, the TSan log information will be displayed. You can click the link in the information to go to the code that causes the thread error.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/O1KEthVrSuGFyijbj_y1Hw/en-us_image_0000002821743703.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D3A1BE550E7D6F398D80CC087A78678CF0D146F6306A2C2B80517DE9B5E5CF9)
3. If it is a release app and there is no source code available locally, you can use the AnalyzeStackTrace feature. Provide the .so file for which you want to analyze the stack trace; the analysis result will give you the source code addresses.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/PlPPEWzSRpGoGq4nae1FpA/en-us_image_0000002792863798.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5B05DDEFA24A6A326DACFD867167EE562321EA9D1DEED67635488FCBE35CE3F)

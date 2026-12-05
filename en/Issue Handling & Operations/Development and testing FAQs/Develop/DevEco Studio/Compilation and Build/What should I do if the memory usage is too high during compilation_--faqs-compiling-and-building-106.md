---
title: "What should I do if the memory usage is too high during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-106
fileName: faqs-compiling-and-building-106
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:39"
---
# What should I do if the memory usage is too high during compilation?

**Symptom**

During compilation and build, memory or CPU usage is too high, resulting in issues such as slow response in DevEco Studio.

**Solution**

- During hvigor build, memory usage during compilation can be reduced by decreasing cached data in memory and reducing the number of threads.
  You can set the following code in the **hvigor-config.json5** file.
  ```
  {
    "modelVersion": "0.0.1",
    "dependencies": {},
    "properties": {
      // Set to 0, indicating that the memory cache configuration is not enabled. The default value is 4, and the lower the value, the less cached data in memory
      "hvigor.pool.cache.capacity": 0,
      // The default configuration is -1 CPU cores, including ohos.arkCompile.maxSize4. The smaller the value, the less memory it occupies
      "hvigor.pool.maxSize" : 5,
      // The default configuration value is 5, and the smaller the value, the less memory it occupies
      "ohos.arkCompile.maxSize": 3,
      // The default configuration value is true, indicating that the memory cache is turned on and occupies more memory. The configuration is false, and the memory cache is turned off and occupies less memory
      "hvigor.enableMemoryCache": false
    }
  }
  ```
  After the values of **hvigor.pool.maxSize** and **ohos.arkCompile.maxSize** are set to smaller numbers and **hvigor.enableMemoryCache** is set to **false**, the compilation time may increase.

- If the preceding modifications do not yield expected results, you can compile in a non-parallel mode.
  - On the menu bar, choose File > Settings > Build, Execution, Deployment > Build Tools > Hvigor, and deselect Execute tasks in parallel mode.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/_MJRyCS-TLeIp09HCrFQbA/en-us_image_0000002229758673.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=250BB20AB784A448DBED7E56B2F6327C4754CECFCF421898FC458C7625A17908)
  - Add --no-parallel to the end of the command line. The following is an example:
    ```
    hvigorw assembleHap --no-parallel
    ```
  Using the non-parallel mode for compilation can reduce memory usage, but it may also lead to an increase in compilation time.

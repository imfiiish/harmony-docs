---
title: "What should I do if 'Waiting for application to come online notification' is displayed when debugging is started?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-51
fileName: faqs-app-debugging-51
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:28"
---
# What should I do if "Waiting for application to come online notification" is displayed when debugging is started?

**Possible Causes**

- The old process PID is used for debugging.
  Run the
  hdc shell
  command to access the device, and then run the
  ps -ef|grep bundleName
  command to check the number of processes corresponding to the bundle name. If there are two processes, the old process PID is used.
  ```
  > hdc shell
  ps -ef|grep bundleName
  ```
  **Solution**
  Uninstall the application and restart the debugging process. If the issue persists, restart the device and start debugging again.
- The application is not started.
  Run the **hdc track-jpid** command to check whether the application is running.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/DjdbCgXWRu6Bkfr7aCkoLA/en-us_image_0000002194158768.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=55BADCDDEBF4CC3966CCF6D4107F6A88878F27C44115B29D0B2F197DECD45933)
  If the application is not listed, you can check whether the application is running as follows: Run the **hdc shell** command to access the device, and then run the **ps -ef|grep bundleName** command to check the number of processes corresponding to the bundle name.
  If the application is missing, it has not started. If the application exists but is not listed in the **hdc track-jpid** list, the application is not registered.
  Run the **hdc shell bm dump -n bundleName** command and open the **aa.txt** file to check whether the value of **debug** is true. If yes, the application is a release application. Clean the project and rebuild the debug version. If the issue persists, the application was not installed correctly. If the application is a pre-installed one, you are advised to perform an OTA update.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/yl8h8glXQQyu4hC0YE_GcQ/en-us_image_0000002229604145.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DFC75C3E401F5DA5FFFAEADFE7C3BCB835245D9EAAD9826EE7750FB94BF6679)
  **build mode**: Select **<None>** or **debug** to build a debug package.
- The Hvigor version is not compatible.
  Make sure you are using a compatible Hvigor version. Create a template project and check the version number in the **hvigor-config.json5** file located in the **hvigor** directory to ensure it matches the current version.

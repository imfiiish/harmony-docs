---
title: "What should I do if the network is abnormal when obtaining the template data in device manager and download the Emulator image?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-40
fileName: faqs-app-running-40
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:35"
---
# What should I do if the network is abnormal when obtaining the template data in device manager and download the Emulator image?

**Symptom**

- Scenario 1: Failed to obtain the template data. The error message "Network request failed. Verify your network connection and Emulator is available in your country/region." is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/OEEaYdPJTLKXxr959vQa8A/en-us_image_0000002194318324.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AF9F0EBAB4C2FCE6A7A0236BF800F26FC029C840387D2B764449056DD94B7A0)
- Scenario 2: Failed to download the Emulator image. The error message "The network or server is abnormal." is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/yNFPR45WQxGwX_g-gy7_dA/en-us_image_0000002229758585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5310ECDFDAB5292D6C377ACEC53D71B8A8C1B06B077411032F68C782E34A5A3)
- Scenario 3: The Device Management page is empty. The error message "Network request failed. Verify your network connection and Emulator is available in your country/region." is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/O8W9Xf8EQySGpBjshecIFg/en-us_image_0000002313594524.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=25B3DEC738ED4424F87F32631F204A2D9737592318D8D06BEEE36B71C50BC124)

**Solution**

1. Clear the cache files of DevEco Studio on the local PC and restart DevEco Studio. The cache directory is as follows:
  Windows:C:\Users\xxx\AppData\Local\Huawei\DevEcoStudioX.X\caches
  Mac: ~/Library/Caches/Huawei/DevEcoStudioX.X/caches
2. Modify the network environment and try again. For example, setting up the proxy, connecting to a mobile hotspot, or disabling the VPN.
3. Verify your network connection and ensure that your computer environment or HUAWEI ID is located in a country/region supported by the Emulator.

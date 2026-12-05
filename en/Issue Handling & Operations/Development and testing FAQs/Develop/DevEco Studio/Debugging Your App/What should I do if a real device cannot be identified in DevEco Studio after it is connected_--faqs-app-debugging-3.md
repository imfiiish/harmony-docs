---
title: "What should I do if a real device cannot be identified in DevEco Studio after it is connected?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-3
fileName: faqs-app-debugging-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:19"
---
# What should I do if a real device cannot be identified in DevEco Studio after it is connected?

**Symptom**

During debugging, the HAP fails to be installed and the error message "Device not founded or connected" is displayed. Alternatively, "No device" is displayed in the DevEco Studio device list.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/fc03q5tJTeqm-xbksFMK_Q/en-us_image_0000002370362990.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=7174F1522DA3B4491C27B22AF608DBB496B3116E48FA930819F859A0F9690321)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/SC-Lnur5T4qI73o6UKm7ng/en-us_image_0000002403922581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=F35DB69A7D314A1FCCE77BCC6AC025CF0A1741F7B29970A0479855CE34C56D7A)

**Possible Causes**

1. Developer options is disabled on the device.
2. The device system does not match the DevEco Studio version.
3. The USB cable in use is a charging cable, not a data cable.
4. The current USB data port is damaged.
5. The hdc process or device is abnormal.
6. Scenario 1: After USB debugging is disabled, the USB cable is disconnected, and USB debugging is enabled again, no device could be recognized.
  Scenario 2: After wireless debugging is enabled, connect to the device for wireless debugging. Then, disable wireless debugging and enable USB debugging, no device could be recognized.
7. The connected device is not supported.

**Solution**

1. Enable Developer options on the device, and enable USB debugging or wireless debugging.
2. Make sure the versions that match. For details, see Version Overview.
3. Use a USB 2.0 cable to directly connect to the device, without using a docking station.
4. Connect the device to a different USB port. Make sure the port drivers are properly installed and up to date.
5. Run the following command to stop the hdc process, and then reconnect to the device:
  ```
  hdc kill
  ```
  If the issue persists, restart the device and try again.
6. Restart the device, connect the device using a USB cable, and enable USB debugging.

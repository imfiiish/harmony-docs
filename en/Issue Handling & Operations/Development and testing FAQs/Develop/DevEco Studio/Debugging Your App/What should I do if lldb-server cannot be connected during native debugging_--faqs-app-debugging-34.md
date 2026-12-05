---
title: "What should I do if lldb-server cannot be connected during native debugging?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-34
fileName: faqs-app-debugging-34
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:34"
---
# What should I do if lldb-server cannot be connected during native debugging?

**Symptom**: Native debugging is not started for a long time, and the error message "Attach request timeout after 600000 milliseconds " is displayed after DevEco Studio times out, or the error message "Failed to connect port" is displayed after native debugging is started.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/yYrAQk5xR9KEaM7opZrTKA/en-us_image_0000002229758601.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=4637A8C4F40B9C1995251D6CEEE61B0F958B3F2CB294818EB9BC58B692E26900)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/caCwlL3PSjGuHOa5UB-jdQ/en-us_image_0000002194318340.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFA9908648571C53C3B0E1BBECCEEEB06B0E43F2FD1DCC121C0FD42B3DA24713)

**Possible Causes**

The **/etc/hosts** file in Linux or macOS is modified.

**Solution**

1. Add the following information to the /etc/hosts file:
  ```
  127.0.0.1 localhost
  255.255.255.255 broadcasthost
  ::1 localhost
  ```
2. Restart the computer for the modification to take effect.

---
title: "What should I do if the application fails to be automatically signed, and the message 'calibrate the system time and sign again' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-29
fileName: faqs-app-debugging-29
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:33"
---
# What should I do if the application fails to be automatically signed, and the message "calibrate the system time and sign again" is displayed?

**Symptom**

When an application is automatically signed, the following error message is displayed: "The signature does not take effect or has expired. The current system time may be inaccurate. Please calibrate the system time and sign again."

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/PH9RwvyBTriRqS0xmticWg/en-us_image_0000002229758773.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0A43BD977750788D87DBB8B6529D8AF43FFE7F04C692131C10F8D204330814B)

**Solution**

Verify that the system time of the computer is set to Beijing time.

Windows:

1. On the Start menu, search for and open Control Panel.
2. Choose Clock and Region > Date and Time.
3. In the displayed dialog box, choose Change date and time settings.
4. Click OK to save the modification.

macOS:

1. On the desktop, click the menu ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/h-G7DszjQYiJfxanYSZ65A/en-us_image_0000002347874002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=52FBEDDA3647D54D789636AEEA8A15136CC258732B42B8D5E80A9AF7CBF30C8F) in the upper left corner and choose System Settings.
2. In the sidebar, choose General > Date and Time.
3. Click the settings button next to the time and manually enter the date and time.

If your device is managed by your company or school, you may be restricted by mobile device management (MDM) and cannot change the time. In this case, contact the IT administrator.

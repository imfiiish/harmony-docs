---
title: "How do I resolve the 'Unable to rename the file. Cause: Unable to delete D:\xxx\default' error when uninstalling the SDK on Windows using DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-15
fileName: faqs-project-management-15
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:27"
---
# How do I resolve the "Unable to rename the file. Cause: Unable to delete D:\xxx\default" error when uninstalling the SDK on Windows using DevEco Studio?

**Symptom**

The SDK fails to be uninstalled using DevEco Studio on Windows, with the following message displayed:

Unable to rename the file. Cause: Unable to delete D:\\xxx\\default.

**Solution**

1. Open Task Manager.

2. Select the **Performance** tab.

3. Click **Open Resource Monitor**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/bIvRCI6DTuOnS0ZS_MA-_w/en-us_image_0000002194158616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=E443A93DB15B2CAD770D47541AE0B395F00FE43DC4ACC7FB090C2A857305869C)

4. Paste the path in the error message (**D:\*xxx*\default**) to the search box on the right of the associated handle window, press **Enter** to search for the process that is occupying the SDK, and end that process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/nH5Tg8UYSJi1m0frKIKaUw/en-us_image_0000002229758493.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=5722CA3A48F2E7E562906AAA9B662AE4F0BBF2070878993B906D7E2490F4B2CD)

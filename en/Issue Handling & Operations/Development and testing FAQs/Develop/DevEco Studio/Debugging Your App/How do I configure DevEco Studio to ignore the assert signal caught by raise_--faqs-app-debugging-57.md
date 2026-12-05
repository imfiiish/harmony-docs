---
title: "How do I configure DevEco Studio to ignore the assert signal caught by raise?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-57
fileName: faqs-app-debugging-57
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:36"
---
# How do I configure DevEco Studio to ignore the assert signal caught by raise?

Open the **Run/Debug Configurations** window, choose **Edit Configurations** > **Debugger** > **LLDB Post Attach Commands**, and add the following configuration: **process handle -p false -s false -n false signal**, where **signal** is the signal sent by **assert**. The following figure shows the procedure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/fjiJ9TrpQ7WTwa9F7WPBmw/en-us_image_0000002194158524.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=E210F87447250252E401FF81943D5D0AB5BE4E7EB7491E6D4E66FB212181D651)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/5JEdMifBQV-I-aKhc1ymFQ/en-us_image_0000002229603925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE30007546FFB1E8EEE6E7283A0EBBBFACB41463E89F0CD21F2FCA96985666BD)

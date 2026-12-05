---
title: "Why does macOS activity monitor show high memory usage of the Emulator?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-23
fileName: faqs-app-running-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:30"
---
# Why does macOS activity monitor show high memory usage of the Emulator?

After you configure the emulator memory to 4 GB and use it for a period of time, you may find that the emulator process occupies more than 6 GB memory in Activity Monitor (as shown in the following figure). Note that 6.49 GB in the figure does not represent the physical memory (**Dirty** memory) actually used by the Emulator process, but the **phys_footprint** memory occupied by the Emulator process. In macOS, the **phys_footprint** memory is much higher than the **Dirty** memory for virtualization platforms (such as emulators).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/xJbhjfTmQauCevAd3GbV-g/en-us_image_0000002229758733.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFECD09CE3FF5679F0C351C84658382EA819497CA47FDFEA4803F37A2BDE0651)

To view the **Dirty** memory, open the activity monitor, view the process ID (PID) of the Emulator, and run the **footprint -vmObjectDirty PID** command.

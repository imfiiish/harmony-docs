---
title: "What should I do if the parallel stack pane is blank when I am using the native debugging stack visualization feature?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-56
fileName: faqs-app-debugging-56
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:35"
---
# What should I do if the parallel stack pane is blank when I am using the native debugging stack visualization feature?

**Symptom**

When the native debugging stack visualization feature is enabled, switching between any two tabs may cause the parallel stack pane to be displayed as blank.

**Solution**

This issue may be due to incompatibility of the computer's GPU, or using DevEco Studio in a cloud desktop environment.

Double-click **Shift** in DevEco Studio, search for **Registry** in the window that is displayed, select **ide.browser.jcef.gpu.disable** on the **Registry** page, close the window, and restart DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/wUMENLEiSHy9ZVg6KMNzIg/en-us_image_0000002521308425.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E57EE538B4490860568C565C6A6D677542AE15AF4A11B41C1C524387FEE1E14)

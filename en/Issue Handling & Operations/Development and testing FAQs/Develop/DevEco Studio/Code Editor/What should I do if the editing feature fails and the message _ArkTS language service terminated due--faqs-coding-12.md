---
title: "What should I do if the editing feature fails and the message 'ArkTS language service terminated due to memory constraints.' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-coding-12
fileName: faqs-coding-12
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Code Editor"
updated: "2026-05-15 01:46:26"
---
# What should I do if the editing feature fails and the message "ArkTS language service terminated due to memory constraints." is displayed?

**Symptom**

Scenario 1: When performing operations involving extensive code modifications multiple times, such as executing **git pull** or switching branches, the memory peak of the editor's Node.js process exceeds the limit (8 GB by default). It fails to reclaim memory in time, leading to an OOM (out-of-memory) error. Consequently, editing features become ineffective, and a dialog box appears with the message: "ArkTS language service terminated due to memory constraints."

Scenario 2: When the editor starts, it scans the project code. When a project is too large, the editor may encounter an issue where the Node.js process exceeds the memory limit (8 GB by default) during project code scanning, leading to a launch failure of the editor, and the message "Scan files to index fail" is displayed.

**Solution**

You can adjust the memory limit for the Node.js process in the editor to solve the preceding problem. Please set a proper memory limit for the Node.js process based on the project code amount and the memory size of the development environment. The memory limit needs to increase with the code amount and complexity of the project. Generally, it is recommended that the memory limit be greater than 12 GB for a project with 3 million lines of code and greater than 15 GB for a project with 4 million lines of code. The memory limit increases by 3 GB for every additional 1 million lines of code. You can adjust the memory limit as required.

For example, if you want to set the memory limit to 12 GB, open DevEco Studio and choose **Help** > **Edit Custom Properties** to open the **idea.properties** configuration file. Add **arkts.server.max.old.space.size=12288** to the file and restart DevEco Studio. Then the memory limit is set to 12288 MB (12 GB).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/ryRqskPhQoyvXRXw0AGz-A/en-us_image_0000002412101125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=02D592B593C33046206368C7E3EF7749DF938002C5DC042698E83A9B1D86FE3C)

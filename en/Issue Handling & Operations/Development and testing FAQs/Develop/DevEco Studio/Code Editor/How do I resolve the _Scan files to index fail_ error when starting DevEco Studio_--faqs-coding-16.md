---
title: "How do I resolve the 'Scan files to index fail' error when starting DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-coding-16
fileName: faqs-coding-16
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Code Editor"
updated: "2026-05-15 01:46:29"
---
# How do I resolve the "Scan files to index fail" error when starting DevEco Studio?

**Symptom**

When a project is opened in DevEco Studio, the startup is slow and the error message "Scan files to index fail" is displayed after a while.

**Solution**

When a project is opened in DevEco Studio, the Node.js process in the editor is started to scan the project code to create an index. The default memory limit of the Node.js process is 8 GB. When the memory limit is exceeded, the Node.js process fails to be started, and error "Scan files to index fail" is reported. To prevent the editor from failing to start due to an excessively large volume of project code, configure an appropriate memory upper limit for the Node.js process based on the project code volume and the memory size of the development environment. The memory limit needs to increase with the code amount and complexity of the project. Generally, it is recommended that the memory limit be greater than 12 GB for a project with 3 million lines of code and greater than 15 GB for a project with 4 million lines of code. The memory limit increases by 3 GB for every additional 1 million lines of code. You can adjust the memory limit as required.

For example, if you want to set the memory limit to 12 GB, open DevEco Studio and choose **Help** > **Edit Custom Properties** to open the **idea.properties** configuration file. Add **arkts.server.max.old.space.size=12288** to the file and restart DevEco Studio. Then the memory limit is set to 12288 MB (12 GB).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/_gMl7ON5Rk-RmMcashm65A/en-us_image_0000002378621596.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=93F15A200B07778B62CB7FE0F62841AD3A206E84E86A1CB8B66E527FDF4A34CB)

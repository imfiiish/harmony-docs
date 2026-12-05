---
title: "What should I do if a private key error occurs during publishing through Git Bash?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-command-line-tool-1
fileName: faqs-command-line-tool-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Command Line Tool"
updated: "2026-05-15 01:46:18"
---
# What should I do if a private key error occurs during publishing through Git Bash?

**Symptom**

Publishing works correctly through the CLI or terminal, but during publishing through Git Bash, an error message is displayed to indicate that the private key content in the private key path is incorrect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/yQpMM7ozRA-OMs35vwjWVQ/en-us_image_0000002194158912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1D656B3D7CFA3341395E044B091A961B533A80DE51E58E0AC7D794437F5F46C)

**Solution**

Method 1: Download and install the latest version of Git from the official website and use the Git Bash terminal that comes with the installed version for operations.

Method 2: Add a **git-bash.config** file under the **etc** directory in the current Git installation path. Add the following line to the file: **MSYS=enable_pcon**. Open the Git Bash terminal again and run the **ohpm publish** command.

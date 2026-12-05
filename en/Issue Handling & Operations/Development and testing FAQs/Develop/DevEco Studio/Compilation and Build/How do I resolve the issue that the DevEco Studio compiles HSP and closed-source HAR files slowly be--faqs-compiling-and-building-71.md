---
title: "How do I resolve the issue that the DevEco Studio compiles HSP and closed-source HAR files slowly because the emit process takes a long time to generate a declaration file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-71
fileName: faqs-compiling-and-building-71
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# How do I resolve the issue that the DevEco Studio compiles HSP and closed-source HAR files slowly because the emit process takes a long time to generate a declaration file?

Note: This solution is a workaround and this issue will be resolved in the future. You are advised to use this solution only when the system is blocked.

This solution is used to reduce the time for generating a declaration file.

Modify the **ets_checker.js** file (stored in **SDK path*\default\base\ets\build-tools\ets-loader\lib\ets_checker.js**) and edit the **processBuildHap** function.

1. Generate the **sourceFile**, and then traverse the files to generate the declaration file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/zDIIL2ULS_GGCPQVH21TBg/en-us_image_0000002229603953.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9502B5D35C25D7D97EA987C21E3A62C3EBB3997DF57727F1F2C85B0DBE90FE9)
2. Modify the getEmitOutput function to getFileEmitOutput for obtaining the declaration file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/EXPldAjBRCGLrurOxrlAdA/en-us_image_0000002194318168.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=83BAD0B52AA0B147B13A0C867DABD6E45E570DC58E989C92662CA7C494A78322)

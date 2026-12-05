---
title: "What should I do if the compilation error message 'Error: open 'xxx\libimage_transcoder_shared.dll' failed' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-181
fileName: faqs-compiling-and-building-181
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:43"
---
# What should I do if the compilation error message "Error: open 'xxx\libimage_transcoder_shared.dll' failed" is displayed?

**Symptom**

During a project compilation on Windows, the error message "Error: open 'xxx\deveco-studio\sdk\default\hms\toolchains\lib\libimage_transcoder_shared.dll' failed" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/sQ2TriAdSLmYNG5gIXAgmA/en-us_image_0000002194158948.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE0D0C2DA8EF2DF10395FB79557048FCB502FE627FCEC974B69AF3CAB9449B29)

**Possible Causes**

1. The system cannot find the **libimage_transcoder_shared.dll** file and the path of the third-party library on which the file depends in the environment variables.

2. Some paths in the user or system environment variables might contain directories with restricted permissions or damaged files. If these paths are listed before the **libimage_transcoder_shared.dll** file path in the environment variables, the system will attempt to access these problematic paths first, leading to a failure when trying to load the .dll file.

For example, the **%USERPROFILE%\AppData\Local\Microsoft\WindowsApps** path is in the user environment variables.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/bhXxUeH3SfC8cN-Tt19EBw/en-us_image_0000002229758829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBA6EAF439F19218696649F1DF034AE77EB6244A01D644821E6C2327BE52C10D)

However, files in this path cannot be accessed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/XuDoEPDcT7SNolAU6UO2ig/en-us_image_0000002194158944.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=18090604C07EB633300789B47BA210565B5A08F2E59088EB00F7EF9980D0BCE9)

**Solution**

1. Add the **xxx\deveco-studio\sdk\default\hms\toolchains\lib** and **xxx\deveco-studio\sdk\default\openharmony\previewer\common\bin** paths to the beginning of the system environment variables.

2. Check both user and system environment variables for any paths that may be causing the issue. Verify that all paths in the environment variables are accessible. You can attempt actions such as modifying or compressing files in the directories to confirm there are no errors. If there are any inaccessible paths, remove them from the environment variables.

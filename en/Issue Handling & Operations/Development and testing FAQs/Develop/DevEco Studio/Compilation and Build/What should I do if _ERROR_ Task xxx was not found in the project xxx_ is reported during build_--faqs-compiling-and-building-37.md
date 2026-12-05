---
title: "What should I do if 'ERROR: Task xxx was not found in the project xxx' is reported during build?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-37
fileName: faqs-compiling-and-building-37
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:35"
---
# What should I do if "ERROR: Task xxx was not found in the project xxx" is reported during build?

**Symptom**

If the build fails and the error "ERROR: Task xxx was not found in the project xxx" is reported when you run the build command in the CLI. To rectify the fault, perform the following operations:

- Check whether the task name is correct.

- Check whether the project contains the task.

- Check whether the project path is correct.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/-JI2hSr3Sz6famawSsiVGQ/en-us_image_0000002194318376.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC9D98CA53E19670C4854AB828D0F4E7612D98E922070A1505299C56FED77B18)

**Cause Analysis**

1. Run the hvigor tasks command to check whether the corresponding command exists.
2. Check whether the type field in module.json5 file of the specific project matches the command execution module. As shown in the preceding figure, the assembleHar command is used to pack the HAR module in the project. If the type field in module.json5 file is not har, the preceding error is reported.

**Solution**

1. Run the correct command.
2. Check the type field in module.json5 file of the project and run the corresponding command.

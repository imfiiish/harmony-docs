---
title: "Why does a third-party dependency library of a C/C++ project fail to be packaged into the HAP?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-22
fileName: faqs-compiling-and-building-22
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:32"
---
# Why does a third-party dependency library of a C/C++ project fail to be packaged into the HAP?

**Symptom**

The HAP generated does not contain the third-party .so file, on which the C/C++ project depends.

**Solution**

Currently, DevEco Studio has restrictions on the addressing mode of third-party .so files in C/C++ projects. If a third-party .so file is not packaged into the HAP, change the import mode of the .so file.

1. Define an alias (for example, **jsbind_shared_lib_tracing**), indicating the third-party .so file to be imported.
2. Use **SHARED IMPORT** to dynamically import the third-party .so file.
3. Use **IMPORTED_LOCATION** to define the location of the imported .so file.
4. Declare the defined three-party .so file to the target. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/S2sDj5r4QtKxUHPWXRwxYg/en-us_image_0000002194318404.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE95A3E20313E9FA15C3841CEC0AF916998A331F5EF1CDB6A7893237EBC896FF)
5. Generate a HAP again and check that the third-party .so file is packaged into the HAP.

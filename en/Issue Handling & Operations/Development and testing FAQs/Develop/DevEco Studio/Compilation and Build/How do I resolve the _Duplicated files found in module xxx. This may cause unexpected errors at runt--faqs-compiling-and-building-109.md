---
title: "How do I resolve the 'Duplicated files found in module xxx. This may cause unexpected errors at runtime.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-109
fileName: faqs-compiling-and-building-109
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:39"
---
# How do I resolve the "Duplicated files found in module xxx. This may cause unexpected errors at runtime." error?

**Symptom**

During compilation and build, an error occurs: "Duplicated files found in module xxx. This may cause unexpected errors at runtime."

If the .so files with the same name exist in different versions during build, an error may occur. For example, if the .so file from the **har** module's products is copied to the **libs** directory of the **entry** module, then there is a file named **libhar.so** in both the **har** module and **entry** module. If the **entry** module depends on the **har** module, an error occurs when the **entry** module is built.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/3edXhFxWSgmvHKFzZJC-3g/en-us_image_0000002194318620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=17AD8980369116394801A827CEBF44532ECD7CD0B8E6A4296C4ACA7CD8C09796)

**Solution**

Use configuration items such as **select**, **pickFirsts**, and **pickLasts** to choose the .so files to be used. **select** provides precise selection capabilities for native products, with a higher priority than **excludes**, **pickFirsts**, and other configuration items. **pickFirsts** and **pickLasts** pack the .so files based on the priority. The priority order refers to the order of dependency collection, and the later it is collected, the higher the priority.

For details, see [Module-level build-profile.json5 File](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile).

Add a **select** configuration in the **entry** module's **build-profile.json5** file to choose the .so file from the **har** module, set **package** to **har**, and select **libhar.so** using **include**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/GwAbYRC1T6qnpigFtTb4ZQ/en-us_image_0000002194159000.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1AE81791B416868381BC315CCFB1B78BB70283E4DEB7E7EEAF19A6319AD9E14)

---
title: "Why does the files in the src/main/cpp directory of the Static Library module fail to be packaged into the HAR?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-23
fileName: faqs-compiling-and-building-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:33"
---
# Why does the files in the src/main/cpp directory of the Static Library module fail to be packaged into the HAR?

**Symptom**

Click **Build** > **Make Module ${libraryName}** to compile and build a HAR, but files in the **cpp** directory are not displayed in the build products.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/BQxraTmTQE60XDs0bjDTCA/en-us_image_0000002229758217.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FDA73DAB9E8AF5387C553A628DC230695A163D8EDB919FC8847EB9306B48DBC)

**Solution**

If hvigor 2.5.0-s or later version is used, only the local dependencies in **dependencies** are packed into the .har file during compilation and build, the dependencies in **devDependencies** are not packaged into the .har file.

Move the local dependency in **devDependencies** to **dependencies** and recompile.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/8cgA77tKTMOCYaTffhR0hQ/en-us_image_0000002229603749.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE25D296E8338789014E2418650E13E3D3F7497811C6340E73D82A59D78258BF)

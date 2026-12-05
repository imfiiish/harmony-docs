---
title: "What should I do if an error message 'hvigor ERROR: Error: EINVAL: invalid argument, mkdir 'D:xxx\yyy\zzz\D:'/ 'C:xxx\yyy\zzz\C:at Object.mkdirSync (node:fs:1391:3)' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-190
fileName: faqs-compiling-and-building-190
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:45"
---
# What should I do if an error message "hvigor ERROR: Error: EINVAL: invalid argument, mkdir 'D:xxx\yyy\zzz\D:'/ 'C:xxx\yyy\zzz\C:at Object.mkdirSync (node:fs:1391:3)" is displayed?

**Symptom**

A build error message " hvigor ERROR: Error: EINVAL: invalid argument, mkdir 'D:xxx\yyy\zzz\D:'" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/_5gErtvFQ2-QlCOCxANVsw/en-us_image_0000002433194024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D5A6F8B4A70D47FA1C317250A8C0A0898690AF9F35E1FA77907B49209BA35A0)

**Common Error Scenarios**

Project A uses the HAR module of project B by referencing an external module. After **ohpm** is executed in project B, project A directly compiles (or debugs) without executing **ohpm install** again, causing a compilation error.

**Possible Causes**

After the installation of ohpm, a remote third-party package, the path pointed to by symbolic links is not within the current project (due to tampering by other projects), and unexpected errors occur during compilation. Note: Dependencies that can exist outside the project path are only local modules. For details, see the usage of modules outside the project on the official website.

**Solution**

1. Re-execute **ohpm install** or **sync** in the project.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/WBqHq6bLSGW7i4NCjLYavg/en-us_image_0000002433353864.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5C04CADEAE8A0BFA78A525B5101C93DDCE1C6090A838D16D7356607312CB482)

2. Use the **Build** menu to build the project first, and then debug and run the project.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/58FRvZynR066Ji6Mz4URpA/en-us_image_0000002466912421.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E4F855EECF4E5C3C8E9B556EDEDECA8244A88911C7F100779A113697A009167)

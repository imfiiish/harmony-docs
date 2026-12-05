---
title: "What should I do if an error message 'EPERM: operation not permitted, symlink 'xxxxxxxx' -> 'xxxxxxx'......' is displayed on the console during the build process?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-189
fileName: faqs-compiling-and-building-189
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:45"
---
# What should I do if an error message "EPERM: operation not permitted, symlink 'xxxxxxxx' -> 'xxxxxxx'......" is displayed on the console during the build process?

**Symptom**

When DevEco Studio is used to compile and build a project or module on Windows, the following error information is displayed on the console: **EPERM: operation not permitted, symlink 'xxxxxxxx' -> 'xxxxxxx'......**, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/1d2OYEMKQT6MU4NkoYn1gA/en-us_image_0000002466832505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C7E4E4BA130391782B4AAAA550B3E0A080E7AB8D51E3F76E36D1B4FF7884104)

**Possible Causes**

During compilation and build, some files need to be copied. Node based hvigor uses the **copySync** API of the **fs-extra** module to perform the copy operation. When the **copySync** API is used to copy a file directory, if there are file directory symbolic links in the source directory, the same symbolic links will be created in the target directory by default. However, by default, there is no permission to create file directory symbolic links in the Windows system, so that the execution fails and an error is reported.

**Solution**

1. On the Windows system, choose **Settings** > **System** > **Developer Mode**. After the developer mode is enabled, the permission to create file directory symbolic links is available.

2. Run the build command as an administrator. The administrator has the permission to create file directory symbolic links.

Note: In method 2, you can close DevEco Studio, right-click the DevEco Studio icon, and choose **Run as administrator** from the shortcut menu. Alternatively, run the terminal as an administrator, run the **hvigorw --stop-daemon-all** command in the terminal to avoid the impact of the running daemon process, and then run the build command.

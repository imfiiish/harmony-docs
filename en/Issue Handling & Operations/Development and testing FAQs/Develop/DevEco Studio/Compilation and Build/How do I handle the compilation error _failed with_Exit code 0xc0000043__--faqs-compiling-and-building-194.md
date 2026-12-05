---
title: "How do I handle the compilation error 'failed with:Exit code 0xc0000043'?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-194
fileName: faqs-compiling-and-building-194
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:46"
---
# How do I handle the compilation error "failed with:Exit code 0xc0000043"?

**Symptom**

When compiling and building the Native C++ module, an error occurs: "failed with: Exit code 0xc0000043".

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/jElt0K4IR-yhYKN_J9kXng/en-us_image_0000002547275017.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF2126EECE96291D2A45C201752D8BB9B02D8F40843C712CDB0FAC8F85E85968)

**Possible Causes**

This error is an NTSTATUS error code on the Windows system. The error may occur because a corrupted or incomplete executable file is used, or because antivirus software/firewall blocks the loading of the **ninja.exe** file.

**Solution**

1. Open the command line tool in the directory where the problematic **ninja.exe** file is located, and execute the command **ninja.exe --version**. If the version information fails to be output normally, the file may be corrupted or missing; it is recommended to reinstall DevEco Studio.

2. Disable the antivirus software temporarily, or manually add the **ninja.exe** file to the antivirus software's whitelist, and then perform the compilation and building again.

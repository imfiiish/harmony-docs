---
title: "What should I do if 'Error while Deploy Hap' is reported when compilation is successful but installation fails?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-103
fileName: faqs-compiling-and-building-103
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:39"
---
# What should I do if "Error while Deploy Hap" is reported when compilation is successful but installation fails?

**Symptom**

The packed HAR is successfully compiled in the project, but fails to be installed.

```
04/10 14:01:54: Install Failed: error: failed to install bundle. 
code:9568278 
error: install version code not same. 
$ hdc shell rm -rf data/local/tmp/f47e1222b8c64dbe92f86bc3b55cc3d2 
Error while Deploy Hap
```

**Possible Causes**

The **versionCode** field in the **app.json** file of the application to be installed is different from that of the installed one in the system.

**Solution**

Solution 1: You may have installed the application by using the **debug** button in DevEco Studio. Then, you install the application by running the **hdc install** command. You can run the following command to view the **debug** field information of the installed application:

```
bm dump -n application bundleName | grep debug
```

Uninstall and install a common application using the following command:

```
>hdc uninstall application bundleName
```

Clear application data using the following command:

```
hdc shell bm clean -d -n application bundleName
```

Solution 2: The saved data of the application version is inconsistent with that of the newly installed version. Go to **Run** > **Edit Configurations** > **Run/Debug Configuration** and deselect **Keep Application Data**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/dJdoo7xIR3e6cuoqFgnrWg/en-us_image_0000002194159004.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBB4DBD91AF08E0D17EFE79500463AE0D804D8CF4B0AB23B3D92FF68C6FABF67)

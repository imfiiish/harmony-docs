---
title: "How do I install Python on macOS without modifying environment variables?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-test-11
fileName: faqs-app-test-11
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > App Testing"
updated: "2026-05-15 01:46:27"
---
# How do I install Python on macOS without modifying environment variables?

1. Download the official Python installation package for macOS. Python [3.11.7](https://mirrors.huaweicloud.com/python/3.11.7/python-3.11.7-macos11.pkg) is recommended.

2. You can customize the installation on macOS without modifying the environment variables. For details, see [Using Python on macOS](https://docs.python.org/3.14/using/mac.html), and deselecting **UNIX command-line tools** and **shell profile updater**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/stMSlmFBTeGwlM3u4UV48g/en-us_image_0000002498271829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=30A59B1F0F3E9C543A4FB6EA60CE4C8E9CF5E29A8B179EE9DB50AE8A92EAC92E)

3. Close DevEco Studio and modify the **other.xml** file.

```
cd ~/Library/Application\ Support/Huawei/DevEcoStudio6.0/options
```

```
vi other.xml
```

Enter **/python** to locate the **location.python.path** line and change the Python path to **/Library/Frameworks/Python.framework/Versions/3.11/bin**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/fMh4YqUpTcC_EzOGJcG2cQ/en-us_image_0000002465312430.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DFDA3CA4E8051064A41E0DE36ED85B21D639D535C2930F276C5D1F8EE59633B)

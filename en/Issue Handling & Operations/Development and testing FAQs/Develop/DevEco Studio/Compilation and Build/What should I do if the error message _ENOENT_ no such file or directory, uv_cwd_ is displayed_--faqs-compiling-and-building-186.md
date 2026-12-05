---
title: "What should I do if the error message 'ENOENT: no such file or directory, uv_cwd' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-186
fileName: faqs-compiling-and-building-186
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:45"
---
# What should I do if the error message "ENOENT: no such file or directory, uv_cwd" is displayed?

**Symptom**

When a project is rebuilt after being forcibly deleted and manually restored, an error message similar to the following is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/avTgoeZYTBWcdYGCXTcwOg/en-us_image_0000002342994341.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCC8B447C6E03F88BBF656EA1C693A5FC34AE1703326620C08DDF42CEA5A9C7C)

**Possible Causes**

When the Node.js process is running, the **process.cwd()** method returns the current working directory of the process when the process is started or changed through **process.chdir()**. If the current working directory of the process is forcibly deleted (for example, the user manually deletes the project folder), all subsequent operations (such as file reading and directory traversal) that depend on the directory paths will fail and errors will be reported because the referenced directory does not exist.

**Solution 1**

Close all Node.js processes and rebuild the project.

On Linux:

```
pkill node
```

On macOS:

```
killall node
```

On Windows:

```
taskkill /F /IM node.exe
```

**Solution 2**

The no-daemon mode is recommended for pipeline packaging.

Change **--daemon** to **--no-daemon** when running hvigorw assemble app or hvigorw assemble hap.

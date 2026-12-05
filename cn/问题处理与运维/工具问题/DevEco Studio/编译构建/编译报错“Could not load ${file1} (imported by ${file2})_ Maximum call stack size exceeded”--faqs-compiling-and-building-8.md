---
title: "编译报错“Could not load ${file1} (imported by ${file2}): Maximum call stack size exceeded”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-8
fileName: faqs-compiling-and-building-8
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:14:42"
---
# 编译报错“Could not load ${file1} (imported by ${file2}): Maximum call stack size exceeded”

**问题现象**

Stage模板工程编译构建失败，提示 “ERROR: Could not load ${file1} (imported by ${file2}): Maximum call stack size exceeded”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/oThYfAIGT8mddlNkoGAFZg/zh-cn_image_0000002654797835.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCE4B23A3C67383F9CD570D7EDEDDDC788BA0ED41B952CBE2CEB47DE0AE06574)

**解决措施**

问题源于file1位于当前工程外，步骤如下：

1. 在工程中右键选择New > Module...。
2. 选择Static Library模板。
3. 配置build-profile.json中的dependencies添加HAR引用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/JA9r9w5iQN6Rkjfjp50Qbg/zh-cn_image_0000002624638380.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=808894CE278821F87BC90F49C8BBF306D0FC23C41E9A3960F63A3817E44CAA8A)

---
title: "点击CodeGenie顶部栏的新建会话、历史记录等快捷按钮后无反应"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-codegenie-2
fileName: faqs-codegenie-2
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > AI辅助编程"
updated: "2026-10-27 03:14:36"
---
# 点击CodeGenie顶部栏的新建会话、历史记录等快捷按钮后无反应

**问题现象**

CodeGenie使用过程中，点击顶部栏新建会话、历史记录、Agent配置等快捷按钮后无反应。

**问题原因**

代码异常，导致前端渲染问题。

**解决措施**

1. 保存工程并关闭DevEco Studio。
2. 打开当前DevEco Studio的安装目录，按如下安装路径找到codegenie-plugin文件夹，手动删除此文件夹或将此文件夹移动到其他位置缓存备份。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/ql_Y3NLhTuyw94USGWyU9A/zh-cn_image_0000002654838149.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B837C95D4E6EC55AC62AE81EB6AADE76DC441F3AA01C6C6952DF7BD1D62704B1)
3. 在官网链接下载最新发布的DevEco CodeGenie 6.0.2 Release版本，按照插件安装指导安装和使用新版本插件。

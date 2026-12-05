---
title: "如何解决构建流水线提示Couldn't find hvigor/hvigor-wrapper.js的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-75
fileName: faqs-compiling-and-building-75
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:09"
---
# 如何解决构建流水线提示Couldn't find hvigor/hvigor-wrapper.js的问题

1. hvigorw脚本依赖于hvigor-wrapper.js。
2. 在工程外部使用脚本进行编译时：
  1. 确认hvigor-wrapper.js文件是否位于工程的hvigor文件夹中。
  2. 根据文档：搭建流水线，需要先cd到工程的根目录，再调用.hvigorw的各种命令。

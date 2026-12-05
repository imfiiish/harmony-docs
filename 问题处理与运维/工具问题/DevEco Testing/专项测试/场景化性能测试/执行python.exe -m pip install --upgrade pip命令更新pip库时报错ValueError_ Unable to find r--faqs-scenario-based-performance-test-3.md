---
title: "执行python.exe -m pip install --upgrade pip命令更新pip库时报错ValueError: Unable to find resource t64.exe in package pip._vendor.distlib"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-scenario-based-performance-test-3
fileName: faqs-scenario-based-performance-test-3
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 专项测试 > 场景化性能测试"
updated: "2026-10-27 03:15:29"
---
# 执行python.exe -m pip install --upgrade pip命令更新pip库时报错ValueError: Unable to find resource t64.exe in package pip._vendor.distlib

输入python -m pip uninstall pip setuptools卸载setuptools，输入pip install --upgrade setuptools重新安装 setuptools，然后重新执行python -m pip install --upgrade pip更新pip库。

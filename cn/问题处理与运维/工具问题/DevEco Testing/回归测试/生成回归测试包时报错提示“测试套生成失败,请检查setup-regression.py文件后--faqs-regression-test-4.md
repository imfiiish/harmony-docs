---
title: "生成回归测试包时报错提示“测试套生成失败,请检查setup-regression.py文件后重试”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-regression-test-4
fileName: faqs-regression-test-4
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 回归测试"
updated: "2026-10-27 03:15:28"
---
# 生成回归测试包时报错提示“测试套生成失败,请检查setup-regression.py文件后重试”

请检测setup-regression.py文件的写法，使用python setup-regression.py sdist --formats=zip进行本地自验证。验证通过后，再利用插件出包。

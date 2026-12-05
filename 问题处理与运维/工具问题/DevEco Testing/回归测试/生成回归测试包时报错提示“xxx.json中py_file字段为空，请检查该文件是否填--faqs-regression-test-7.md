---
title: "生成回归测试包时报错提示“xxx.json中py_file字段为空，请检查该文件是否填写正确!”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-regression-test-7
fileName: faqs-regression-test-7
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 回归测试"
updated: "2026-11-03 03:57:15"
---
# 生成回归测试包时报错提示“xxx.json中py_file字段为空，请检查该文件是否填写正确!”

当用户在setup-regression.py文件中指定打包的json文件中未声明对应的用例py文件，则会出现该提示，请参考[应用UI测试（基于python）-测试脚本开发快速入门](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/hypium-python-guidelines#section589563925210) 修改用例写法。

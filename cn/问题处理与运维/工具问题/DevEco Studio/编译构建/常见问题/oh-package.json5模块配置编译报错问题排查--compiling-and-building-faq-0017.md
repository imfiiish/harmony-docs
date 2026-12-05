---
title: "oh-package.json5模块配置编译报错问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0017
fileName: compiling-and-building-faq-0017
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:25"
---
# oh-package.json5模块配置编译报错问题排查

**Q：编译报错“The name of the 'xxx' module must be a string, but received a value of type 'xxx'.”。**

**A**：错误描述：模块名称必须是字符串类型。

可能原因：模块下oh-package.json5中配置的模块名name字段，配置值不是字符串类型。

解决措施：在模块的oh-package.json5文件中，将name字段的值修改为字符串类型。

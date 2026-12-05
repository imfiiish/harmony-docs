---
title: "module.json5配置文件中extensionAbilities和requestPermissions的权限声明有何区别"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-access-control-14
fileName: faqs-access-control-14
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 程序访问控制"
updated: "2026-10-27 03:22:21"
---
# module.json5配置文件中extensionAbilities和requestPermissions的权限声明有何区别

- requestPermissions：标识当前应用运行时需向系统申请的权限集合。未在此配置的权限不会生效。
- extensionAbilities.permissions：标识当前ExtensionAbility组件自定义的权限信息。其他应用访问该 ExtensionAbility 时，需申请相应权限，仅用于权限校验。

#### 参考链接

[module.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)

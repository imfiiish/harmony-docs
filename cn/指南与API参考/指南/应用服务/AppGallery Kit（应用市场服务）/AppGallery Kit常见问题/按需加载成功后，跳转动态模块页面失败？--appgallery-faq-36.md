---
title: "按需加载成功后，跳转动态模块页面失败？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/appgallery-faq-36
fileName: appgallery-faq-36
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > AppGallery Kit（应用市场服务） > AppGallery Kit常见问题"
updated: "2026-11-30 07:08:55"
---
# 按需加载成功后，跳转动态模块页面失败？

**问题现象**

按需加载成功后，开发者业务需要跳转到动态模块的页面，使用Navigation跨包路由时返回100005错误码。

**可能原因**

6.0.2(22)及之前版本，不支持Navigation跨包路由方式，从6.1.0(23)开始，[支持开发者使用Navigation跨包路由跳转到动态安装的HSP中的页面](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-navigation-cross-package#系统路由表)，建议检查升级HarmonyOS版本。

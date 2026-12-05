---
title: "按需加载场景中，用户在加载指定模块后是否可以卸载，然后重新发起请求？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/store-faq-30
fileName: store-faq-30
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > AppGallery Kit（应用市场服务） > AppGallery Kit常见问题"
updated: "2026-11-30 07:08:55"
---
# 按需加载场景中，用户在加载指定模块后是否可以卸载，然后重新发起请求？

可以卸载指定模块后重新调用[fetchModules](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-moduleinstallmanager#moduleinstallmanagerfetchmodules)接口发起按需加载请求。

使用hdc指令卸载指定应用的指定模块后重新发起请求，卸载命令请参考：hdc shell bm uninstall -n com.xxxx.instantdownloaddemo -m modulelibName。

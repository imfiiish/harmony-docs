---
title: "变更说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/change-description-510-release
fileName: change-description-510-release
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > DevEco Studio"
updated: "2026-11-30 09:44:08"
---
# 变更说明

#### DevEco Studio中fastjson版本升级

DevEco Studio使用的fastjson版本升级至fastjson2。

**变更影响**

若基于DevEco Studio开发插件时，使用了DevEco Studio携带的fastjson版本，在DevEco Studio 5.1.0.828中使用该插件将报错，提示找不到fastjson lib库。

**适配指导**

请将该插件适配fastjson2，或在插件中自行打包fastjson。

#### 堆栈格式变化

升级到DevEco Studio 5.1.0.828及以上版本，堆栈路径前增加模块的packageName，用于确认堆栈对应的模块。

```
at anonymous (entry/src/main/ets/pages/Index.ets:21:19)     // 变更前
at anonymous entry (entry/src/main/ets/pages/Index.ets:21:19)   // 变更后
```

**变更影响**

DevEco Studio已做兼容，不影响通过DevEco Studio查看和解析日志，但可能影响用户自定义的工具。

**适配指导**

用户根据新格式适配修改。

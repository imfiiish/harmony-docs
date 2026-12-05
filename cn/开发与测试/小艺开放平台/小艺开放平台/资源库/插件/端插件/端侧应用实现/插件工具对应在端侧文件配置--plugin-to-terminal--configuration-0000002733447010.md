---
title: "插件工具对应在端侧文件配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/plugin-to-terminal--configuration-0000002733447010
fileName: plugin-to-terminal--configuration-0000002733447010
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 插件 > 端插件 > 端侧应用实现"
updated: "2026-11-02 09:09:52"
---
# 插件工具对应在端侧文件配置

在端侧应用工程根目录下新建PROJECT_HOME/entry/src/main/resources/base/profile/insight_intent.json文件。

端插件工具的名称和版本号一定要和insight_intent.json文件中的intentName、intentVersion匹配。

```
{
  "insightIntents": [
     {
       "intentName": "CallPhone",
       "domain": "",
       "intentVersion": "1.0.1",
       "srcEntry": "./ets/entryability/InsightIntentExecutorImpl.ets",
       "uiAbility": {
         "ability": "EntryAbility",
         "executeMode": [
           "foreground"
         ]
       }
     },
     {
       "intentName": "LoadCalendarEventCard",
       "domain": "",
       "intentVersion": "1.0.1",
       "srcEntry": "./ets/entryability/InsightIntentExecutorImpl.ets",
       "uiAbility": {
         "ability": "EntryAbility",
         "executeMode": [
           "background"
         ]
       }
     },
     {
       "intentName": "Travel",
       "domain": "",
       "intentVersion": "1.0.1",
       "srcEntry": "./ets/entryability/InsightIntentExecutorImpl.ets",
       "form": {
         "ability": "EntryFormAbility",
         "formName": "widget"
       }
     },
    {
     "intentName": "SearchWeather",
     "domain": "",
     "intentVersion": "1.0.1",
     "srcEntry": "./ets/entryability/InsightIntentExecutorImpl.ets",
     "uiExtension": {
        "ability": "EntryEmbeddedUIExtAbility"
     }
    },
    {
       "intentName": "ServiceExtensionIntent",
       "domain": "",
       "intentVersion": "1.0.1",
       "srcEntry": "./ets/entryability/InsightIntentExecutorImpl.ets",
       "serviceExtension": {
          "ability": "ServiceExtAbility"
       }
     }
   ]
 }
```

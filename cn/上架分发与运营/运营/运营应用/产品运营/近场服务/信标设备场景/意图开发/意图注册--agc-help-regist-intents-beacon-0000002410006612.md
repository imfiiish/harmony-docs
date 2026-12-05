---
title: "意图注册"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-regist-intents-beacon-0000002410006612
fileName: agc-help-regist-intents-beacon-0000002410006612
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > 信标设备场景 > 意图开发"
updated: "2026-10-09 13:46:25"
---
# 意图注册

1. 确认需要使用的意图之后，工程中右击“entry”目录，选择“New > Insight Intent”新建意图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/Y-GUyYtiQ4mDwVC1GSI6cw/zh-cn_image_0000002719090430.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7366E9C3CA0462F080C0507207D06A4827ACF51FB0E87830508B839EC176CB6)
2. 在配置文件（#PROJECT_HOME/entry/src/main/resources/base/profile/insight_intent.json）中配置意图。以“旅游”垂域下的“查看旅游攻略”意图场景为例，“insight_intent.json”文件配置示例和说明如下。
  垂域Schema的所属垂域、意图名称，须分别与insight_intent.json文件中的domain、intentName保持一致。
  ```
  {
    // 应用支持的意图列表
    // 必须声明应用支持插件包含的必选意图，应用上架时会进行校验
    "insightIntents": [
      {
        // 意图名称
        // 名称应当遵循意图框架规范，当前仅支持预置垂域意图，不允许自定义
        // 应用内意图名称唯一，不允许出现相同的名称定义
        "intentName": "ViewTravelGuides",
        // 意图所属的垂域
        "domain": "TravelDomain",
        // 意图版本号
        // 插件引用意图时会校验该版本号，只有和插件定义的版本号一致才能正常调用
        "intentVersion": "1.0.1",
        // 意图调用逻辑入口
        "srcEntry": "./ets/entryability/InsightIntentExecutorImpl.ets",
        "uiAbility": {
          // 意图所在module、ability，以及代码相对路径入口
          "ability": "EntryAbility",
          // UIAbility支持前后台两种执行模式
          "executeMode": [
            "background",
            "foreground"
          ]
        }
      }
    ]
  }
  ```
3. 如果您需要在同一个HarmonyOS应用/元服务内注册多个意图，可参照如下示例配置“insight_intent.json”文件。
  ```
  {
    // 应用支持的意图列表
    // 必须声明应用支持插件包含的必选意图，应用上架时会进行校验
    "insightIntents": [
      {
        // 意图名称1
        // 名称应当遵循意图框架规范，当前仅支持预置垂域意图，不允许自定义
        // 应用内意图名称唯一，不允许出现相同的名称定义
        "intentName": "ViewTravelGuides",
        // 意图所属的垂域
        "domain": "TravelDomain",
        // 意图版本号
        // 插件引用意图时会校验该版本号，只有和插件定义的版本号一致才能正常调用
        "intentVersion": "1.0.1",
        // 意图调用逻辑入口
        "srcEntry": "./ets/entryability/InsightIntentExecutorImpl.ets",
        "uiAbility": {
          // 意图所在module、ability，以及代码相对路径入口
          "ability": "EntryAbility",
          // UIAbility支持前后台两种执行模式
          "executeMode": [
            "background",
            "foreground"
            ]
  		}
        },   {
        // 意图名称2
        // 名称应当遵循意图框架规范，当前仅支持预置垂域意图，不允许自定义
        // 应用内意图名称唯一，不允许出现相同的名称定义
        "intentName": "ViewSceneryInfo",
        // 意图所属的垂域
        "domain": "TravelDomain",
        // 意图版本号
        // 插件引用意图时会校验该版本号，只有和插件定义的版本号一致才能正常调用
        "intentVersion": "1.0.1",
        // 意图调用逻辑入口
        "srcEntry": "./ets/entryability/InsightIntentExecutorImpl.ets",
        "uiAbility": {
          // 意图所在module、ability，以及代码相对路径入口
          "ability": "EntryAbility",
          // UIAbility支持前后台两种执行模式
          "executeMode": [
            "background",
            "foreground"
          ]
        }
      }
    ]
  }
  ```

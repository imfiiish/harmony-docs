---
title: "如何隐藏应用启动时展示的应用图标"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-150
fileName: faqs-ability-150
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:45"
---
# 如何隐藏应用启动时展示的应用图标

#### 问题现象

应用启动时会先展示应用图标，然后再跳转至首页（如下效果图所示）。如何隐藏该应用图标呢？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/VnIk0Q4NTDSxGbak1qgkbw/zh-cn_image_0000002628789248.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=96BE89F1EA61EE4C020D7B60169D4EE268FEFA11873AB94546509113644194ED)

#### 背景知识

[abilities标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#abilities标签)描述UIAbility组件的配置信息，标签值为数组类型，该标签下的配置只对当前UIAbility生效。其中startWindowIcon指定当前UIAbility组件启动页面图标资源文件，startWindowBackground指定当前UIAbility组件启动页面背景颜色资源文件。

#### 解决方案

1. 将entry模块的module.json5配置文件中abilities标签下的startWindowIcon字段设置为透明的空图片。
  ```
  "startWindowIcon": "$media:startIcon1", // 将启动页面图标设置成透明的空图片
  "startWindowBackground": "$color:start_window_background", // 背景颜色
  ```
2. 对于浅色模式和深色模式下，可以分别在entry模块的两个color.json配置文件中配置两套color资源，startWindowBackground配置白色和黑色即可。其中浅色模式的color.json文件路径为“src/main/resources/base/element/color.json”；深色模式的color.json文件路径为“src/main/resources/dark/element/color.json”。
  浅色模式：
  ```
  {
    "color": [
      {
        "name": "start_window_background",
        "value": "#FFFFFF"
      }
    ]
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/-OS808MkRey8QFm1PZQ6pg/zh-cn_image_0000002628629350.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5D12CE6F7146B191876ABED514B24ECB5B2757EC2A66FB68B73EE34D7B622DB)
  深色模式：
  ```
  {
    "color": [
      {
        "name": "start_window_background",
        "value": "#000000"
      }
    ]
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/raKVtu_ARGqVWAHftk4-PQ/zh-cn_image_0000002658988571.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C33676BA05B5A58434CA6FBCD6EF400E9003741192F61C17D4DFC791EE9E9A0)

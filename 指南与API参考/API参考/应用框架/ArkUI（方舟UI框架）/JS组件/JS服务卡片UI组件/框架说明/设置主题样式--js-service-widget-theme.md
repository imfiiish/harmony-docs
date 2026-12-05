---
title: "设置主题样式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-theme
fileName: js-service-widget-theme
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > JS组件 > JS服务卡片UI组件 > 框架说明"
updated: "2026-11-30 07:23:48"
---
# 设置主题样式

卡片目前支持修改的主题样式如下：

| 名称 | 描述 |
| --- | --- |
| app_background | 设置卡片背景颜色。默认为纯白色。 |

修改主题样式需要在widget文件夹下手动创建与pages同级的resources文件夹，在widget/resources/styles/default.json文件中配置主题样式。例如，修改卡片默认的背景色为浅灰色：

```
{
  "style": {
    "app_background": "#dcdcdc"
  }
}
```

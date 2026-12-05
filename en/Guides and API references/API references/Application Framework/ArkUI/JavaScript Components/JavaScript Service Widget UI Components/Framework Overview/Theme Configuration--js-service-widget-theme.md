---
title: "Theme Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-theme
fileName: js-service-widget-theme
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript Service Widget UI Components > Framework Overview"
updated: "2026-12-02 11:59:57"
---
# Theme Configuration

The following theme style can be modified for a widget.

| Name | Description |
| --- | --- |
| app_background | Background color of the widget. The default color is white. |

To modify the theme style, manually create a **resources** folder at the same level as the **pages** folder in the widget folder, and configure the theme style in the **widget/resources/styles/default.json** file. For example, the sample code below changes the default background color of a service widget to light gray.

```
{
  "style": {
    "app_background": "#dcdcdc"
  }
}
```

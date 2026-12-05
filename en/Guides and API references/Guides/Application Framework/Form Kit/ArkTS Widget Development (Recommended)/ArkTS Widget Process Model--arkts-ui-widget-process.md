---
title: "ArkTS Widget Process Model"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-process
fileName: arkts-ui-widget-process
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended)"
updated: "2026-12-02 11:50:03"
---
# ArkTS Widget Process Model

This section describes the processes of a widget from creation to display. For details, see the figure below.

**Figure 1** Widget process model

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/tzAaHBEiReqA18wEqAMYqg/en-us_image_0000002828549579.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=0216741521E8BA8EF64CD9DAF3AD2F8928EEAE123885BC8975A2E39EC70F3F60)

- Widget host process: a host process that displays the widget UI, for example, the home screen process.
- Widget rendering process: a process that loads and renders widget UIs in the system. All widgets are rendered in the same process, and different widget UIs are isolated by VMs.
- Widget Manager process: a System Service ([SA](https://developer.huawei.com/consumer/en/doc/lite-wearable-guides/serviceability-overview)) for unifying the widget lifecycle.
- Widget provider process: an application process that provides widgets, including the main process running the UIAbility of the application and the independent [FormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability) process of the widget. The memory of the two processes is isolated, but they share the same file sandbox.

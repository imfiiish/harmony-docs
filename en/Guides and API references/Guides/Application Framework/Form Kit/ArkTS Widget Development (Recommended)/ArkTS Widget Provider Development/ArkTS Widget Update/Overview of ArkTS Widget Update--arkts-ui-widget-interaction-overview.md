---
title: "Overview of ArkTS Widget Update"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-interaction-overview
fileName: arkts-ui-widget-interaction-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development > ArkTS Widget Update"
updated: "2026-12-02 11:51:29"
---
# Overview of ArkTS Widget Update

Both the widget host (for example, the home screen) and the widget provider can trigger updates to the widget page. Moreover, the widget framework notifies the widget provider of updates according to the scheduled information. Therefore, widget updates include active updates initiated by the widget provider, active updates initiated by the widget host, and interval-based or time-specific updates. In all these update modes, the widget provider is responsible for pushing the widget data to be updated.

#### Widget Data Interaction

The ArkTS Widget Manager supports the data interaction between the widget provider (for example, applications) and widget. The widget transfers data to the widget provider through [postCardAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-postcardaction#postcardaction-1), and the widget provider can transfer data to the widget through [updateForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider#formproviderupdateform). After the widget provider transfers data to the widget, the data can be used for widget page refresh.

The widget provider and widget are independent of each other. Therefore, data can be transferred only through [LocalStorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstorageprop), and the **getContext** method cannot be used. After the widget provider pushes data, the widget UI receives it via **LocalStorageProp**, and the received data is converted to a string.

#### Page Update Modes

Widgets can be updated actively or passively based on the triggering mode.

#### Active Update

Active updates include the updates triggered by the widget provider and the widget host. For details, see [Active Update of ArkTS Widgets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-active-refresh).

**Figure 1** Flowchart of active update by the widget provider

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/UG9Z32OyS_yiJiPkxQauZA/en-us_image_0000002800109690.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=6620C4A1E21795B911C7144FFF4D80A79DE64B213F6CF5C20856729EFA82FFFC)

If there is a need to update widget data, the widget provider, as long as it is running, can proactively update the widget using the [updateForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider#formproviderupdateform) API provided by formProvider.

**Figure 2** Flowchart of active update by the widget host

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/u8KalPGHQeGhpQS-Xo7viQ/en-us_image_0000002828549583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=237954F49A9FA2E28A8BFC195507B893740A347CE114A003D487AAB25D906747)

When the widget host detects a change in the system language or theme mode (such as light or dark mode), it can proactively request a widget update through the requestForm API provided by formHost (available only for system apps). The widget management service then notifies the widget provider to complete the update.

#### Passive Update

Passive update includes interval-based update and time-specific update. For details, see [Passive Update of ArkTS Widgets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-passive-refresh).

Interval-based update: The widget content will be automatically updated at the specified interval by calling [onUpdateForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonupdateform).

Time-specific update: The widget content will be automatically updated at a designated time every day.

**Figure 3** Flowchart of interval-based and time-specific updates by the widget provider

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/CSkUJEBlR1WnEv-uqYlwhQ/en-us_image_0000002828669511.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFE459550369556C4AF594A7B81AAD7D2B46E4BE9FD1C5C08AEA8F2BACBFAA8E)

Based on the scheduled update information configured by the widget provider, the widget manager determines whether to instruct the provider to update the widget, considering factors such as timing information, widget visibility status, and the number of updates.

#### Constraints

1. The widget provider is only allowed to update its own widgets.
2. The widget host is only allowed to update the widgets added to it.
3. If widget refresh data is updated through shared memory, the total refresh data size must not exceed 10 MB. When using [createFormBindingData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formbindingdata#formbindingdatacreateformbindingdata), the number of refreshed images must not exceed 20 (for API version 19 and earlier, the limit is 5 images, each limited to 2 MB). When using [createFormBindingDataEx](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formbindingdata#formbindingdatacreateformbindingdataex), the number of refreshed images must not exceed 30. Images exceeding the limits may display abnormally.

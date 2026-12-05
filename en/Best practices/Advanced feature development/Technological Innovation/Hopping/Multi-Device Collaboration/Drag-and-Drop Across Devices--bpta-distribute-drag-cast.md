---
title: "Drag-and-Drop Across Devices"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-distribute-drag-cast
fileName: bpta-distribute-drag-cast
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Hopping > Multi-Device Collaboration"
updated: "2026-11-23 13:48:12"
---
# Drag-and-Drop Across Devices

Cross-device drag and drop allows the keyboard and mouse to be shared across devices. Files (in PDF format), text, images, and video can be dragged and dropped between tablets or any 2-in-1 devices.

For example, two tablets can share a set of keyboard and mouse. A user can drag the material in device **A** to device **B** in one step using cross-device drag and drop, implementing cross-device collaborative work.

In the current system app, the **Files** and **Browser** support only drag-out, and **Notepad** supports drag-in and drag-out. Users can:

- Drag an image from the file manager of device A to the Notepad app of device B.
- Drag a text in Notepad on device A to Notepad on device B, and use the keyboard connected to device A to enter the text on device B, implementing collaborative operation.

You can drag components to or out of a device based on service requirements.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/m9NK4B89Sa-T9sTxIpNkKg/en-us_image_0000002795565210.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4EAD1DF90448C8DC8B804414E4C1296B58FD3A6632E92180CC3C27C928E6F10)

#### Working Principles

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/sHcoiB6UT3SAulEag1u3VA/en-us_image_0000002795405272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AE5414DB9C6BFB37788D9B7D31527677B9908041BCF992D4E75324FD6D1F656)

1. A drag-and-drop event is triggered when a user clicks a component.
2. The data to be dragged is set in the app.
3. The system completes cross-device data processing without interrupting the app running.
4. When a user releases the button, the drag release event is triggered.
5. The app on the target device obtains and processes the dropped data.

#### Constraints

These features can be used only when the following conditions are met:

- Supported devices
  Tablets or 2-in-1 devices running HarmonyOS NEXT Developer Preview0 or later.
- Usage restrictions
  - The same HUAWEI ID is logged on both devices.
  - Wi-Fi and Bluetooth must be enabled on both devices, and the devices must be connected to the same LAN.
  - Screen hopping must be enabled.
  - The resource files preset in the app (that is, the resource files that are contained in the HAP before the app is installed) cannot be dragged and dropped across devices.

#### API Description

Before developing a specific feature, read reference documents to obtain the detailed API description.

- Drag-and-drop control: attribute indicating whether the component can respond to drag and drop events. Only the component with the draggable attribute set to true can respond to drag-and-drop events.
  By default, some components support drag-and-drop control. For these components, you only need to set **draggable** to **true**. The system automatically implements the write operation of **onDragStart** or the read operation of **onDrop** based on the component support.
- Drag-and-drop event: A drag-and-drop event is triggered when a component is selected and dragged.
  Components can be dragged in or out based on service requirements.

#### Development Example

Drag-and-drop events are operated and responded by a click on the left mouse button. For details about development examples, see [Drag Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop).

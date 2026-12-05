---
title: "Device Interconnectivity (RichEditor Control)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/servicecollaboration-richeditor-title
fileName: servicecollaboration-richeditor-title
lang: en
section: "Guides and API references > Guides > System > Network > Service Collaboration Kit"
updated: "2026-12-02 11:52:47"
---
# Device Interconnectivity (RichEditor Control)

[RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) has integrated the Device Interconnectivity capability, which allows users on a tablet or PC/2-in-1 device to invoke the camera, scanning, and gallery (image access) functions of a phone via the right-click menu.

#### Use Cases

You can leverage this capability to implement device interconnectivity and enable the use of camera, scanning, and gallery functions of other devices.

#### Constraints

This capability can be used only when the following conditions are met:

- **Device constraints**
  - Local device: a tablet or PC/2-in-1 device running HarmonyOS 5 or later.
  - Remote device: a phone or tablet that runs HarmonyOS 5 or later and supports the camera function.
- **Usage constraints**
  - The same HUAWEI ID is signed in on both devices.
  - Device Interconnectivity APIs can be called to invoke devices based on specific invoking policies: A PC/2-in-1 device can invoke a tablet or phone, while a tablet can only invoke a phone. The local device and remote device cannot be of the same type.
  - Wi-Fi and Bluetooth are enabled on both devices. To improve camera wake-up speed, it is recommended that the local and remote devices be connected to the same LAN whenever possible.

#### Development Procedure

Add the [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) component. A user can right-click within the component to open a shortcut menu and select a required capability of another device to import images. The **onWillChange** attribute is used to process the returned images.

```
@Entry
@Component
struct Index {
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };

  build() {
    Column() {
      Column() {
        RichEditor(this.options)
          .onWillChange((value: RichEditorChangeValue) => {
            if (value?.replacedImageSpans[0]?.imageStyle?.objectFit != 0) {
              return true;
            }
            for (let item of value.replacedImageSpans) {
              this.controller.addImageSpan(item.valuePixelMap, {
                imageStyle: {
                  size: ['500px', '500px'],
                  layoutStyle: {
                    borderRadius: '10px'
                  }
                }
              });
            }
            return false;
          })
          .borderWidth(1)
          .borderColor(Color.Green)
          .width('100%')
          .height('100%')
      }
      .borderWidth(1)
      .borderColor(Color.Red)
      .width('100%')
      .height('70%')
    }
  }
}
```

The process of using **RichEditor** is as follows:

1. Right-click within the RichEditor component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/Ld-v_ArxRButKr0tgqE5pQ/en-us_image_0000002828549769.png?HW-CC-KV=V1&HW-CC-Date=20261205T130439Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FA649CB9C447854B5F10F5A387E1629FA04D4CA46E5BF8D206BB27799554287)

1. Select the capability to use.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/woSD0LxRSFOZXI4qteEDZA/en-us_image_0000002828669697.png?HW-CC-KV=V1&HW-CC-Date=20261205T130439Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BB2237FA1DA49C5F5B3840CAD7E5FE0E9DFE570FBAA45C658687597A07E959C)

1. Wait for the remote device to take a photo and send it back.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/qKT6vla3TR6ASPOOrUR6zg/en-us_image_0000002800269812.png?HW-CC-KV=V1&HW-CC-Date=20261205T130439Z&HW-CC-Expire=31536000000&HW-CC-Sign=F301949DED185C7C46845A2A48CC35B032066C5DCEF1C3F743385B8E982B53CC)

1. After the photo is sent back, an image appears behind the cursor.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/6pe27k9FRsacHlhtkPU7MQ/en-us_image_0000002800109876.png?HW-CC-KV=V1&HW-CC-Date=20261205T130439Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAB2B4544F5887F6799429812FE16EF2959A10F0B5F8CCB0844DE0DF0A7A468E)

#### Disabling Device Interconnectivity of RichEditor

To disable the Device Interconnectivity capability integrated into **RichEditor** (shown in the right-click menu), you can remove the relevant menu items through the **editMenuOptions** attribute. The following is the sample code:

```
@Entry
@Component
struct Index {
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };

  build() {
    Column() {
      Column() {
        RichEditor(this.options)
          .editMenuOptions({
            onCreateMenu: (menuItems: Array<TextMenuItem>) => {
              if (menuItems.length === 0) {
                return menuItems;
              }
              let newMenuItems: TextMenuItem[] = [];
              menuItems.forEach((item, index) => {
                if (!item.id.equals(TextMenuItemId.COLLABORATION_SERVICE)) {
                  newMenuItems.push(item);
                }
              });
              return newMenuItems;
            },
            onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
              return false;
            }
          })
          .borderWidth(1)
          .borderColor(Color.Green)
          .width('100%')
          .height('100%')
      }
      .borderWidth(1)
      .borderColor(Color.Red)
      .width('100%')
      .height('70%')
    }
  }
}
```

---
title: "Previewing an ArkUI Page or Component"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-arkui
fileName: ide-previewer-arkui
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Previewing the UI"
updated: "2026-12-03 06:51:00"
---
# Previewing an ArkUI Page or Component

ArkUI preview supports page preview, component preview, multi-breakpoint preview, and widget preview. As shown in the figure below, the left icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/nK4HbJ2cRlSw8eeJDtze6w/en-us_image_0000002792863648.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1407CC89594D7DBAAA08E8DFEA106C83570B2B8A9318A52578337FFA24F4D110) corresponds to page preview, the middle icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/WnayytVERBudkda9YZBhYA/en-us_image_0000002793023608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=10F2270B1B33B990DC48ECF54422E98DAE764F781C6254BCB2E192C54C18B5A9) corresponds to component preview, and the right icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/z3isMsogRjKFc8GW41KQzA/en-us_image_0000002821823553.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=765B7AE5B8B0D384DF5ABC7F75DAEDB07675AC2F6C30BE65D7A2E005594533C1) corresponds to multi-breakpoint preview. Widget preview can be enabled directly after a widget file is created.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/SftuRLsMTbK3VWcLz8t_fw/en-us_image_0000002821743551.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=75226AEE6294094F26A40CA102A7DEC59B04D16AC726BB3608A6B12A97F9D784)

#### Previewing a Page

ArkTS apps/atomic services support page preview. To use this feature, add the @Entry decorator at the top of the project's .ets file.

The following exemplifies how to use the @Entry decorator:

```
@Entry
@Component
struct Index {
  @State message: string = 'Hello World'

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### Previewing a Component

ArkTS apps/atomic services support component preview. Component preview supports real-time preview, but not dynamic pictures or dynamic preview. Before previewing a component, you must decorate it with the @Preview decorator. In a single source file, you can use up to 10 @Preview decorators to decorate custom components.

The following exemplifies how to decorate a component with the @Preview decorator:

```
@Preview({
  title: 'ContentTable'
})
@Component
struct ContentTablePreview {
  build() {
    Flex() {
      ContentTable({ foodItem: getDefaultFoodData() })
    }
  }
}
```

Below is a preview of the component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/1w1-q0kyTfW4pcX3yAMO8w/en-us_image_0000002821823559.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B5240AF9DA209A07E3C81A32B972805F7D6AB4181BF4BC52F1A81F3240854D8)

The preset device for preview is a phone in the following settings. To preview your app/atomic service on a different device, modify the fields under @Preview.

```
@Preview({
  title: 'Component1',  // Name of the component to preview.
  deviceType: 'phone',  // Type of the device for rendering and previewing the component. The default value is phone.
  width: 1080,  // Width of the preview device, in pixels.
  height: 2340, // Height of the preview device, in px.
  colorMode: 'light',  // Color mode of the preview device. The value can only be light.
  dpi: 480, // Screen DPI value of the preview device.
  locale: 'zh_CN', // Language of the preview device, for example, zh_CN or en_US.
  orientation: 'portrait',  // Screen orientation of the preview device. The value can be portrait or landscape.
  roundScreen: false  // Whether the screen shape of the preview device is round.
})
```

If the component you want to preview depends on parameter injection, add the @Preview decorator as follows: Define a component fragment, declare in the fragment the component to be previewed and parameter dependency, and add the **@Preview** decorator to the component fragment. For example, to preview the component below:

```
@Component
struct Title {
  @Prop context: string; 
  build() {
    Text(this.context)
  }
}
```

Add @Preview as follows:

```
@Preview
@Component    // Define the component fragment TitlePreview.
struct TitlePreview {
  build() {
    Title({ context: 'MyTitle' })    // Declare the component to preview, Title in this case, and the parameter {context: 'MyTitle'} on which the component depends.
  }
}
```

#### Multi-Breakpoint Preview

Since version 26.0.0, multi-breakpoint preview is available for ArkTS apps and atomic services, enabling simultaneous display of preview views for eight typical [breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301). Real-time preview and quick preview are not supported in multi-breakpoint preview mode. If images are excessively large or numerous, they may fail to be displayed during preview.

Multi-breakpoint preview is implemented by adding the @Entry decorator at the top of the .ets file of your project. The sample code is as follows:

```
@Entry
@Component
struct Index {
  @State message: string = 'Hello World'

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

The multi-breakpoint preview effect of the preceding sample is shown in the figure below, which displays preview results under eight typical breakpoints.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/PQPYbGFHQkCRPQbX5iOEkw/en-us_image_0000002821743545.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC50DA2B33E5B4624D0A4BC02C18C526EE03596B891CC36AAFFE5F2414961787)

You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/GXHYh5UZS9CIY-Pz4WXOwA/en-us_image_0000002792863636.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5A71F84229404D716C9E99D5CDF8527F9E3E4D7E121E01E1A978A800300ECA3) on each preview view to check the component tree for that breakpoint.

Three-way linkage is supported between the code editor, UI, and component tree:

- When a component on the UI is selected, the corresponding component in the component tree is selected, and the matching code block in the layout file within the code editor is highlighted.
- When a code block in the layout file is selected, the corresponding component is highlighted on the UI, and the matching node in the component tree is marked as selected.
- When a component in the component tree is selected, both the corresponding code block and the UI component are highlighted.
- Modification of component attributes on the attribute panel is not supported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/OCuMxbkcSv2AP8cS4KcmBA/en-us_image_0000002821823549.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=568BEF1A22907EFCFAFE52BF17EE6D4B862EA7C40F28CA61A64F27DC630D71FD)

#### Previewing a Widget

After creating a widget and selecting the widget file, click **Previewer** on the right to preview the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/u9vdoQsFTZOKovOCRgC86A/en-us_image_0000002792863640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A08001C164049BFF1EEBB654146260B8AC2A35C38F6056D016156CC59AC041D)

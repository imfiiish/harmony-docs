---
title: "UI Preview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-ide-previewer
fileName: ui-ide-previewer
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Debugging and Optimization"
updated: "2026-12-02 11:50:00"
---
# UI Preview

DevEco Studio provides the UI preview function, which allows you to view the UI effect and adjust the page layout at any time. You can preview both pages and components. The icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/fAVyvMw-RAadzx06a84htg/en-us_image_0000002828669357.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=39006A99256F960EE067078D5FB26810B4B4C943894208066D69873B578FA525) on the left in Figure 1 indicates page preview, while the icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/S_LK0k_KTYCgVtwNMU93Xw/en-us_image_0000002800269476.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=3991BD6710A14022FD74761178982DD22FC2A2CF4EBC3580822722A8ADCC9BE8) on the right indicates component preview.

Due to differences between the operating system and real devices, the preview effect may vary from the actual device performance. The preview is for reference only. Verify the actual performance on real devices.

**Figure 1** Preview icons

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/vDLNO4kxTW6iTkOUDR5WaA/en-us_image_0000002800109540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECA1D8CE8FA8D40EF03B1B1E6074375AE3193C18DEFA971FF43E477256CFDDAC)

#### Page Preview

Both ArkTS applications and atomic services support page preview. Page preview is achieved by adding the [@Entry](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#entry) decorator to the custom component in the project's .ets file, allowing you to view the current UI page effect.

- To start page preview, select the target .ets page and click the Previewer button in the right sidebar.
- Hot reload: After starting page preview, you can add, delete, or modify UI components. Press **Ctrl+S** to save changes, and the Previewer will refresh without requiring a restart.
- Routing capability: Supports page switching through the routing capability to view the preview effect of other pages.

In addition to basic page preview, the following enhanced features are available:

#### Instant Preview

When modifying component attributes, you can view changes immediately without pressing **Ctrl+S**. Instant preview is enabled by default. To disable it, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/VRMyOyvwRAqWAVg5yR-JFA/en-us_image_0000002828549433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B79043AF6FBDCF1FCED9C3C75DBC6E562A249046C51B5714C9879D4EAF727FD) in the Previewer's upper right corner.

Instant preview is not supported in the following scenarios:

- Components that are not displayed
- Adding or deleting components
- Components containing private variables or untyped controllers
- Components using the decorators such as @Builder, @Style, and @Extend.
- Components importing external components or modules via import
- Modifying state variables

Figure 2 shows the demonstration.

**Figure 2** Instant preview demonstration

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/DrRbltEYTTC1urvfROAjEg/en-us_image_0000002828669359.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1179DC02A3098DDF908460651AAD84269F5A17DFCBD6DD760C965890F0689CD)

#### Inspector Two-way Preview

Bidirectional synchronization between the .ets file and Previewer is supported. Click the Previewer icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/-0C9dJtzQOeM5BW8Jds6lA/en-us_image_0000002800269478.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=073914526ECA7419C6CE098B4B53537D7E8A1E4948430715E704B66C7944D478) to enable this feature.

When this feature is enabled, the code editor, UI preview, and component tree become interconnected:

1. Selecting a component in the Previewer highlights the corresponding component in the component tree and the relevant code block in the editor.
2. Selecting a code block in the editor highlights the corresponding component in both the Previewer and component tree.
3. Selecting a component in the component tree highlights the corresponding code block and Previewer component.
4. In the Previewer, you can modify editable properties or styles via the component's property panel. Changes made in the preview are automatically synced to the code editor and immediately refresh the previewer. Similarly, source code modifications in the editor also trigger an instant preview update, along with updated component tree information and property details.

Figure 3 shows the demonstration.

**Figure 3** Inspector two-way preview demonstration

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/U_vnWdU4RHCaOpZhwJgGuQ/en-us_image_0000002800109542.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=C48957825F7E06221518167C4AA563BF92C5CAB094714296922E4F32293E9C32)

#### Component Preview

ArkTS apps/atomic services support the component preview feature. Component preview is implemented by adding the [@Preview decorator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-previewer#preview-decorator) before a custom component. In a single source file, you can use up to 10 @Preview decorators to decorate custom components. Launch method:

- For components decorated with both @Entry and @Preview, clicking the Previewer button starts page preview. After loading, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/9PQMGuRlRSeHJnR3HGkvMw/en-us_image_0000002800269476.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7520549DA253B34DEC7F085C6B9808944E6C82166C7E0F97A9220FE73959027) to switch to component preview.
- For components decorated with only @Preview, clicking the Previewer button directly starts component preview.

During component preview, the default attributes of the @Preview decorator are used. For details, see [PreviewParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-previewer#previewparams9). You can configure @Preview parameters to specify device attributes, including device type and screen shape.

Example of using the @Preview decorator:

```
@Entry
@Preview
@Component
struct ComponentPreviewOne {
  build() {
    Column() {
      Text('this is component previewer One')
        .height(80)
        .fontSize(30)
      // Replace $r('app.media.startIcon') with the image resource file you use.
      Image($r('app.media.startIcon'))
        .height(300)
        .width(300)
    }
  }
}

@Preview
@Component
struct ComponentPreviewTwo {
  build() {
    Column() {
      Text('this is component previewer Two')
        .height(80)
        .fontSize(30)
        .fontColor(Color.Pink)
      // Replace $r('app.media.startIcon') with the image resource file you use.
      Image($r('app.media.startIcon'))
        .height(300)
        .width(300)
    }
  }
}
```

Figure 4 shows the demonstration.

**Figure 4** Component preview effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/L-HUwrW0T2GGQIQkvFrVuw/en-us_image_0000002828549435.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5C84FF2480304C13BE1CB425A33D571CA57FFD977F33D4D397DEF8B43FD5AEA)

#### Dynamic Resolution Adjustment

Applications and atomic services can run on various devices with different screen resolutions, shapes, and sizes. The Previewer supports dynamic resolution changes, allowing you to check UI layouts and interactions across different devices. To use this feature: After starting page preview, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/0j0peaiIRg24XeribpZZIA/en-us_image_0000002828669361.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=C20C8580E8B3745BB573DA85C7C575C1AD01C42B59CF1C1C7116E34121FF4E25) in the upper right corner and drag the selection box to adjust the screen size dynamically.

Figure 5 shows the demonstration.

**Figure 5** Dynamic resolution adjustment effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/HxYeTTntQEKG-hKlf48Aeg/en-us_image_0000002800269480.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=57C7DE0C1984B74661F597ABDDA541EAB570D2CA67EE82011DC06A2BA82EFEBF)

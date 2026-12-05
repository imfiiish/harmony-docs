---
title: "Enhanced SVG Tag Parsing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities
fileName: ts-image-svg2-capabilities
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Images and Videos"
updated: "2026-12-02 11:57:29"
---
# Enhanced SVG Tag Parsing

In API version 21 and later, when the [supportSvg2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#supportsvg221) attribute of the **Image** component is set to **true**, enhanced SVG tag parsing is enabled. This feature implements the following capabilities defined in the SVG 1.1 specification:

- Usability enhancements: (1) The default parsing format for SVG image source colors is changed from #ARGB to #RGBA, complying with the SVG standard. (2) Strict URL type validation is conducted for referenced resources. (3) The **Image** component's [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) attribute takes effect for the entire SVG image source. (4) The **Image** component's [fillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#fillcolor20) attribute respects **fill='none'** declarations in the SVG source.
- Advanced affine transformation support: configurable global pivot points, local rotation centers for **rotate** transformations, matrix transformation modes, invalid value detection and handling, affine transformations in clipping paths, and combined transformation scenarios.
- Extended parsing capabilities: [viewBox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#configurable-alignment-and-scaling-rules-for-viewbox) allows customizing alignment and scaling rules, parsing clipping path units, parsing gradient units, parsing mask units and mask content units, parsing pattern units and pattern content units, and parsing filter units and primitive units.
- Enhanced display effects: (1) The opacity attribute of the **<g>** (group) element takes effect for all nested child elements in the group. (2) The following features are enhanced: processing for the **clip-path** rule in **<g>** tags, tiling effects and offset value processing for pattern elements, and translation and scaling effects for linear and radial gradients; (3) The default behavior for abnormal mask and filter parameters is updated.

#### Impact of Enhanced SVG Tag Parsing on Elements and Attributes

The following table describes the SVG elements and attributes affected when enhanced parsing is enabled.

| Element | Attribute | Description |
| --- | --- | --- |
| clipPath | clipPathUnits | **clipPathUnits**: defines the coordinate system reference for the clipping path. Values: **userSpaceOnUse** (absolute coordinate system) and **objectBoundingBox** (coordinate system relative to the bounding box of the applied element). |
| filter | filterUnits primitiveUnits x y width height | **filterUnits**: coordinate and size reference for the filter effect area. **primitiveUnits**: coordinate and size reference for filter primitive elements. Values of **filterUnits** and **primitiveUnits**: **userSpaceOnUse** (absolute coordinate system) and **objectBoundingBox** (coordinate system relative to the bounding box of the applied element). **x**: x-axis offset component of the filter area. The default value is **-10%**. **y**: y-axis offset component of the filter area. The default value is **-10%**. **width**: width of the filter area. The default value is **120%**. **height**: height of the filter area. The default value is **120%**. |
| mask | maskUnits maskContentUnits x y width height | **maskUnits**: coordinate system and rendering mode for the mask. **maskContentUnits**: coordinate system and rendering mode for elements within the mask. Values of **maskUnits** and **maskContentUnits**: **userSpaceOnUse** (absolute coordinate system) and **objectBoundingBox** (coordinate system relative to the bounding box of the applied element). **x**: x-axis offset component of the mask area. The default value is **-10%**. **y**: y-axis offset component of the mask area. The default value is **-10%**. **width**: width of the mask area. The default value is **120%**. **height**: height of the mask area. The default value is **120%**. |
| radialGradient | gradientUnits | **gradientUnits**: coordinate reference system for the gradient. Values: **userSpaceOnUse** (absolute coordinate system) and **objectBoundingBox** (coordinate system relative to the bounding box of the applied element). |
| linearGradient | gradientUnits | **gradientUnits**: coordinate reference system for the gradient. Values: **userSpaceOnUse** (absolute coordinate system) and **objectBoundingBox** (coordinate system relative to the bounding box of the applied element). |
| pattern | patternUnits patternContentUnits | **patternUnits**: coordinate system and scaling for the **<pattern>** element. **patternContentUnits**: coordinate system and scaling for elements within the pattern. Values of **patternUnits** and **patternContentUnits**: **userSpaceOnUse** (absolute coordinate system) and **objectBoundingBox** (coordinate system relative to the bounding box of the applied element). |
| g | opacity clip-path | **opacity**: applies to all child elements within the group. **clip-path**: applies to all child elements within the group. |
| General | transform | Performs 2D transformations (such as translation, rotation, scaling, and skewing) on SVG elements. translate(x, y): translates an element along the x- or y-axis. ‌ rotate(angle, [cx], [cy]): rotates an element. (The optional parameters specify the rotation center.) scale(sx, [sy]): scales an element. (When there is only one parameter, the element is scaled proportionally on the x- or y-axis.) skewX(angle)/skewY(angle): skews an element along the x- or y-axis. ‌ matrix(a, b, c, d, e, f): defines complex transformations through a matrix. |
| General | transform-origin | Defines the transformation reference point. This attribute must be used with the [transform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#transform) attribute. When **transform-origin** is configured, the specified (x, y) offset serves as the center point for affine transformations. |

#### Improved SVG Usability

The default color parsing format for SVG image sources has been updated from #ARGB to the SVG-standard #RGBA. IRI type validation is now strictly enforced. The scope of the **Image** component's [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) and [fillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#fillcolor20) attributes has been adjusted for better compliance.

#### Updated Color Parsing Format

When SVG image sources use hexadecimal color formats, the default parsing has changed from #ARGB to the SVG-standard #RGBA. Affected attributes include **fill**, **stroke**, **stopColor**, and **stop-color**.

The final display of SVG images is influenced by the **Image** component's **'objectFit'** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure [objectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-movingphotoview#objectfit) appropriately based on the actual display requirements.

8-digit hexadecimal color example:

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="180" height="80" fill="#ff000030" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| Parsed as #ARGB. Example: display effect of the rectangle with **fill="#ff000030"** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/eNQMCImgTGe562-U27pRpg/en-us_image_0000002800271244.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=27D60CB0BE3FF5985B7FE061425DC0280014F1E43908C75D59FF7A2AFD03B5CF) | Parsed as #RGBA. Example: display effect of the rectangle with **fill="#ff000030"** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/ARP0PkwjQZaYi0GkSUWhAQ/en-us_image_0000002800111308.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8602E90A9D21FAE4D53E5CD5A787B045A7AFD7A13489644777869A0664D9048) |

7-digit hexadecimal color example:

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="180" height="80" fill="#BB88990" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| Parsed as #ARGB. Display effect of the rectangle with **fill="#BB88990"** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/AbskmhthRWK9cOoL9lwXPA/en-us_image_0000002828551199.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C28275D769E95C3E83CF1BB4055758929EF942857D64D637FAE88541BCB1340) | Renders as default black. Display effect of the rectangle with **fill="#BB88990"** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/IqzqnAPpQD6vrQSlWbFZ1Q/en-us_image_0000002828671135.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=46A2C46E2B8E5B03F9056BC78D67D1EFBA1C84C9A8AC5FB02460554DD4136FC5) |

4-digit hexadecimal color example:

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="180" height="80" fill="#0000" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| Parsed as #ARGB. Display effect of the rectangle with **fill="#8888"** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/hUpv2eFRToe7zpiTsDTaVA/en-us_image_0000002800271246.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=6650405445AF06F7C3D0D14B5DA55E4A9ACDC848E98B313702D55C14AC7D7A6D) | Parsed as #RGBA. Example: display effect of the rectangle with **fill="#0000"** (fully transparent) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/Oi4y4xBqRcq7MPM_D9XEpA/en-us_image_0000002800111310.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=850ED252ABEF36FBE512260147C7E0B6A50510BBD76D437A28A1632E98D36EB0) |

#### Strict IRI Type Validation

URL references for **filter**, **clip-path**, and **mask** now undergo strict type validation to prevent reference mismatches.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

| Before Enhancement | After Enhancement |
| --- | --- |
| Mismatched URL types for **filter**, **clip-path**, and **mask** references caused incorrect display effects. | When URL types for **filter**, **clip-path**, and **mask** references do not match, the corresponding effects are not applied. For example, the mask, clipping path, filter, pattern, and gradient tags have their own IDs. If the filter, clipping path, and mask attributes are bound to the IDs of other types of tags, the corresponding effects do not take effect. The corresponding effects take effect only when the mask attribute is bound to the mask tag ID, the clipping path attribute is bound to the clipping path tag ID, and the filter attribute is bound to the filter tag ID. |

For example, if the URL types do not match, the mask effect does not take effect.

```
<svg width="200" height="100" xmlns="http://www.w3.org/2000/svg">
  <!-- Define a mask. -->
  <defs>
    <clipPath id="myClipPath">
      <circle cx="50" cy="50" r="40"/>
    </clipPath>
    <mask id="myMask">
      <rect x="0" y="0" width="100" height="100" fill="red"/>
    </mask>
  </defs>

  <!-- Use the mask. -->
  <rect x="10" y="10" width="180" height="80" fill="blue" mask="url(#myClipPath)"/>
</svg>
```

#### Updated colorFilter Effect Scope

The **Image** component's [colorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#colorfilter9) attribute now applies to the entire SVG image source instead of only the stroke border.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

| Original Source | Before Enhancement | After Enhancement |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/TidFr_LrSVSKN5FTNkVg4Q/en-us_image_0000002828551201.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE6150489964CD1C5682BE7EE0F8B98955ECB0D31122DECE41FE6C148732DEBD) | **colorFilter** only applies to the stroke border. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/-b7v5ogvTvCDZxlORouoyA/en-us_image_0000002828671137.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BD2B0DB90D25043C5AD07E3359A2428D9952B246482B6A2CFACFABD692B49C3) | **colorFilter** applies to the entire SVG image source. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/9W6vHBJjScaMBMCClsi41w/en-us_image_0000002800271248.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=03451AEEB5612BB77E23CA77ABC68BA5DD0B68AD5C3238AAACD992CB7E8EC597) |

The sample image and sample code are as follows:

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
    <!-- Rectangle -->
    <rect x="10" y="10" width="180" height="80" stroke="gray" stroke-width='16' fill="orange"/>
</svg>
```

```
@Entry
@Component

struct Index {
  @State select: boolean = true
  @State effect:ImageFit = ImageFit.Contain
  build() {
    Row() {
      Column() {
        Image($rawfile('image111.svg'))
          .width(220)
          .height(220)
          .colorFilter(
            [ 0.6, 0,   0,   0, 0,
              0.2, 0.8, 0,   0, 0,
              0.2, 0.2, 1.2, 0, 0,
              0,   0,   0,   1, 0 ]
          )
          .supportSvg2(true)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### Updated fillColor Effect Scope

When the **fill** attribute of an element in the SVG image source is set to **none**, the [fillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#fillcolor20) attribute of the **Image** component will no longer apply color filling to that element.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

| Before Enhancement | After Enhancement |
| --- | --- |
| **fillColor** applied to the element with **fill="none"** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/P1rRUZUnTyKhpLAq9HAX_A/en-us_image_0000002800111312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=207305BE484109667E4A7F242B30246955DCA0D05E9B8BBB2E6A56D4874B05FE) | **fillColor** not applied to the element with **fill="none"** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/PJHsK2LcRKeKMkUgi6AqEQ/en-us_image_0000002828551203.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EB55F42E6FFBC5DFE777E8ED42A55A9B14BE4337C7D8BD302ADFC83F94B77F2) |

The sample image and sample code are as follows:

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <!-- Rectangle -->
  <rect x="10" y="10" width="180" height="80" fill="none"/>
</svg>
```

```
@Entry
@Component

struct Index {
  @State select: boolean = true
  @State effect:ImageFit = ImageFit.Contain
  build() {
    Row() {
      Column() {
        Image($rawfile('image11.svg'))
          .width(220)
          .height(220)
          .fillColor('blue')
          .supportSvg2(true)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### Extended Affine Transformation Capabilities

The [transform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#transform) attribute now supports the following: configurable global pivot points, local rotation centers, matrix transformation modes, invalid value verification, affine transformations in clipping paths, and affine transformations in combined scenarios.

#### Configurable Global Transformation Center

SVG supports the capability of parsing the [transform-origin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-animation) attribute to configure the global pivot point. The following table describes the effect before and after the enhancement.

The final display of SVG images is influenced by the **Image** component's '[objectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#objectfit)' value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

| SVG Scenario | Before Enhancement | After Enhancement |
| --- | --- | --- |
| Basic SVG graphics with the transform functionality and **transform-origin** attribute | The (0,0) coordinate in the upper left corner of the SVG viewport served as the transformation center. | The (x, y) coordinate offset specified by **transform-origin** is used as the transformation center. |
| **transform** attribute configured with the rotate functionality and **transform-origin** Example: 'transform="rotate(30)" transform-origin="150 150"' (global center in the lower right corner) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/hRCNzPreRpyfMa-qEPJCbw/en-us_image_0000002828671139.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=46EBA9C52A5A77107C22A1C766B2F694539A2802089396928BE59CD0A580DC65) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/MBk4cbEjRtqhKFTNschS8w/en-us_image_0000002800271250.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EB809856ADFEADD7F60656FB954E68E78011008C5212372423D1EF5ED0D6268) |
| **transform** attribute configured with the scale functionality and **transform-origin** Example: 'transform="scale(0.77)" transform-origin="150 150"' (global center in the lower right corner) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/g6hz7CUVRJ6RMtR2ewaNLQ/en-us_image_0000002800111314.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C7EBBC56032B56C9C43B73936BE11BC85E9989CBAAD462B2895B61B15876D86) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/kOeTrlyNS7-ageJLRna_ng/en-us_image_0000002828551205.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=509D698F101E26F6AEF66D6808BCF0C91F56FE2D940A06443ADDBC6BE9508E56) |
| **transform** attribute configured with **skewX** and **transform-origin** Example: 'transform="skewX(30)" transform-origin="150 150"' (global center in the lower right corner) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/PbmFibN5RTOo0TFi0-VZnQ/en-us_image_0000002828671141.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E61D7DF4E7F1AEC256751DD5C51C5D22FECF20D14751D5950F865B39364F2B5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/p2erNNCeTGid90P0uGS3Ug/en-us_image_0000002800271252.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C26F1587F68875E5EB775202D1F4FBA8F7A8CEF49350F10FF8FB1FB9E564B1E) |
| **transform** attribute configured with **skewY** and **transform-origin** Example: 'transform="skewY(30)" transform-origin="150 150"' (global center in the lower right corner) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/p5_LEYO4Tnm_y2mgZxJ9dg/en-us_image_0000002800111316.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AE274BCD8C0A9BEF4468DAF8DC890FD97BC775154D0D6E53C1A5AC97F06972B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/5wTcoE5cThSWIEwds5qjZw/en-us_image_0000002828551207.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=E51420E6372B263E9B42C8FB398E069DCA6D95D0FA59980A4EF0D014FB8ED4AB) |
| **transform** attribute configured with the translate functionality and **transform-origin** Example: 'transform="translate(30,30)" transform-origin="150 150"' (global center in the lower right corner) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/x0tvHKJbTK-rYta0WzVIIg/en-us_image_0000002828671143.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3BDE69D9ED53EB6F7C806D06A46927A8CE22C81FEBB9159C5BCFED1D2A5EBE8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/4f0tjemdQ6aCoDnJiEVy1w/en-us_image_0000002800271254.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=3798233237D16E4F66712F7B99096F127BE121A29072AC50B24C77E44EE92BF2) |
| **transform** attribute calling multiple functions in chain mode with the **transform-origin** attribute configured Example: transform='"translate(10,10) rotate(10) scale(0.5) skewX(10)" transform-origin="150 150"' (global center in the lower right corner) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/qwUQEQj2Q7Gs2Xh0up9AEA/en-us_image_0000002800111318.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6199194897FD209002E6F5FCE4D77726D805EF83C2BFBA3B265195A8310F945) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/SvoQkrRnRNqamSw0Lw83zg/en-us_image_0000002828551209.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=554A1478435EACEB8E46C7615A658B7F621BFDC945B7E9F3F1D40289FDD1948C) |

#### Local Center Point for rotate

SVG now supports local center point specification in the **rotate** function, for example, **rotate(30, -10, -10)**, where **-10, -10** defines the local rotation center. The following table compares the rendering effects before and after configuring the local center point for **rotate**.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

| SVG Scenario | Before Enhancement | After Enhancement |
| --- | --- | --- |
| Basic SVG graphic with both local center point (**rotate**) and **transform-origin** configured Example: 'transform="rotate(30, -10, -10)" transform-origin="150 150"' | Rotation uses only the coordinates (x, y) specified by the last two parameters of the **rotate** function as the transformation center. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/4KJGBKMkS9a4wqqKOIEfNA/en-us_image_0000002828671145.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=155C12253F43894627FFCFC71DFD6B3628A33C9C1585B25FD6508F276A88FF00) | Rotation uses the combined offset of the sum of the global **transform-origin** coordinates (x, y) and the local center point coordinates as the transformation center. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/1mavOKYEQzWokgJzWhIGpQ/en-us_image_0000002800271256.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D3544DA05786528B960C66D4C1202AC550AA63E86AB6E081EA07A9BA3B485DA) |

#### Matrix Transformation Support

SVG supports the matrix transformations via the **transform** attribute using the matrix function. This enables complex linear transformations combining translation, rotation, scaling, and skewing operations. In the matrix(a, b, c, d, e, f) function, the parameters are as follows: **a** controls scaling in the X direction, **b** controls skewing in the X direction, **c** controls skewing in the Y direction, **d** controls scaling in the Y direction, **e** controls translation in the X direction, and **f** controls translation in the Y direction.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

| SVG Scenario | Before Enhancement | After Enhancement |
| --- | --- | --- |
| Matrix transformation with **transform-origin** configured Example: 'transform="matrix(0.812,0.278,0.139,0.763,5.000,5.000" transform-origin="150 150"') (global center in the lower right corner) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/hIuhtCIcTGux534Xg-Fpdg/en-us_image_0000002800111320.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC1174A80DBC20616DF9DD52009F437F4DE5C8E4A765B3FAF6BF56565267E047) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/pgbFOr_bRuStVElpKnGq6A/en-us_image_0000002828551211.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=E819DDD554A62F3A9A2DA76F6FF2BD26BF2B4272199055BEC9EA5D92117CFC52) |

#### Invalid Value Verification

SVG now properly handles invalid **transform** attribute values. The following table describes how invalid parameter values or incorrect parameter counts are handled.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

| SVG Scenario | Before Enhancement | After Enhancement |
| --- | --- | --- |
| Invalid transform value, for example, invalid parameter value in the **rotate** function, 'transform="rotate(30deg)"' | The first parameter value (30) is used as the rotation angle. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/uKyo-mY8SYq4E9XPz_s6dQ/en-us_image_0000002828671147.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEB2F1493387EC17481C91FFDECA14B1581E46A86D2DB45BD6501E81DF604080) | No rotation is performed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/Lg8dZB6FSyuEqCrE8jEwpA/en-us_image_0000002800271258.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4D4163931DEF570848FCD61C172F6AEF9A2A6575F6CD5DC3E68309DBAE4175A) |
| Invalid local center point parameters, for example, invalid local center point parameter in the **rotate** function, 'transform="rotate(30,abc,abc)"' | The coordinate (0,0) in the upper left corner of the SVG viewport is used as the transformation center point, and the image is rotated by 30 degrees. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/DE22J_I1ShWjFc89N9Vv5g/en-us_image_0000002800111322.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=E32E6D2BA10511E7CE57D6EDB57A15C9D57E70674A20EADD6BDDDF9C1589C5CC) | No rotation is performed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/araJmGowQXi7mTi15KjzLw/en-us_image_0000002828551213.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=724008B3049E1F5BCF4B62FC40B210A00708E4A97BA0BD0F500D75581630FF67) |
| Incorrect parameter count, for example, incorrect parameter count in the **scale** function, 'transform="scale(0.5, 0.5, 0.5)"' | The first two valid parameters (0.5,0.5) are used as the scale factor along the x-axis and y-axis. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/VKPhTsd_T3yzxZTpPVK77A/en-us_image_0000002828671149.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D1D57526E76B169F52FAE3486C83EFDB75700CF2C6D63523993A02733800CDC) | No transformation is performed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/OllWSyNGRYWvbQKBWed-cQ/en-us_image_0000002800271260.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=B50969D3475A0426C581181B622B13322DC07A8BAD23E0F9636AC7D1AE2EDEA0) |
| Invalid parameter in chained functions, for example, 'transform="rotate(30) skewX(abc) scale (0.5, 0.5)"' | Only valid transformation functions **rotate** and **scale** are applied. The invalid transformation function **skewX** is not applied. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/m4XArRu1RGGLESjvBxMyvw/en-us_image_0000002800111324.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=4458C5850FD110494CABD5968333BF181CC42790BB4AE4720A4B77816225BA74) | No transformations are applied. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/gQQvCmrsSkiCFxN-GsNqOw/en-us_image_0000002828551215.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=B01788153C172FADDB218F9B266193C81EDF86E5885AA13692CD8EC2FE29FAE8) |

#### Affine Transformations in Clipping Paths

Affine transformations are now supported within clipping paths with **clip-path**.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

```
<svg width="300" height="300" xmlns="http://www.w3.org/2000/svg">
  <!-- Define a clipPath with ID "circleClip" using objectBoundingBox units. -->
  <defs>
    <clipPath id="circleClip" clipPathUnits="objectBoundingBox">
      <!-- The circle is centered on the object, with a radius of 0.5, which clips the object into a circle that covers its entire area. -->
      <circle cx="50" cy="50" r="40" transform="translate(50 50)" />
    </clipPath>
  </defs>

  <!-- Apply clipPath to a rectangle. -->
  <rect x="10" y="10" width="250" height="250" fill="blue"
        clip-path="url(#circleClip)" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/sv26426vSMqmaNcIdFwY0w/en-us_image_0000002828671151.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=180EA584819ED50852362E298DDC2847C414A2FFB5EBB17F115DC5C3658ECB18) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/DJe9BWDIQmeJ-Tex8Hq73Q/en-us_image_0000002800271262.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=76A354F8B4C018789FF479295F40BF3A7F1FA8E5CD00F70A050D3AF239491A42) |

#### Affine Transformations in Combined Scenarios

Affine transformations are now supported in complex scenarios involving multiple elements.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

The transform operation is applied within a **<use>** element that references an object in the same **<mask>** element.

```
<svg width="300" height="300" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <mask id="mask1"  width="1" height="1" maskContentUnits="objectBoundingBox">
      <use xlink:href="#rect1" transform="translate(0.6, 0.000000) scale(0.5 0.5)" />
      <rect id="rect1" x="0" y="0" width="0.5" height="0.5" fill="red"  />
    </mask>
  </defs>
  <rect x="0" y="0" width="300" height="100" fill="red"  mask="url(#mask1)" />
  <rect x="0" y="0" width="300" height="100" fill="none"  stroke="black" stroke-width="2" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/FEnwQm04RLeMpCEl2g3K4w/en-us_image_0000002800111326.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=18D47D8C03331995C083BEA9711E0508CD1572F1C91DC0FDE856576ED86C74CB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/PvPH1aggRTWerl-x6aqPIQ/en-us_image_0000002828551217.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FEECB31627085470458ACB536B8F64A1A7A873A0C0BD1E2E5AEC062099EEED1) |

The transform operation is applied within a **<g>** element without scaling.

```
<svg width="300" height="300" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <mask id="mask1"  width="1" height="1" maskContentUnits="objectBoundingBox">
        <g transform="translate(0.6, 0.000000)">
      <rect id="rect1" x="0" y="0" width="0.5" height="0.5"  fill="red"  />
      </g>
    </mask>
  </defs>
  <rect x="0" y="0" width="300" height="100" fill="red"  mask="url(#mask1)" />
  <rect x="0" y="0" width="300" height="100" fill="none"  stroke="black" stroke-width="2" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/1Ba_V3dZT3e1YarAq-DCVg/en-us_image_0000002828671153.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DFD91EC0C0AA20B806AB32382342591323CCF7B32325EF60E232D8E07A260FA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/-WSCtm6WSuOHOgdNZBG68A/en-us_image_0000002800271264.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=997600A2909ED092CD7216977127A6FCBDAF5468C34485C79255FD5B4F9A3B1B) |

#### Extended SVG Parsing Capabilities

[viewBox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#configurable-alignment-and-scaling-rules-for-viewbox) allows customizing alignment and scaling rules, parsing clipping path units, parsing gradient units, parsing mask units and mask content units, parsing pattern units and pattern content units, and parsing filter units and primitive units.

#### Configurable Alignment and Scaling Rules for viewBox

The **viewBox** attribute controls SVG dynamic stretching, with the **preserveAspectRatio** parameter governing content alignment and scaling rules.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

Example with **preserveAspectRatio** set to **"none"**:

```
<svg width="200" height="100" viewBox="0 0 100 100" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="20" r="20" fill="red"/>
  <line x1="0" y1="0" x2="0" y2="500" stroke="black" stroke-width="2" /> <!-- x-axis -->
  <line x1="0" y1="0" x2="500" y2="0" stroke="black" stroke-width="2" /> <!-- y-axis -->
</svg>
```

| Value | Before Enhancement | After Enhancement |
| --- | --- | --- |
| none | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/8t83a1HvQHSBhJWYw-ckjw/en-us_image_0000002800111328.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E84DE4A3FFD053232B1AF8BA5B5ACAD23FBF596CBA16E2319B50BF150886CB7) | Graphic content scaled to completely match view rectangle boundaries ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/8vEOf3YMTASUQX5AWkY_tA/en-us_image_0000002828551219.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=94834EC9347540E33130C83C284BA90D781B9B68B881579DF8468F42B1EE3703) |

Example with **preserveAspectRatio** set to **<align> [<meetOrSlice>]**:

```
<svg width="200" height="100" viewBox="0 0 100 100" preserveAspectRatio="xMinYMin meet" xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="20" r="20" fill="red"/>
  <line x1="0" y1="0" x2="0" y2="500" stroke="black" stroke-width="2" /> <!-- x-axis -->
  <line x1="0" y1="0" x2="500" y2="0" stroke="black" stroke-width="2" /> <!-- y-axis -->
</svg>
```

| Value | Before Enhancement | After Enhancement |
| --- | --- | --- |
| xMinYMin meet | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/F2SsUQdORCOU76ChnK0S9A/en-us_image_0000002828671155.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=66746133AE756DE1D4F2E98F0E893AB93B94C81F7B0338C528458E8B160F2A13) | Uniform scaling based on the minimum aspect ratio The minimum **X** value of the SVG element's **viewBox** is aligned with the minimum **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** is aligned with the minimum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/c88fdY_MRC-r3M46rFR2-A/en-us_image_0000002800271266.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=E98A2A556F58A0DE39AD7B61ED3D46792C26EB41881F8F11A1D0CA022CA1AFC5) |
| xMaxYMin meet | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/KQfAyE4gSJGFOyraIAGQMA/en-us_image_0000002800111330.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=D92F8B3A26874E84E1F430B13E0FBA0370688B8C0C1EC63748D0DE698943701A) | Uniform scaling based on the minimum aspect ratio The minimum **X** value of the SVG element's **viewBox** plus the element width is aligned with the maximum **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** is aligned with the minimum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/OiWOFh27SmC7jyZXcXDNiw/en-us_image_0000002828551221.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD66DE7A126162E591E48CF24F0C72B2B1FAE9AA98A411144E8F9185B1174C20) |
| xMinYMid meet | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/dDca4t3CTv2d7_dCFXnvPQ/en-us_image_0000002828671157.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A9E8785A3906C67284598558B3DDE3FBDAE5CFE4894F729CC1F1A98BC917C88) | Uniform scaling based on the minimum aspect ratio The minimum **X** value of the SVG element's **viewBox** is aligned with the minimum **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/42xy1SsTRgGgkufXKVhtOA/en-us_image_0000002800271268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=057C967073ABD0A532B1A33DE53AD2C83531AB93EBD8BF0C1EF6C11F0A7B93B0) |
| xMaxYMid meet | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/_3mcWTKyTjmtMzE_ZPsBNw/en-us_image_0000002800111332.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC7CF73DF12453830D88059E91412547AAC1DF03E71C561073F11C3F23C65B46) | Uniform scaling based on the minimum aspect ratio The minimum **X** value of the SVG element's **viewBox** plus the element width is aligned with the maximum **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/onq3Eo00SjCL81zU93Ot_w/en-us_image_0000002828551223.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE44F69634505CC9237A7F1FA5F73FF6008E08C55E5242935411DB6EFE0E8BA5) |
| xMinYMax meet | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/12u4igFjRs2n6vckqEcDqw/en-us_image_0000002828671159.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=31BA1ADA3B7BEDC1CD645D44474A705130263F2380B139C8E0217F346D8AB04D) | Uniform scaling based on the minimum aspect ratio The minimum **X** value of the SVG element's **viewBox** is aligned with the minimum **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** plus the element height is aligned with the maximum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/Q4RwU8B2RvG8vYnmlx6bvQ/en-us_image_0000002800271270.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5C115701E0393193E1082BD8239709CC0421B9D8E81C676D7A886F36558DEEC) |
| xMaxYMax meet | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/OTfwNXtATF2sTc2NZPdg4w/en-us_image_0000002800111334.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF29A33B849DE708B64E50C313A2AAFE6A590DA7813EDD2A233D5D97ED6CBE3A) | Uniform scaling based on the minimum aspect ratio The minimum **X** value of the SVG element's **viewBox** plus the element width is aligned with the maximum **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** plus the element height is aligned with the maximum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/Wjra3AgvRQyKkx0IcRVQSA/en-us_image_0000002828551225.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CDC0FE4A6D235307DCFA176BD1A31AAE0EDC774C7765BADDA76D536D4C5584B) |
| xMinYMin slice | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/W4Lcpe00QdWv-F4buRbyhg/en-us_image_0000002828671161.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=406978A78823F54B92160CD62B3E6F9853FCCBC07AA160842EB58B4BC0DE4C47) | Uniform scaling based on the maximum aspect ratio The minimum **X** value of the SVG element's **viewBox** is aligned with the minimum **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** is aligned with the minimum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/q8TQ0Z47QfCnhdjzPYk9Pw/en-us_image_0000002800271272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=7886D73F875967F7F6B1DA9C7C059EAABD3465B4255C3201B93802C8ABB80181) |
| xMidYMin slice | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/sokg2IeEStmZ7VGLWa30rw/en-us_image_0000002800111336.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=C53BD02AE74659CD90EF97EA761B48C81516A1559899ABEF8659621BBFCE4074) | Uniform scaling based on the maximum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** is aligned with the minimum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/GMmK93HXSrqQVKBJq6gJtA/en-us_image_0000002828551227.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4322553AB60D69C5D3152F5BCCCECA7D9F2A239774880813937CBF8C8A245E1) |
| xMaxYMin slice | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/T2BWn1s3S3KzPDdmO3zdeQ/en-us_image_0000002828671163.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=00F070FCCE43AC5BE83980367C439DC8C659698F299B00460372F02E2B7EFF4C) | Uniform scaling based on the maximum aspect ratio The minimum **X** value of the SVG element's **viewBox** plus the element width is aligned with the maximum **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** is aligned with the minimum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/kAgVeBHZR9iGTXCFCmqR7A/en-us_image_0000002800271274.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=538AF10D368666098DEFC64CBBD2DE944D09F950755071A2D1608E01BB5C3A66) |
| xMinYMid slice | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/WixzUERlQambRZVnxEwE1A/en-us_image_0000002800111338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC1AF98702A2C708C8464E6CE8B822142DB304ABE36DC06517C32223CB2360AF) | Uniform scaling based on the maximum aspect ratio The minimum **X** value of the SVG element's **viewBox** is aligned with the minimum **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/FLT140p3SzqPdfh5o5WyWw/en-us_image_0000002828551229.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=942357E8963CDC346FAFD14C1D31C7C4AA9D2D8E2B2353D0FA5D27B561FB8FA8) |
| xMidYMid slice | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/K1JkYOlxRnWAjKfmc5H2Tg/en-us_image_0000002828671165.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FCB1FB319FAA20B8D0A383415D9947B900D264AD3D846524CFC50B89D49045F) | Uniform scaling based on the maximum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/-VfBfakrScCY-QJ9z0f2EQ/en-us_image_0000002800271276.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B36B415F88A8F7770F3455305834051E7489C0EB62E85A0DB21CEAE6573879D) |
| xMaxYMid slice | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/W-Y-i58qRIWurwc-lktKbg/en-us_image_0000002800111338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFEAD10CA678B6EE243343100DAEA830F08E1ABD56311FBCEDD439750184E000) | Uniform scaling based on the maximum aspect ratio The minimum **X** value of the SVG element's **viewBox** plus the element width is aligned with the maximum **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/e1yFN7vRQROjsVDTzFCOdA/en-us_image_0000002800111340.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C1B8D4F9E1126BB6CF4E24D519FD7DCD36630AAC52EFEC05CE97A90931DD9B2) |
| xMinYMax slice | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/jBOFxSKTQiu3-ZAkpLCT5w/en-us_image_0000002828551231.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=00EBDF1C0F2ADA38DFD46BC5469B45C37E4A175506D63D6DCA73BB042526C78D) | Uniform scaling based on the maximum aspect ratio The minimum **X** value of the SVG element's **viewBox** is aligned with the minimum **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** plus the element height is aligned with the maximum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/TFOlAssrRLu7nKbdcYn3PA/en-us_image_0000002828671167.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=C42760F9B9AFD29DE01A842B94A7BCB9082DC4C134FCCF599B6B148B737895D9) |
| xMidYMax slice | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/4nNroc4yQzGCT-V55iiNiw/en-us_image_0000002800271278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DBCFE82489E9DBE639F58D10A9F04C55AE5DAA7F50BE6BDF8A55FD5E21D861D) | Uniform scaling based on the maximum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** plus the element height is aligned with the maximum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/40d7SCD5SXOBBvuYz5vmTw/en-us_image_0000002800111342.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FCDAF780B93C59D3947A8FF7F9809BE98C97F6E5ED4AB744CF5691B1581948E) |
| xMaxYMax slice | Uniform scaling based on the minimum aspect ratio The midpoint **X** value of the SVG element's **viewBox** is aligned with the midpoint **X** value of the viewport. The midpoint **Y** value of the SVG element's **viewBox** is aligned with the midpoint **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/IWPMOWR0QyqUtJfAT7-Nzg/en-us_image_0000002828551233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=786CA78B3EAB94767F53DDF42556D8D57E0897FE9F6B5079181B78CB6DA66596) | Uniform scaling based on the maximum aspect ratio The minimum **X** value of the SVG element's **viewBox** plus the element width is aligned with the maximum **X** value of the viewport. The minimum **Y** value of the SVG element's **viewBox** plus the element height is aligned with the maximum **Y** value of the viewport. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/xllcBewRRIiufsSQ-nSuFA/en-us_image_0000002828671169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABF6D8BA9930FF8A0BD58E4CC7728E47F9D5F313D4FDDE9178A6218FBFCF1EE6) |

#### Clipping Path Unit Parsing

Parsing [clipPathUnits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) is supported. Processing is added for the scenario where **clipPathUnits** is set to **objectBoundingBox** (coordinate system relative to the bounding box of the applied element).

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

In the example below, when the clipping path unit is set to **objectBoundingBox**, the rectangular clipping path is positioned relative to the upper left corner of the element to which it is applied. The x and y coordinates are interpreted as fractions of the element's bounding box width and height, respectively. Similarly, the width and height values are multiplied by the bounding box width and height to determine the actual clipping size.

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="clip1" clipPathUnits="objectBoundingBox">
      <rect x="0.2" y="0.2" width="0.7" height="0.6" />
    </clipPath>
  </defs>
  <rect x="10" y="10" width="100" height="100" fill="blue" clip-path="url(#clip1)" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/_1qszqXoT4C0pj5ADqtNKA/en-us_image_0000002800271280.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=000213FB0A7F9B6B4F6A6F6DE5BA2C64E62D1AAA14D86B71EA1F4B331889D71A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/bGDn0LGJTiixz9-VaTrf9g/en-us_image_0000002800111344.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=0015A145E6F5A429CB682D9E179B704D7D6E1DEFE60485825EEE60D9AA7E5939) |

#### Gradient Unit Parsing

Parsing [gradientUnits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) is supported. Processing is added for the scenario where **gradientUnits** is set to **objectBoundingBox** (coordinate system relative to the bounding box of the applied element).

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

This example illustrates a linear gradient defined with absolute coordinates from (10, 10) to (180, 180) within a rectangle.

```
 <svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad1" x1="10" y1="10" x2="180" y2="180"  gradientUnits="userSpaceOnUse">
      <stop offset="0%" style="stop-color:rgb(255,0,0);stop-opacity:1" />
      <stop offset="100%" style="stop-color:rgb(0,0,255);stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect x="10" y="10" width="180" height="180" fill="url(#grad1)" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/H3aNOrNFT2-JBWhVDW5RHQ/en-us_image_0000002828551235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0E80037FB2C5AEC63809576045697FB9EFC95AE2986C8283D09F53ED881B7F9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/0wHogpT1TRiWIrgqZsBvTg/en-us_image_0000002828671171.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=B52296F17D29752B6D983FF5A3D7120A07EE8E1FC08F81087B2553F9A674FDC8) |

This example illustrates a radial gradient originating from the absolute coordinate center (100, 90) with a radius of 90.

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
     <radialGradient id="grad2" cx="100" cy="100" r="90" gradientUnits="userSpaceOnUse">
      <stop offset="0%" style="stop-color:rgb(255,0,0);stop-opacity:1" />
      <stop offset="100%" style="stop-color:rgb(0,0,255);stop-opacity:1" />
    </radialGradient>
  </defs>
  <circle cx="100" cy="100" r="90" fill="url(#grad2)" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/kiLjjH_MTrSNraBAkad6aA/en-us_image_0000002800271282.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DA140AA87E89FB0ED8CC808CE49D9702B445D17F8F6BA80FDFF35E9C42C9734) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/kvzf10hBTU2gvknd70KAvQ/en-us_image_0000002800111346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B4092F46E5342694C088049035EF9C198030B59110D84B007E31624A87EB182) |

#### Mask Unit and Mask Content Unit Parsing

Parsing [maskUnits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) and [maskContentUnits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) is supported. Processing is added for the scenario where **maskContentUnits** and **maskUnits** are set to **objectBoundingBox** (coordinate system relative to the bounding box of the applied element).

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

This example demonstrates a five-pointed star mask defined within absolute coordinates from (10, 10) to (200, 200). The mask content is positioned relative to the upper left corner of the target rectangle, with horizontal dimensions multiplied by the graphic's bounding box width and vertical dimensions multiplied by the bounding box height.

```
<svg width="220" height="220" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <mask id="mask1" maskUnits="userSpaceOnUse" x="10" y="10" width="200" height="200" clip-rule="evenodd" maskContentUnits="objectBoundingBox">
        <path d="M 0.5,0.05 L 0.2,0.99 L 0.95,0.39 L 0.05,0.39 L 0.8,0.99 Z" fill="blue" fill-rule="nonzero"/>
    </mask>
  </defs>
  <rect x="10" y="10" width="200" height="200" fill="red" mask="url(#mask1)" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/cDSNZCafQnyVtHZPjudH8A/en-us_image_0000002828551237.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E71CAA5227FF5EFD8EDCE262FD3921F3431139372FC7F0244611AC35E569FEF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/_4c1YdgnRbKBDfKI5ylRLA/en-us_image_0000002828671173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF5FBB2B94B307FABE266E44BD16EE002F8CC92D9ECDC2DEBCAE99D41FADF41A) |

#### Pattern Unit and Pattern Content Unit Parsing

Parsing [patternUnits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) and [patternContentUnits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) is supported. Processing is added for the scenario where **patternUnits** and **patternContentUnits** are set to **objectBoundingBox** (coordinate system relative to the bounding box of the applied element).

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

In this example, the source pattern's position and size are defined in absolute coordinates, while the pattern content's position and size are relative to the pattern itself. The horizontal coordinates are multiplied by the bounding box width, and the vertical coordinates are multiplied by the bounding box height.

```
<svg width="220" height="220" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <pattern id="pattern1" patternUnits="userSpaceOnUse" x="10" y="10" width="100" height="100" patternContentUnits="objectBoundingBox" >
      <rect x="0" y="0" width="0.25" height="0.25" fill="red" opacity="0.5" />
      <rect x="0.25" y="0.25" width="0.25" height="0.25" fill="blue" opacity="0.5" />
    </pattern>
  </defs>
  <rect x="10" y="10" width="200" height="200"  stroke="red" stroke-width="2" fill="url(#pattern1)"/>
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/RuKO7mmMSeCdnrnZ4LGfUQ/en-us_image_0000002800271284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=B07E546473A7640070ACA8C23AAB1613F619A5CCD1810BE54A8458F6E2BDBD1B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/_aTelVu9SeSpyqFV4lYd2A/en-us_image_0000002800111348.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=72DE9F47C09AFCB5D8426AD354B290C19A0427A80213C10D0ADE040ADB75AD4C) |

#### Filter Unit and Primitive Unit Parsing

Parsing [filterUnits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) and [primitiveUnits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) is supported. Processing is added for the scenario where **filterUnits** and **primitiveUnits** are set to **objectBoundingBox** (coordinate system relative to the bounding box of the applied element). Currently, the following primitives are supported: **feFlood**, **feOffset**, **feGaussianBlur**, **feBlood**, **feColorMatrix**, and **feComposite**.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

Image source example: When the primitive value is **objectBoundingBox**, the standard deviation value (**stdDeviation**) of the X and Y axes of **feGaussianBlur** must be multiplied by the width and height of the bounding box of the filter graph. The x- and y- coordinates of filter primitive subregions are multiplied by the bounding box width and height relative to the upper left corner of the graphic, while the width and height parameters of filter primitive subregions are multiplied by the bounding box width and height respectively.

```
 <svg width="400" height="400" xmlns="http://www.w3.org/2000/svg"> 
 <defs>
   <filter id="blend" primitiveUnits="objectBoundingBox">
     <feGaussianBlur in="SourceGraphic" stdDeviation="0.1, 0.1" x="25%" y="25%" width="50%" height="50%" />
   </filter>
 </defs>
 
 <g fill="none" stroke="blue" stroke-width="4">
    <rect width="200" height="200" fill="none"/>
    <line x2="200" y2="200"  stroke="blue" stroke-width="4" />
    <line x1="200" y2="200"  stroke="blue" stroke-width="4"/>
 </g>
 <circle fill="green" filter="url(#blend)" cx="100" cy="100" r="90"/>
 </svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/FNSwTG5mSs-TIrA4SJ4iZA/en-us_image_0000002828551239.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=F28B0B48C0B566A969BC64A8B5FA5B9C6F900E130A019530A85180D11FB88BF4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/DEU3peLuQtKslF-72DJUWg/en-us_image_0000002828671175.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=85AAF244B27D0319D57840A2F12653AAE534BADF027F1EE67F4F4CDCD2E70CFA) |

#### Enhanced Display Effects

The opacity attribute of the **<g>** (group) element takes effect for all nested child elements in the group. In addition, the following features are enhanced: processing for the **clip-path** rule in **<g>** tags, tiling effects and offset value processing for pattern elements, and translation and scaling effects for linear and radial gradients. The default behavior for abnormal mask and filter parameters is updated.

#### Group Element Opacity

The **opacity** attribute applied to a **<g>** (group) element now affects all nested child elements within the group hierarchy.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

The example source image contains two layers of nested group elements, with the semicircle created by the clipping path rendered at 40% opacity (0.4).

```
<svg  width="200" height="200" viewBox = "0 0 200 200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="myClip" clipPathUnits="userSpaceOnUse">
      <rect x="25" y="0" width="60" height="60" />
    </clipPath>
  </defs>
  <g opacity="0.4" clip-path="url(#myClip)"  fill="red"  > 
    <g >
    <circle cx="25" cy="25" r="25"  />
    </g>
  </g>
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/fv9sI-lnTieqfw66zS6c7A/en-us_image_0000002800271286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACC2E7CD75F7FB7A76D688F4DC1CDB62B35B4A72D35E153D95BB5506B915BC42) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/02oieKVrQBetgGix4UEyxQ/en-us_image_0000002800111350.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5B408324938A3E656E6C1C5CA7C2C253E111A536B91C3ECAAA0875E4A05B43B) |

#### Clipping Path Rule Processing in Group Elements

The processing of **clip-path** clipping rules within **<g>** elements has been enhanced.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

The image source clipping path in the example is referenced in the **g** tag. The default clipping path rule is **nonzero**, and the filling rule in the path tag is **evenodd**. The filling rule of the left image is **evenodd**, and the filling rule of the right image is the default rule of the clipping path, that is, **nonzero**.

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <!-- Define the clipping path of the five-pointed star.- -->
  <defs>
    <clipPath id="heartClipPath" >
   <path d="M 100,10 L 40,198 L 190,78 L 10,78 L 160,198 Z" fill-rule="evenodd" /> 
    </clipPath>
  </defs>

  <!-- Apply the clipping path to the rectangle. -->
  <g opacity="0.4" clip-path="url(#heartClipPath)" >
  <rect x="0" y="0" width="200" height="200" fill="red"  />
  </g>
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/FFEEaPpLSTmgBStpT8gVIQ/en-us_image_0000002828551241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E59603DF67A2BAA0710BC9A59DBB67D04E814E23866C65E75DB178CA224C469) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/tpJ_mdscTYiUipTCghUJXw/en-us_image_0000002828671177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=C473846236BD20E5FCF3FC24F943E91325C59F6070AC24EAC4C4D1400A32CF2F) |

#### Pattern Tiling Enhancement

[pattern](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) supports repeated tiling.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

Example:

```
  <svg width="210" height="210" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <pattern id="pattern1"  x="0" y="0" width="0.5" height="0.5"  >
      <rect x="0" y="0" width="50" height="50" fill="red" />
      <rect x="50" y="50" width="50" height="50" fill="blue" />
    </pattern>
  </defs>
  <rect x="10" y="10" width="200" height="200" fill="url(#pattern1)" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| No tiling ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/j13Woq_1Q5SQKs_cb7P0uA/en-us_image_0000002800271288.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=899A6DEE1A4103252115DDE071B00877FB1930D352E6F6106623C9801B6D81C3) | Proper tiling ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/lSQHhDwZRr-ECD-hnXGv8A/en-us_image_0000002800111352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=63A4E34BCB954FAC3C46D2345CEE620F9FB359606AA7538E2A156A3ABCC77819) |

#### Pattern Offset Handling

When pattern **x** and **y** parameters are non-zero, the entire pattern is now displayed instead of only the translated portion.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

```
<svg width="40" height="40" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <rect width="40" height="40" fill="url(#pattern0_0_37)"/>
  <defs>
    <pattern id="pattern0_0_37" patternContentUnits="objectBoundingBox" x="0.5" width="1" height="1">
      <use xlink:href="#image0_0_37" transform="scale(0.00833333)"/>
    </pattern>
    <image id="image0_0_37" width="120" height="120" xlink:href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAHgAAAB4CAYAAAA5ZDbSAAAACXBIWXMAACE4AAAhOAFFljFgAAABZWlDQ1BEaXNwbGF5IFAzAAB4nHWQvUvDUBTFT6tS0DqIDh0cMolD1NIKdnFoKxRFMFQFq1OafgltfCQpUnETVyn4H1jBWXCwiFRwcXAQRAcR3Zw6KbhoeN6XVNoi3sfl/Ticc7lcwBtQGSv2AijplpFMxKS11Lrke4OHnlOqZrKooiwK/v276/PR9d5PiFlNu3YQ2U9cl84ul3aeAlN//V3Vn8maGv3f1EGNGRbgkYmVbYsJ3iUeMWgp4qrgvMvHgtMunzuelWSc+JZY0gpqhrhJLKc79HwHl4plrbWD2N6f1VeXxRzqUcxhEyYYilBRgQQF4X/8044/ji1yV2BQLo8CLMpESRETssTz0KFhEjJxCEHqkLhz634PrfvJbW3vFZhtcM4v2tpCAzidoZPV29p4BBgaAG7qTDVUR+qh9uZywPsJMJgChu8os2HmwiF3e38M6Hvh/GMM8B0CdpXzryPO7RqFn4Er/QfBIQM2AAAHoklEQVR4Ae2dT2wUVRjAv5kFW5RkV1uFxNhuYmIbTbrQgx7AlR7kYihcPGhsXALcbMQEgocm0AQPhoMkcqvETXowkQu2t3oobOGgB2B7oiZqiyER0pLdBKRN2B3fN8uQZXb+bLfzZt/7+v0S2jLbbZv9zfvee99731sDAkjN5lKPE5CzADIGQBos8a9GGph2sGh/NOzPt4STIlTgyupQftHvCYbXxc7ZXNpKwI9C6D5glMcyIG9WYNxLtOm+0DGX+7Jqwk2Wqw+GJaKscNZRyB13P/ac4M653GmownnRrFPA6EZKNMrvXkCHdTwL0dhyUS4w+mPAV2vZ/Pnal1DrczEsc8slQ8mowm7sk+0QXU3AaZZLipQ9SBYY9ojZhL+BIce2KrxsQoJHy1TBHIZpWbALGJKIbjdjio8ZYEgiMpBpsy79yFDDQsEMaVBwGhiqcAumDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmzhYgRG9nN2S2vwE9Hd2Q2vKifW1pbRmWVpehUFqAzYj2glHkF69/CCM79tqCg5j89xpM3r+2qWQbHVexeFBPxnoPCrn7n7XWZimUbsOxPy7aLZs6WgrGlnrp7VEY2N4DG+Hs0mXx7xegjHYhGuXODJwKDcfNMNZ7yP7sJxl/D0aH4sM7MP3gBkwt3wTdSGw5vOsMaEKUch2yqX77c6Hc2C8vra7AiZ6PxMCtBz5+9T27ny8/+Q/mH/0DuqDVNGnirSORynXAlpxN9jdcL5Rv2/21A/7uib6j8LPoHmT8HTLQRjC2Hqe1yWCi74jnda/wPdw9GHkkkYU2gnHELBOUNbJjT8N1bMUlEZa9vh8HeqqjheBm5rhR/R4vpldueF7HUbzsG2+jaCF4uGs3xAF2ARmPqReOov1oZR4eJ1oIfl9i3+smm+xruDZX9s98OZk0VVFeML6AcbaQgZcaW7BXH1yPX2hXAeUFD4jFgzhJbm28mcJSmjg+UDVM83Khi1SiNVGqTplYcEQkuQUz7YAFE4cFE4cFE4cFE0d5weUnj4FpHeUFh2WRomb+UWPeuZk5bjnmv7NZlBeMWaQ4JXtlrXo7uwKfg39f0IJEO9GiD56r21Uhm6LHdhyv/HQ9uGasKloIvhrTC1jbIN/4uz5IBq9mTS/fAFXRQvD0Sjy7GQs+kSJse26hrO5Gei0E+7WsqJm8f73hGm4ACBpkYbWEyhvotZkHT967DjLxu4m89mnVc/aO2hvntRGM+6JkjqaxysGLA12Dvs9RvfUi2ghGud9IKjNBSV4RIpvq8w3P+BzVWy+iVary+7szMC9hvunXesd6Dnlex5tt//y3WhSvaZeLPrpwMdJQbZeUerRebLl+G+0xkuhSmaidYEwlnvzzJ4gClHTyL++fhWUyXuANgZFEF7RcTZq8d23DZZ8oF8OsVzQIKpOZeqBuUsMLbZcLsd/cyNwYW6533rlb+WqF9aD1evCFFkMlLgxM+aQXL4VUDg6/4j9tUhGtBRdbrNP1G4njokLY7siRnXthVOFKBjdaC251s7nX5nYEB3B9v5+EYwvB53ece/NTabXKUaO14JHX9kArYLF30M2Bg7gw0diSF949Z9cJY0JEVbQ6wqEeDKcT/UehFTrNrbBjazJ0lQpb9IW7v9pHOeCig9dNUasr3mvfNLUzuVZAJbQ7Zcep5ouibNOZKjWbtECROMIOCs12ClOM8GUvjjSLNoKjFOtmvQek6SRaecEyxbrBefXZO5ebFo3JkLGeg4Fnh7RbtLKC4xTrhpJo5QS3U6yb9UpBwbhBIKggPG7RyghWSayb9Upx0p1hoqPIqYfRdsH4YmBm6DPxYqh8mAmyXtHDXYMiKfJJ6J4uPBhVFm0T3MxdrirrEd3M8YsyD0WNXTCeuTEqwrCOYt00KzpMMi5Z9ovMmYw9Z7EJxnQeboHJxngkUlw0IxozbzOZU77d0LGFH6QMvKTnop27d2bga5JyEeeQUsxN+22zraU9ZwJ/hgykCsa79rfBcbJi3Tii/bb7YF477mpJaYLtwzrfGVV+ZCwDXGnC0bMblHsh5v1c0gSH5WqpgwPJjEdVol92rPhITvmpFMHOEtpmZ2Rnc8cTY2p0WtLbBUh5z4ZscnP0uWFg2csJjy2+OOJ2ui58e4ApieWnUgSHVcRvFvy6KBxsxQWfskMcFkwcKYLjnuupigqvgxTB8w/1eV8hmahwdocUwTgVoP6WcWGoUj8sdbEBR5EHunZvumzW0tqK3XpVCNFav/soEw6PoonDgonDgonDgonDgonDgonDgonDgonDgonDgonDgonDgonDgonDgomDgheBocoit2DimGBwCyaLcGsaFiwBQxMLiqZlwC1gSGJU4Za5VoE8MFS5YsJQviRi9RVgSGEYkF8dytdG0UYFDlsAJWBIYLuswDh+bQtG04lq7QKjP6LvHUen+PWzefDjofx5gyVrjyUcrgmXzv8N9zdsm80dr5hwWjyQAkYbMCwbLrmI4fXNnbO5dNWEM+LBz4FRHgMHyWIc5YTl5x4LeiKKFp/2WSbsEj8kY1mQfvpQGph2sIgfjFr2cdGqQHEbQL6EMyEf/ge9rhOytvtnwQAAAABJRU5ErkJggg=="/>
  </defs>
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/UP3KaCJpQraq5pZ_LEacdA/en-us_image_0000002828551243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=975F324AE3A074965D2503A23666CBB77B26A3A0DC7C240ACCF313073077BBED) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/UkitugMARB-xKg4fG3zzjw/en-us_image_0000002828671179.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=10FAAEBF04522C39969BE6EBCAEE0D880B22B304BB079497C4C804AB54C574D8) |

#### Linear Gradient

[linearGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) supports translation and scaling.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

```
<svg xmlns="http://www.w3.org/2000/svg" version="1.1">
    <defs>
        <linearGradient id="grad1" x1="50%" y1="0%" x2="0%" y2="50%">
            <stop offset="0%" style="stop-color:rgb(255,255,0);stop-opacity:1" />
            <stop offset="100%" style="stop-color:rgb(255,0,0);stop-opacity:1" />
        </linearGradient>
    </defs>
    <rect x="115" y="15" width="170" height="110" fill="url(#grad1)" />
    <line x1="200" y1="15" x2="115" y2="70" stroke="black" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/p1uq1zHZSGWODhfHy_6hTg/en-us_image_0000002800271290.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=013BAE1502988199C0BA3A6CD9DCE3CFEF39248D714B1B0675340421CD08CEAB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/xZ4RIhSST--H7RTZSl3_ow/en-us_image_0000002800111354.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD9AAD8272D3A4734A40953328F419273C480FE4640AEFD81A35DCBEE7A0BA64) |

#### Radial Gradient

[radialGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) supports translation and scaling.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

```
<svg xmlns="http://www.w3.org/2000/svg" version="1.1">
    <defs>
        <radialGradient id="grad1" cx = "50%" cy="50%" r= "50%" fx="40%" fy="40%"  >
            <stop offset="0%" style="stop-color:rgb(255,255,255);
      stop-opacity:0" />
            <stop offset="100%" style="stop-color:rgb(0,0,255);stop-opacity:1" />
        </radialGradient>
    </defs>
    <rect x="10" y="10" width="100" height="80" fill="url(#grad1)" />
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/6Hn1cvHJRhWGz6_frD2V8w/en-us_image_0000002828551245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E618C8E207EC0D994CB194427C5E4857B20E3648460DE02BC8741EAC36200F8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/7GxPs2IRTQSKdRfeGVHpaw/en-us_image_0000002828671181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=34EFE471FA7788D996B89681FCA1D62330D1341084A1E6F92FA7985D0FBDC65E) |

#### Default Mask Behavior for Invalid Parameters

The **x**, **y**, **width**, and **height** parameters of [mask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) can be numbers, percentages, and decimals. When the parameters are assigned with incorrect types, the default value **{-10%, -10%, 120%, 120%}** is used instead of **0**.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <mask id="mask1" x="0%" y="0%" width="100" height="100" maskUnits="userSpaceOnUse" maskContentUnits="userSpaceOnUse">
      <circle cx="50" cy="50" r="50" fill="red" />
    </mask>
  </defs>
  <rect x="0" y="0" width="200" height="200" fill="blue" mask="url(#mask1)"/>
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/OJe0tZUYR5qdKAzNayPWJA/en-us_image_0000002800271292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=03CFBD96AFB03BD471925A1B94196B9A9B6F24597E32D1E5C1DCB09C164ADEF8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/e-TB30OhRJSPoQydHTxe_Q/en-us_image_0000002800111356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=C97E21D58992070FEA5654D2CD9B671CEA208A5F88DB8B0F87C74A83CD3A64DF) |

#### Default Filter Behavior for Invalid Parameters

The **x**, **y**, **width**, and **height** parameters of [filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#impact-of-enhanced-svg-tag-parsing-on-elements-and-attributes) can be numbers, percentages, and decimals. When the parameters are assigned with incorrect types, the default value **{-10%, -10%, 120%, 120%}** is used instead of **0**.

The final display of SVG images is influenced by the **Image** component's **objectFit** value. All examples in this document use **'objectFit(ImageFit.Contain)'** to ensure complete and correct rendering. Configure **objectFit** appropriately based on actual display requirements.

```
<svg viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg" width="300" height="300">
  <defs>
    <filter id="blurMe" x="0%" y="0%" width="100%" height="100%">
      <feColorMatrix in="SourceGraphic" type = "hueRotate" values="180"/>
    </filter>
  </defs>
  <circle cx="60" cy="60" r="50" fill="blue" filter="url(#blurMe)"/>
</svg>
```

| Before Enhancement | After Enhancement |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/JgmUd1GjRsaO441U79Phmg/en-us_image_0000002828551247.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BBDA3CDFFCD25FB82BAB841998A75B9372DBEE8C65281947413799558287E87) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/OxVTovMEQLetGQKNy1SLbg/en-us_image_0000002828671183.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=5662CEE5ACB5027941FA27E3D698FF39CE70F75C5ADE72D764D050B012ABF591) |

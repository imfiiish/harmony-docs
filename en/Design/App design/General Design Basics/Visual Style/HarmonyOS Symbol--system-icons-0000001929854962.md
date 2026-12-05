---
title: "HarmonyOS Symbol"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-icons-0000001929854962
fileName: system-icons-0000001929854962
lang: en
section: "Design > App design > General Design Basics > Visual Style"
updated: "2026-11-17 09:16:14"
---
# HarmonyOS Symbol

#### HarmonyOS Symbol

HarmonyOS symbol system represents an important evolution of HarmonyOS icon design. It uses simplified graphics and intuitive semantic expressions, which are easy to identify and incorporate more young design concepts, making the overall visual style more young and fashionable. In addition, HarmonyOS symbols have font attributes, which enable symbols to seamlessly interconnect with system fonts, ensuring the typesetting consistency between text and icons. In addition, symbols can perform intelligent adaptation based on the text thickness, ensuring that icons can flexibly adapt to different text thicknesses and maintaining visual coherence and consistency.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/QSffV5zhSIGMS2VjAXZRFA/en-us_image_0000001957013613.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA8AF0F08C2AEC80336890F20AEF539E84A0EF9B43BDE85A155F1C6661353525)

#### Font Attributes

HarmonyOS symbols have font attributes and can be well aligned with the font baseline when mixed with text. In addition, they allow developers to select an appropriate icon thickness based on specific design requirements to ensure style consistency and visual coordination in different application scenarios.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/hz8nDcl_Qk-ExlgPZa77Rw/en-us_image_0000001957093793.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=F94E3461105FB2DC7B403004132ABF8C457B264059A3D595BE59BB812E6CA666)

#### Color Rendering

HarmonyOS symbols adopt a flexible layered structure to ensure visual consistency in different scenarios. The color and opacity of each layer of an icon can be set independently, providing an advanced personalized customization capability to implement personalized UI design.

**Rendering policy: monochrome (SINGLE)**

A specified color takes effect. If multiple colors are entered, only the first color takes effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/ewdfBcMzSUWPUVKn78oPGg/en-us_image_0000001930014342.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=284725CC7B36D0FEA8C7E47089C63A95C96191029BDAB6C6CFEB0A684979BA27)

**Rendering policy: palette (MULTIPLE_OPACITY)**

The default color is black, and one color can be set. If multiple colors are set, only the first color takes effect. Opacity is related to the layer, with the first layer at 100%, and the second layer at 50%.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/3lFXbxEiS26AxFcyNwW0Ww/en-us_image_0000001929854966.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=41D4C39EE93D7A660F19D95A2778A91B99B5DB3244632355FFE98AB38DE0E114)

**Rendering policy: multicolor (MULTIPLE_COLOR)**

Two specified colors take effect. If only one color is set, it updates the color of the first layer, leaving other colors at their default values. The sequence of color settings matches the layering order of the symbol; any colors beyond the number of symbol layers will not take effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/YPg7E-OKRxKt139vW1PewA/en-us_image_0000001957013617.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E335E8408A9ABCEA534A12D8F83CDDC2E9380DB90C3FD67A6C35C2D41BD75D3)

#### Symbol Effect Strategy

In addition to the conventional static icon functions, HarmonyOS symbols integrate seven animation effects. You can integrate these animations with common user-triggered events, such as tap, long press, input, and data transmission, enabling the HarmonyOS Symbol to become a highly interactive component. The responsiveness of animations provides intuitive feedback for users, and effectively enhances interaction experience.

HarmonyOS Symbol provides nine animation strategies: Appear, Disappear, Bounce, Scale, Replace, Fast Replace, Pulse, Variable Color, and Disable. No animation strategy is applied by default.

|  |
| --- |
| Disappear |
|  |
| Appear |
|  |
| Replace |
|  |
| Fast Replace |
|  |
| Disable |
|  |
| Variable Color |
|  |
| Bounce |
|  |
| Scale |
|  |
| Pulse |
|  |

#### How to Use

HarmonyOS symbols are a built-in icon resource library. You can use the **Symbol** component to efficiently index and use the corresponding icon based on the resource name of the icon. HarmonyOS symbols allow developers to easily reference icon resources by icon name, simplifying the development process. In addition, it can be ensured that an application program is visually consistent with a design style of the system, thereby improving the UI professionalism and accuracy.

#### Icon Query

During module development, you can obtain the corresponding icon from the resource framework through index by the resource name of an icon. For example, if you want to use the plus icon, you need to find the icon on the symbol website and mark its **Symbol name ID** as **plus**. On the symbol website, you can easily view the resource name of symbol icons.

Icons are named based on their shapes. For details about the icon names, see [HarmonyOS Symbol Library](https://developer.huawei.com/consumer/en/design/harmonyos-symbol/).

#### Attribute Labeling

Symbol icons support attributes that are consistent with the font style, including but not limited to the font size and font weight. In addition, they support customized color rendering policies and animation policies to implement richer static and dynamic visual effects.

**SymbolGlyph**

The **SymbolGlyph** component is applicable to the display of independent icons. You can set the font size and weight for icons. In addition, the **SymbolGlyph** component supports customized color rendering policies, allowing you to adjust the icon color based on the application theme or user preferences. The component also supports an animation strategy, enabling icons to present dynamic and engaging animations in response to user interaction.

By default, the size of a symbol icon is the same as the font size. For example, if the font size is set to 24 vp, the width and height of the icon are also 24 x 24 vp. This design ensures the visual harmony between icons and fonts.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/Ne7mITWXTCiytgYEb6VpTA/en-us_image_0000001987674953.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=2960AEE5B5E3C8E1F397B518CE579324F00670AF9BB03EBA6771138266A41AEE)

When the **SymbolGlyph** component serves as the bottom tab component, the layered color style of the symbol can be utilized to create a distinctive visual effect for each individual tab. When users tap a tab to switch between tabs, the common animation effect of the symbol, that is, the bounce effect, can be used to enhance the users' operation feedback and enjoyment.

For details, see the [SymbolGlyph development guide](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph).

**SymbolSpan**

The **SymbolSpan** component is designed for the scenario where icons and texts are mixed. Icons can share the same style attributes with texts, including the baseline alignment, font size, and font width. This design ensures visual consistency and coordination between the icon and the text, so that the mixed content is more coordinated.

When the weight attribute of an icon is set to **fp** (font-pixels), the icon size is automatically adjusted in synchronization with the system font size. This ensures a consistent visual effect between the icon and the text, leading to a more flexible and adaptable UI design.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/hO1IzC5hRXmAjH5Mipk_CA/en-us_image_0000001930014354.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=657686C4EFEF1F7FE555EC32B55C14D90557A50A3E5B4D4740CCB825AFD34284)

For details, see the [SymbolSpan development guide](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan).

#### Icon Design

HarmonyOS system icons pursue the design principles of exquisiteness, simplicity, distinctiveness, and sophistication. They mainly use geometry to shape graphics, simplify the structure of lines, and accurately grasp the proportion relationship. Up-to-date design languages are added to the style to make it look more fashionable. Avoid using sharp right angles to ensure that the style looks friendly and inviting.

#### Design Principles

To ensure visual weight consistency, icons should be drawn referencing a standard grid layout. This guarantees uniformity in size, proportion, and visual style across all icons. Adherence to crisp pixel alignment and simplicity principles is mandatory to enhance overall recognizability and adaptability.

**Icon size**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/192L31l6SaaurY6Ugv1_VA/en-us_image_0000002360102090.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBFB1D947D5ABB628362E12863BA1A1B8D4F1ABD8349745BA04168F17939BFD2)

The standard icon size is 24 × 24 vp. The core graphical element (theme) should be contained within a safe area of 22 × 22 vp (blue area in the figure). The grid primarily serves as a visual weight reference; some icons may extend beyond the grid boundaries based on their perceived visual mass.

**Icon shape**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/B7RVVaNyS1Cumzy6kHtGVg/en-us_image_0000002393742233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=70B19A7E7E65972A0A19B81AD6FAB0B2D4F83E3179E7B80443419544B9F545B2)

**Icon specifications**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/FQS5QNczTt6DHbd-5FzfOw/en-us_image_0000002395377793.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED022BDD475A1E040A829C990BB6003EA62F99E7711D2F716DFD8DB0EC1903EA)

(1) Stroke weight: 1.5 vp (2) Endpoint style: round (3) Gap width: 1.3 vp (4) Outer corner radius: 3 vp; inner corner radius: 1.5 vp

**Complex shapes**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/ocsa7R3ATciLftZ3DN3XCg/en-us_image_0000002395383117.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=24BB965EA363420C17CF0F79E40FE183B24D8D9918F7D18F88D51DAA5C0C27C4)

Stroke weight: 1.3 vp

If an icon requires intricate details, subtle adjustments known as optical corrections may be applied to improve legibility. These corrections must respect the underlying geometric foundation of all other icons, avoiding any distortion or deformation of the core shapes.

Icons intended for combination with a circular base should have a slightly elevated visual center of gravity to harmonize with the circular form.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/2YhTuZw8TMiEIUT-JVN3mw/en-us_image_0000002395223737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=54ACE6C91103B5783236ADEFBFDE941B3590DC66F95B0CE7759DC98E7D9C18BA)

Export specifications

(1) The outer bounding line (indicated by the solid line in the accompanying figure) must be included and serves as the size standard for font embedding. (2) Icons must be exported in SVG format.

#### Badge Consistency Rules for Icon Extensions

**Badge specifications**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/kYZb4NQgTGy1_SBQo6CSYQ/en-us_image_0000002395386509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFD633B0DAE7C03EFA6AE126DA3359599C7E17C1391F7CF0F95B88C79DD9B8A3)

1. Object states such as add, remove, multiply, divide, or checkmark are expressed using badges on circular backplates.

(If the badge itself is a filled shape, such as a settings gear, bell, or heart, a circular backplate is omitted. However, the badge must adhere to the standard badge size of 8 vp.)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/GBo2hb7cRtKOkZ40VzEg7w/en-us_image_0000002361708674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=3256B6FA5B52BD21A7EB6F2DD956D4B776781F5C43DA7F0D73CA171BCC8E5FCE)

2. When two icons are combined to convey a richer meaning, a backplate is not used.

(Semantic combinations express complex relationships; the badge position relative to the main icon is variable. If a linear badge appears too fragile without a backplate, a backplate may be added based on visual assessment.)

**Icon cutting specifications**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/I8GmKwt9TXGBm6jxvyvEOg/en-us_image_0000002395231777.png?HW-CC-KV=V1&HW-CC-Date=20261205T130408Z&HW-CC-Expire=31536000000&HW-CC-Sign=F450F622B5EC2DEB59DB7438F64EAA99B57C53898962E6DDF1BDE3D6BC99B117)

(1) Whitespace should be retained on both sides of the cut. (2) Port width: 1.3 vp. (3) The cutting surface should be flat and straight. (4) Cut angle: a 45-degree angle from top-left to bottom-right. (5) Cuts are made in equal lengths based on the icon's visual requirements.

Resource samples:

(1) [HMSymbol TrueType font resources](https://gitcode.com/openharmony/global_system_resources/blob/master/fonts/HMSymbolVF.ttf)

(2) [HMSymbol layered graphic JSON resources](https://gitcode.com/openharmony/global_system_resources/blob/master/fonts/hm_symbol_config_next.json)

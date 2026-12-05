---
title: "UI Design for Internationalization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-ui-design
fileName: i18n-ui-design
lang: en
section: "Guides and API references > Guides > Application Framework > Localization Kit > Application Internationalization"
updated: "2026-12-02 11:49:50"
---
# UI Design for Internationalization

A set of effective internationalization guidelines for UI design can not only establish the tonality of products, but also ensure consistent user experience. Complying with the following guidelines can effectively improve the quality of your products targeted at global markets.

#### Space Reservation and Flexible Layout

The length of translations can vary significantly across languages, which may cause UI text length to increase after translation. To ensure that UI strings are not truncated after being translated into other languages, the best practice is to use flexible dynamic layout. That is, UI controls are dynamically adjusted based on the text length. If flexible layout is not applicable, reserve sufficient text space during development. The following table takes English as an example to provide the reference space to be reserved for translation.

**Table 1** Reserved space on the UI for translation

| Number of English Characters | Ratio of Reserved Space |
| --- | --- |
| Less than or equal to 10 | 100% to 200% |
| Greater than or equal to 11, less than or equal to 20 | 80%–100% |
| Greater than or equal to 21, less than or equal to 30 | 60%–80% |
| Greater than or equal to 31, less than or equal to 50 | 40%–60% |
| Greater than or equal to 51, less than or equal to 70 | 30%–40% |
| Greater than or equal to 71 | 30% |

#### UI Mirroring

Different countries may have different text alignment modes and reading sequences. For example, English uses a left-to-right (LTR) order, while Arabic uses a right-to-left (RTL) order. To ensure that the UI content conforms to local language conventions, you must ensure that UI element layouts support UI mirroring, as shown in Figure 1 and Figure 2. The key design points for UI element mirroring are as follows:

- UI layout mirroring. The UI layout allows RTL content to be displayed in its original layout, meeting the bidirectional reading experience. For example, "ABC" should be displayed as "ABC" in LTR order and as "CBA" in RTL order.
- UI element mirroring. UI controls and icons with directionality are required to comply with mirroring rules, as shown in Figure 3, Figure 4, and Figure 5. Some icons, for example, the clock face, do not need to be mirrored because they are not directional or related to real objects.
- Touch and operation. The touch or operation on each UI element should comply with the reading sequence of the language in use. For example, if there are multiple tabs, swiping left means to move backward for an LTR language and swiping right means to move backward for an RTL language.
- Support for mixed text. Regarding text direction, the UI should support excellent mixed text rendering (for example, English text is available in bidirectionality, and vice versa).

**Figure 1** Example general layout (English)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/SgWNuGeVQWa8dsrr4I-Q-w/en-us_image_0000002800109736.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=59E50F01ED791C312C93A12743D6DC3FD5C7EFF18072F65625971BE03D006F52)

**Figure 2** Example mirroring layout (Arabic)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/YGz-H0amTQ6jMqUzKzLoGg/en-us_image_0000002828549629.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=991DA11152F89B3FA7C00DC2A54795E1AFB229DA81E075501128ABE13F78023E)

**Figure 3** General icon resources

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/Q2rYC0X5RYKMQ3IWcrowyg/en-us_image_0000002828669557.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DB3B4BB3428E2512944A3B346C09B2EDA69B46D4A0BA8FD0469413A6793BE49)

**Figure 4** Icon resources for RTL languages

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/sXxxM1rnQeWaz6E1WW40wA/en-us_image_0000002800269674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1940686EDE4C36F59E5D0115BE3860FF6DAE7B15292D7873D98C9DFA08307F7)

**Figure 5** Mirroring controls for RTL languages

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/uoB61ubfQNqa66Q1xyk-Tg/en-us_image_0000002800109738.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FBBF14358E898DDBCD8105B36D33935D0F35A7E657E0F9BD958190FAEF096E6)

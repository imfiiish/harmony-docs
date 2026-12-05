---
title: "Bottom Tab Bar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/bottomtab-0000001956787789
fileName: bottomtab-0000001956787789
lang: en
section: "Design > App design > Components > Navigation Components"
updated: "2025-10-31 08:47:35"
---
# Bottom Tab Bar

The bottom tab bar is one of the most common app-level navigation components on mobile devices. For details about the APIs for development, see [Tabs/BottomTabBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164734.03487963639874179626514248759980:50001231000000:2800:4336DFFE21D1C854B383714577B634ACA647EF2DB18AB11E17FEA493EF5404F0.png)

#### How to Use

**The bottom tab bar is a common UI navigation component located at the bottom of the app page.** A user can quickly switch between different pages of the app by touching the tabs. Depending on the use case and device type, the bottom tab bar may come in different design styles.

**Ensure that your custom tab bar does not overlap with the fixed system navigation bar** at the bottom of the HarmonyOS Next UI. By default, the component avoids overlapping with the navigation bar. The overall height of the bottom tab component is extended to the navigation bar area. However, the button touch target of the bottom tab component is independent of the touch target of the navigation bar. The default height of the bottom tab component is 48 vp. If you need to customize the style and structure of the bottom tab component, you can learn about the capability specifications through [expandSafeArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164734.11484437410289709271528201962754:50001231000000:2800:DE1CE90C995F5169639332640B86F3A44948E0651BBD7EA5F639DFC29E7A7E8E.png)

**Avoid using a large number of tabs.** Generally, an app contains three to five equally important function modules, which are mutually exclusive. Having too many tabs increases the UI complexity and reduces the touchable area of each tab, which can hinder access to core features and elevate the user's cognitive load. Generally, the number of tabs is less than four. For characteristic operation design, the 4+1 mode can be used for customization, that is, four basic function tabs and one operation tab.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164734.91320704818458659446188514345744:50001231000000:2800:A40AC71A3097B035392B7B58812CA8D59E02A949F0D943CF1FA7702A81BB406E.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164734.07787365353750527294413549163363:50001231000000:2800:C8674BEACD175C29B7A0104F1FED8FE72A0669E94C2026A69A477FDE42E1ABCA.png) |
| **Default tab style** The default icon size is 24 x 24 vp. | **Custom operation tab style** Icons are center-aligned. Ensure that the safe spacing on the top and at the bottom is 4 vp. |

**Use concise text or icons for tab labels to convey information clearly.** The active tab should have clear visual feedback, such as highlighting with the brand color or adding activation animation to improve design details. Do not place secondary or advanced function entries on tab pages to avoid distracting users. For inactive tabs, weaken the display effect by reducing the transparency or graying the color of the icons and text. In terms of text, use two to four character strings to describe the functions of a tab page. In English and multi-language scenarios, use one word or phrase as much as possible.

**Use HarmonyOS Symbol to display icons.**

On the bottom tab bar, you can replace the system [symbol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph) style to display icons flexibly. This approach provides better visual consistency with text content and delivers touch feedback, offering more precise control over UI design details. You can query the existing icon styles on the [HarmonyOS Symbol](https://developer.huawei.com/consumer/en/design/harmonyos-symbol/) open-source website.

#### Component Rules

#### Visual Rules

**Dynamics and Feedback**

When a user taps a tab during tab switching, the user should be notified of the switching. If the user taps the current tab, the tab page will be rolled back to the top or a specified position. During tab switching, the selected tab has a slight bounce animation. It is recommended that you implement this using **Symbol** with [Symbol (BounceSymbolEffect-EffectDirection.DOWN)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#bouncesymboleffect12). For details about the symbol capability APIs and animation capability of the bottom tab bar, see [TabBarSymbol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#tabbarsymbol12).

**Blur Style**

Blur styles enable a more advanced visual effect for bottom tab bars.

To apply a blur effect using ArkUI's bottom tab bar component: (1) Set the [barOverlap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#baroverlap10) attribute to **true** to position the tab bar above the content area. (2) Set the [barBackgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barbackgroundcolor10) and [barBackgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barbackgroundblurstyle11) attributes. Note that the blur material incorporates its own background layer, so **barBackgroundColor** must be set to a transparent color to avoid interference with the blur effect. For custom blur implementations, use [BackgroundEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffectoptions11) to customize the container's background effect.

The HDS bottom tab bar component includes built-in blur styling and offers two types of blur effects:

- Backdrop blur: applies a uniform blur effect to the tab bar's background with consistent intensity and crisp edges, emphasizing the distinction between the UI component and content.
- Gradient blur: produces a spatially varying blur that transitions smoothly in intensity, with soft edges for enhanced visual immersion.

For details about the HDS bottom tab bar component development, see [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs).

**Backdrop Blur**

In the bottom tab bar, backdrop blur acts as a distinct visual layer that appears to float above the content. It is ideal for use when page content overlaps with the tab bar.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164734.69643318344577868895079807748602:50001231000000:2800:99BCD369CF401B98ABD6FA3D6AFF46137C5F90BD2359E94B6163B42B5BCAE604.png)

**Enhancing color vibrancy through light and dark modulation**: The bottom tab bar's blurred backdrop automatically applies lightening and darkening effects, which boost color vibrancy and improve visual translucency.

**Improving boundary recognition with a divider**: To prevent visual ambiguity, a 1 px divider is displayed by default along the top edge of the blurred backdrop, clearly separating the tab bar from the content area.

**Reinforcing scroll-end feedback with subtle motion**: When page content scrolls away from the tab bar region, the blur and divider gradually fade out by default, providing a subtle visual cue that signals the end of content.

**Gradient Blur**

Gradient blur blends more naturally with the underlying content, softening visual borders to create a more expansive layout feel. However, because it increases the visual footprint of the tab bar and can reduce readability of tab content, it is recommended only for specific use cases.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164734.13833620037319864765531763741851:50001231000000:2800:D25475F7C8E6972B1883AEE7CE3DA0E71A17E5BF40A4321495FD3CD74193E587.png)

#### Layout Principles

#### Mobile Phone

**Layout Structure**

This layout applies to slate-type phones in portrait mode, foldable phones in landscape/portrait mode when unfolded, and tablets in portrait mode. By default, the width of a single component is even based on the total number of components (maximum: five). Keep the safe spacing between the left and right sides of the text box in a single tab.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164735.94131288656262141683419556653111:50001231000000:2800:DCF1B1FD4CA9277BB7995D1F306D5248216EC95FBA607347BC1B9B45E90AC7FA.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164735.37440399413617341178943087711584:50001231000000:2800:A61FCE4D6EF02974505F419E638082D5AA75A0F097E3AB410C77FC207E89C044.png) |

**Left-Right Layout**

In certain scenarios, such as when the phone is in landscape orientation, the bottom tab bar can adopt a left-right layout to make better use of the available screen space. To implement this, use the [LayoutMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#layoutmode10) API of the bottom tab bar and set its style to **HORIZONTAL**. When the layout changes, the text size automatically increases from the default 10 vp to 12 vp, ensuring a balanced visual relationship between text and icons.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164735.24584713736797606251839556269645:50001231000000:2800:2ABB671C719C3530A8CCBF6E925334AD7A7DFDCD9546168D30D3B844D4DD9CCB.png)

**Split-View Layout in Sync with the Navigation Structure**

In real-world usage, split-view layouts are often used for adaptation. In such cases, the bottom tab bar must be displayed within the level-1 split-view container based on the app navigation structure to prevent the bottom tab bar from overlapping across the entire page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164735.79778930578821628779040349644054:50001231000000:2800:20DE5AF27B39D101EADA6FBE79A30F0B726E2CF904399837A326B3CB8170A2E6.png)

#### Tablet

**Tablet in landscape mode**

When a tablet is in landscape orientation, the [Vertical](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#vertical) attribute of the **Tabs** component can be used to switch the bottom tab bar to a vertical side tab bar, which is fixed on the left side of the screen. Layout rules can also be configured based on screen breakpoints: Use the bottom tab bar when the width is below 840 vp, and switch to the side tab bar when the width is 840 vp or greater.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164735.40737301213069503215794544332251:50001231000000:2800:A0FB513959014C868CC31D9E4EB9265993974319C41D6DB9669418759091EF85.png)

**Separating the Content Area with a Divider**

Depending on the use case and design requirements, a divider can be added between the tab bar and the content area for clearer visual separation. Use the [divider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#divider10) API to configure the style of the divider.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164735.50182694584678208003738827487175:50001231000000:2800:C96F9BF042D3A6E205B71B69C18CFD5E8A84E07CE03C51075C033ED463E89919.png)

#### Development Documents

[Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs)

[HdsTabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs)

[TabContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent)

[Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation)

[HdsNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation)

[ExpandSafeArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area)

[HdsSideBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdssidebar)

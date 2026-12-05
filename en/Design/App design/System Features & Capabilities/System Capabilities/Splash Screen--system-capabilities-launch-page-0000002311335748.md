---
title: "Splash Screen"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-capabilities-launch-page-0000002311335748
fileName: system-capabilities-launch-page-0000002311335748
lang: en
section: "Design > App design > System Features & Capabilities > System Capabilities"
updated: "2025-10-31 08:49:43"
---
# Splash Screen

The splash screen is the first interface users see when opening a content application. It serves to communicate brand identity and request necessary user permissions (such as storage, location, and camera). Designs must comply with HarmonyOS specifications, adapt to various device screen characteristics, ensure rapid loading, and integrate seamlessly into the authorization flow without disrupting the user experience, thereby creating a smooth and efficient application launch process.

#### Best Practices

**Simplicity and efficiency**

- Avoid complex content on the splash screen and allow for only essential elements (such as application logo or brand mark).
- Use static designs and minimize animations or interactive elements to guarantee fast loading.

**Visual consistency**

- Maintain visual continuity with the application's home page (for example, main UI or onboarding screens) to minimize visual disconnect.
- Employ identical background colors and reuse core visual components (for example, brand colors and icons) to ensure a seamless transition.

**Multi-device adaptation**

- Provide corresponding splash screen configuration resources based on device or breakpoint layout types, ensuring an optimal visual experience across devices.
- Prioritize using the system-provided launch layout capabilities to ensure auto-adaptation on HarmonyOS devices.

**Purity**

- Avoid promotional information, ads, or third-party branding. Keep the splash screen exclusively focused on brand presentation.
- Limit display duration to 0.3 to 0.8 seconds; extended display times degrade user experience.

#### Splash Screen Resource Specifications

Customizable elements for the splash screen include the application icon, icon background, and window background.

| Specification | Dimension | Description |
| --- | --- | --- |
| Required components | Background color | The solid color, gradient, or image background is supported. The background used must adapt to multiple resolutions and safe areas and must not be transparent. |
| Optional components | App icon/illustration | The background can be transparent. |

#### Structure Types

**Icon-only layout**

To further reinforce the business brand identity, the immersive background color of the splash screen should be the application's defined theme color, which in most cases can coordinate with the icon's backplate color.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164940.28787149555453241913480991434798:50001231000000:2800:FDD9B226C2D3E9720546F2B6686F0F5D31FF52E90983BDD5DD5DD4546E1116E7.png)

For the icon-only layout, provide layered icon resources. The system will perform scaling adaptation and UI layout according to default specifications.

**Top-bottom layout**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164941.04491851515469171950045031575224:50001231000000:2800:7549AAC2DE8AF2CA4EBCA821B28B7B840C7D62D5B43A03EB5E8649FA9F253DB0.png)

For the top-bottom layout, provide illustration and brand identification resources. The system will perform scaling adaptation and UI layout according to default specifications.

#### Multi-Device Adaptation

Apply breakpoint rules to ensure an optimal user experience and to meet adaptation requirements across the diverse range of available devices. For reference guidelines, see [Layout](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-layout-basics-0000001795579413).

#### Icon-Only Type

| Device/Scenario | Example |
| --- | --- |
| Smart watches | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164941.78524601188734119333598188992012:50001231000000:2800:43B2DA123346971951B2876441C6D8DFFC8E90148250D41C75D506081983D668.png) |
| Smartphones in portrait mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164941.16533051845381938588014436871480:50001231000000:2800:1DE1C034A13B108D3482C314CDB8A23011DFEEB66DD9CE4DBE76F25660B6543D.png) |
| Smartphones in landscape mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164941.09215353115076956053521872966493:50001231000000:2800:4FB30C6087449CA7B9FC3F28FC868ACAC42B184707D126083C3DCB145B63C3C4.png) |
| Widescreen foldables in portrait mode and outer screens of widescreen foldables | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164941.99690102607071206748710285536697:50001231000000:2800:A614AAC5C60D87AF2BFC72E09733558728496AFD5AD7AB36888BAB8CECD53C52.png)![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164941.13533114060334204198886525348375:50001231000000:2800:D72238B6347CBB8585D6BC2619AC1780FEB694AF78976EF4614BD2212A378DFB.png) |
| Widescreen foldables in landscape mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164941.40141994151932080181192822369358:50001231000000:2800:83C31F9D8B7F567D1097C94B2134FD6A8EA816427AE276F9137D67FBEE254767.png) |
| Foldable devices | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164941.63903731598832352657559752624257:50001231000000:2800:363F2480C0C85B151F4937F30D09F0ED7FACCDD067C661D691E2B969F1B9776C.png) |
| Tablets in portrait mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164941.37475028989831577001983769375780:50001231000000:2800:C0C0BFEE143C75A50913C29D684D9CE34AC567EE11A881FC2EF77AAB33453490.png) |
| Tablets in landscape mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164942.21276731770954284245297483860825:50001231000000:2800:A21F1C1650E7419820C08FA15E2D1425F07B6441F1B4DDD9F6D97BEB156F21B3.png) |
| PCs | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164942.43300296850421692908879449555953:50001231000000:2800:DC0E9BD72FD1BB4B61E8E7CD29B3F18F9E0CF90EC4EFBE2F6D45A787BAFA95BB.png) |

#### Top-Bottom Layout

| Device/Scenario | Example |
| --- | --- |
| Smart watches | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164942.04950196520500332653695424224992:50001231000000:2800:8F11BF8D1F2507AC54BEB32BC22861DBD59E38B3025483D304E5BFF82E1CF839.png) |
| Smartphones in portrait mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164942.20633645877117272299861058596573:50001231000000:2800:776BBE50E201C796DD9674B10622422B21103A92EDDB1276F2F449A5B98C2DEB.png) |
| Smartphones in landscape mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164942.72750107509775097382982145694629:50001231000000:2800:9C32AFF98AFB922F599F8AE2E21A90193ACFA2F8BCCDA0B4475B2E01967827D9.png) |
| Widescreen foldables in portrait mode and outer screens of widescreen foldables | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164942.25889347451809196702416833333458:50001231000000:2800:C8D8F63946798BFAA4FE11CD81B068A1DC48543BF2DE11E6F9455CFD57B601A6.png)![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164942.01333224375493085118501147554839:50001231000000:2800:BE885E1AF5468CFB2A9699427388D953ECC0EE163A397231078F5BB41102A436.png) |
| Widescreen foldables in landscape mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164942.31594755294186608228392848490585:50001231000000:2800:86D144A0B098CE7C05CE18E077C8DFF77F4D755EB512FF111D1976536B31A999.png) |
| Foldable devices | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164942.47512991713665614523474937975354:50001231000000:2800:BB97DD8376FD76B7253C536A3B8051BA3B3A5D4436F26D92DFF8F3D9CD2AA825.png) |
| Tablets in portrait mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164943.55826711495685340477421120139890:50001231000000:2800:1054BEF288C3A2D9F3FAAAD192C82AA8A4702042CEC2EE7BBD45F370FC1ACD07.png) |
| Tablets in landscape mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164943.12223946492009123851061443639414:50001231000000:2800:1CCA14DAD8A58FD95205A912473394A303E583041B40AE27215E5C6496036C4D.png) |
| PCs | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164943.52525692583963361697789907749262:50001231000000:2800:152A8B5B788CDAD01955E3463465C05DBE8600B94F2AACF53A9CD5EA8F4A35EB.png) |

#### Dark Mode

Applications should adapt to dark mode based on their business brand colors. Maintain consistent resource structures between dark and light modes. Process background colors for maximum brightness reduction. Pure black is acceptable. For splash screens using illustrations, provide dedicated dark mode illustration assets.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164943.18915778324944507695691115436382:50001231000000:2800:5909096042197D65E94D320140AAF4C207EE573EC3EC8819123F3069B98057B7.png)

#### Resources

Choose design templates and resources below as required:

[Splash Screen Design Resources](https://developer.huawei.com/images/download/next/launch-page.zip)

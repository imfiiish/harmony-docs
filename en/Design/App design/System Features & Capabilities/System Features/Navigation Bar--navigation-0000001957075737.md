---
title: "Navigation Bar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/navigation-0000001957075737
fileName: navigation-0000001957075737
lang: en
section: "Design > App design > System Features & Capabilities > System Features"
updated: "2025-10-31 08:48:59"
---
# Navigation Bar

The navigation bar is a core user interface (UI) element in HarmonyOS that provides access to essential features like gesture navigation. All applications must properly implement navigation bar adaptation.

#### Design Principles

To create a harmonious user experience, ensure the navigation bar doesn't conflict with your application's bottom interactions:

1) For standard windows (non-fullscreen), use the latest system components. The navigation bar will automatically adjust its position to avoid conflicts.

2) For fullscreen windows (e.g., videos, games), follow the development guide to implement proper navigation bar adaptation using system APIs.

3) Implement immersive background effects as specified in the development guide.

4) For applications developed using WebView & third-party frameworks, implement navigation bar position adjustment and immersive background adaptation.

For details about how to develop and adapt a bottom navigation bar, see [Immersive Effect Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-develop-apply-immersive-effects).

#### Immersive Background

The system intelligently inverts colors for the navigation bar based on different backgrounds, such as dark and light themes. During UI design, ensure that the bottom navigation bar features an immersive background and maintains a clearance height of 28 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164853.51465740625546213737799621534768:50001231000000:2800:49BA4DF76D9EE1D137A04DC67B5021C3FE6CD86F99A77FBEF539A42B928F823B.jpg)

#### Navigation Bar Adaptation

When designing the application, consider how the navigation bar adapts to different scenarios to avoid blocking important content or interactions at the bottom:

- Scrollable pages
- Fixed components and keyboard at the bottom
- Floating components at the bottom
- Semi-modal components and pop-up boxes
- Multi-window scenarios
- Landscape mode
- Immersive experience
- Short video playback

#### Scrollable Page

For scrollable pages, there is no need to adjust for the navigation bar. However, when the content is scrolled to the bottom, ensure that the bottom content is elevated to prevent it from being blocked by the navigation bar.

#### Example of a Scrollable List

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164854.46176551783519606328297199973978:50001231000000:2800:3FFB8FAA3DF7D72A4CCB55B703F5F12E984ACA10B44A09561E626C974ADD0F2D.png)

#### Example of a Scrollable Web Page

Follow these guidelines for scrollable web content:

1) Allow content to scroll freely beneath the navigation bar.

2) Maintain these adaptation requirements when the page is zoomed at any scale.

3) Add sufficient bottom spacing when content is scrolled to its end to prevent navigation bar overlap.

4) When a scroll bar appears at the bottom of a web page, ensure that it does not overlap with the navigation bar.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164854.68274130361723221136067039668302:50001231000000:2800:EF8B03A01AAB6ECC5734ADFED6993BC49A23900AE0417DFAD4535753E07BB741.png)

#### Fixed Components and Keyboard at the Bottom

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164854.58520208335392805141483448408896:50001231000000:2800:16CBC08B951D0F03146F0CD747EA6B4BCBFAC51029994BD624A995570B3970F7.png) |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164854.75295772221152402179777917208433:50001231000000:2800:AB38DFFD96BBDB2133818D4E43CBC95E83C8D3EB14CF27DB50848D228C32847A.png) Recommended (The fixed components at the bottom are raised to prevent overlap with the navigation bar, and an immersive background effect is provided.) |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164854.31193515202723208917738224542925:50001231000000:2800:A43412B9C459CFBD7E9C1D0E8C8AEF2EFA8C27A907F1728B5E3B52B4ABE556D5.png) |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164854.52857567066024302596806980121849:50001231000000:2800:46ED2AB6B2A716C0F619DE7C0C5B90990042A93323C831D1B222E0C7259AE752.png) Not recommended (The navigation bar and components at the bottom block each other, and the navigation bar does not have an immersive background.) |

#### Floating Components at the Bottom

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164854.63360778249540706137062654426559:50001231000000:2800:9CBBEDC9731FED39DF6579BE2072B8657C182388021AC0889BC62F5716F8FBA8.png) |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164855.04021998191980061332930829576679:50001231000000:2800:7F4E9540A845250AFE8270D9E04103343523768CFE527750B4657360ABB2E1D8.png) Recommended (Floating components at the bottom are raised to prevent overlap with the navigation bar. The navigation bar can automatically hide when video components are inactive for a certain period.) |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164855.12712060299975474347048502032032:50001231000000:2800:6E5DDCE8BC2A9368A1F7DC419BEE44DBB0B2D2517825A58513F5D3AE3ACD968D.png) |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164855.75581131166941955768861736594349:50001231000000:2800:E5FD6E2D5AAB418B2227B701F498F4441175B5A1B6CB882EEBB956525CB438CE.png) Not recommended (The navigation bar and bottom components block each other.) |

#### Semi-modal Components and Pop-up Boxes

The scrollable content within semi-modal components can extend beneath the navigation bar. When the content is scrolled to its end, add bottom padding to prevent the navigation bar from blocking interactive elements. When there is a pop-up component, prevent overlap between pop-ups and the navigation bar. Ensure the navigation bar always appears on top of pop-up components.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164855.12574761404337137324296443119812:50001231000000:2800:1CB12D71477172B7FFA2F70943E3A1657DA7F930CC2E9EB39B358F85BA94A38C.jpg)

#### Multi-Window Scenarios

When designing for multiple windows, consider the following multi-window modes: floating window, split screen, and Picture-in-Picture (PiP). Navigation bar adaptation is required only in split-screen mode. When using a floating window or PiP mode, the navigation bar is hidden, making navigation bar adaptation unnecessary.

#### Horizontal Split-screen Mode

In a split-screen layout, adjust the layout of the lower application to adapt the navigation bar, and keep bottom components of the upper application at a reasonable height without excessive upward adjustment.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164855.27061644425816392687291596171315:50001231000000:2800:FA94868FA54A3DE6CF214E3BADDA95F4BBBB9BDF056A0C4BD2F40B9429D7C399.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164855.96816314071786724171891530083161:50001231000000:2800:872C12391AE2EF033E4EDB9F4FEA3717D2ED1DE1416BC0FBD01B5A67246345B0.png) Recommended (Applications on the lower split screens adapt to the navigation bar.) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164855.51824116159976465737701318590120:50001231000000:2800:ECDE811F0D7D51388A970E5EA5E5A3F30BB5C5A8AEBD471CA769DBB75F9524FC.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164856.10477496049598001601471334297784:50001231000000:2800:7D2C94115C030CD33BA766B9AAD62EA7BB9057C19AAB11EA28E7ACCBE3FA14BE.png) Not recommended (The bottom components of the upper applications are raised too high, consuming valuable display space. Additionally, applications on the lower split screen do not adapt to the navigation bar, leading to an overlapping display.) |

#### Vertical Split-screen Mode

Adjust the applications on the left and right split screens to adapt to the bottom navigation bar, preventing the bottom components from overlapping with it.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164856.33085631930911810128511474124738:50001231000000:2800:7BFD61E4D46EE388BF66E7529BEA8983CB3DCD56E11B19832714E3484192D1E5.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164856.98942686225044913250855924542721:50001231000000:2800:0A3A8A42AE3BFE0980BD96B53889F2165B00161624C43C144551244B0129EBEB.png) Recommended (Applications on the left and right split screens adapt to the navigation bar.) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164856.55800870210438013593035091729459:50001231000000:2800:B34E4256E275D2D67DB0F2E15E7DA8711399B5EED6646C3BA6F5675B56251F8B.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164856.04211803046417754916798519111215:50001231000000:2800:44AB146AD9CC460839BB98DB4515D2D87B67A75A79424D7245B470FF89767730.png) Not recommended (The navigation bar overlaps with the bottom fixed components of an application.) |

#### Floating Window Mode

The navigation bar is a system feature and is not displayed in a floating window. To avoid wasting display space, a floating window should not be raised too high.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164856.51745655986608035987919035163650:50001231000000:2800:8685A42DA31BDCCAC3412027E5E0CEEE21AFC97344B3E0945DA060A9F6C6E450.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164856.77119196084892946023866134412293:50001231000000:2800:7D215882311E6F1CCDAACA5D18DF59165C1EE2250C3ACB4706023A09FAF45B2C.png) Recommended (The bottom fixed components of an application are displayed properly in a floating window.) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164856.61157196767954676959977249411688:50001231000000:2800:5315F29B0BDA632CA1252FA4400A362DCF5F96B46157C120DA75FAF498CB958C.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164857.82411174431341593095360490313227:50001231000000:2800:3FDB20E47015EF6269603AE4B54818BF3996D0316CBAAE16CF2C016F160FE212.png) Not recommended (The bottom components of an application are raised too high, causing space waste.) |

#### Landscape Mode

#### Common Landscape Scenario

When adapting your application to the landscape mode on a bar phone, ensure the navigation bar is also adapted accordingly. Generally, the bottom components are hidden in landscape mode.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164857.20500212553718340259654734265743:50001231000000:2800:F4643FE7EE462E260AC4BCCF6B04EA8CB6CF7181C635B416E0BBF1132DDDF924.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164857.96726056747325793517332617579929:50001231000000:2800:78F9B71C417D7DD0D2A4661C793ACF2186AB3B1A09E13034D54E7ED1105116C6.png)

#### Immersive Experience

Typical immersive scenarios include gaming, full-screen video playback, large image viewing, photography, and video recording.

In immersive scenarios, the navigation bar is initially visible by default. If no interactions occur with the navigation bar within 2 seconds, it automatically hides itself. To show the navigation bar, users can simply swipe upwards from the screen's bottom edge.

#### Example of Long Video Playback

In immersive video playback, the navigation bar is displayed by default and automatically hides after 2 seconds.

#### Example of Immersive Landscape Scenarios

In immersive landscape mode, the navigation bar is displayed by default and is automatically hidden after 2 seconds. For example, when you view image details in landscape mode, the navigation bar appears initially and then disappears 2 seconds later.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164857.24078113640985772528172967992829:50001231000000:2800:5F7E6E8BD5161BD6710C1065010911D69C4426904B99F187FEAE521F6781520A.png)

#### Example of Image Details Viewing

On the image details page, the navigation bar is displayed by default when a user views a large image. Once the user enters immersive view mode, the navigation bar appears briefly before automatically hiding after 2 seconds.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164857.95648207390544999060042824432399:50001231000000:2800:9738C0E146F02599BFFDF46D7455EF121808DAB0E877A440E7B5140F4470D657.png)

For immersive scenarios on wide-screen devices, you are advised utilizing the entire screen area effectively by fitting your application to the top and bottom or left and right edges, thus avoiding any overlap with the navigation bar.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164857.49978515748235137712493520180697:50001231000000:2800:451D81B444092E18721B283F7A72C807C4EA888B4B645467B0D659777F1B2EDF.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164858.06620911027095787185498888800164:50001231000000:2800:DD8B57F05BE32BEBB5370ED866E8F5046F66449346303C4877792486A92AAE77.png)

Recommended (full-screen display with the application page stretched to the top and bottom edges of the screen)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164858.55488002424199252532662013862444:50001231000000:2800:AE8FCFBFAD81161BEC8E84F0A4B3EDF90643B64612097DBD949561A7038CEAB7.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164858.63789348289559021546076207086440:50001231000000:2800:68CDF872D4163314C85DE1813CF5F89DBE2E92DFD2CDBF730285D7D7FFC59A37.png)

Not recommended (The navigation bar does not automatically hide when no operations are performed within 2 seconds, or the application page is not stretched to the top and bottom edges of the screen.)

#### Example of Game Scenarios

In game-playing scenarios, the navigation bar is displayed by default. If no interactions occur with the navigation bar within 2 seconds, it is automatically hidden. To display the navigation bar, users can swipe up from the bottom of the screen. Generally, for the game-playing scenario, we recommend implementing mistouch prevention adaptation, which requires users to perform two distinct swipes upwards from the bottom before enabling gesture navigation and zooming out the full-screen page. In other scenarios, gesture navigation becomes active upon a single swipe from the bottom.

#### Short Video Playback Scenarios

In short video playback scenarios, it is advisable to maximize the use of the top and bottom areas of the screen to display the video content. Additionally, bottom components should be elevated to prevent overlap between these components and the navigation bar.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164858.39724568719393014155104036392523:50001231000000:2800:FD21AE37238663625BB391D1B13F69472728564C409470FA0ABE1756D03929F1.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164858.70360651106496137045561062664098:50001231000000:2800:32EC334A896C5F3B630035532D551FE82C4561543C4EA291C3C7275B2911B5C5.png)

Recommended (The video fills the screen vertically for a more immersive display effect.)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164858.21369838005170163787163782411554:50001231000000:2800:EB28DE5CEE4F64F0920454B4BCB9FCCD49DBE08EB70D4860524F16CF8B807BE1.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164859.68840421330236058997414040340182:50001231000000:2800:214B9BDC64F214F5AEDA4C165270414DD6C285356F4FE7A2CA6046C7A102541E.png)

Not recommended (Bottom fixed components overlap with navigation bar, or video does not fill the screen vertically.)

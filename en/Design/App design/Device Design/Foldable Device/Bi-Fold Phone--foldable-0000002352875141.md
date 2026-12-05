---
title: "Bi-Fold Phone"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/foldable-0000002352875141
fileName: foldable-0000002352875141
lang: en
section: "Design > App design > Device Design > Foldable Device"
updated: "2026-02-13 07:49:55"
---
# Bi-Fold Phone

#### Overview

|  |
| --- |
| A bi-fold phone has three states: **folded, unfolded, and semi-folded**. The folded state is convenient for portable carrying and one-handed operation, making it suitable in mobile scenarios; the unfolded state features a widened screen that can fully display application content, which is suitable for multitasking and immersive experiences; the semi-folded state indicates that the phone is not completely folded or unfolded, and can be placed stably, freeing users' hands. |

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154928.67131216659706416009483038455736:50001231000000:2800:19A05F50E95784C7E6EE1A104F90EFAE02EC00322EC9C9F27728D53098A04620.png)

#### Basic Requirements

To ensure the preceding experience, the following basic requirements must be met.

#### Information Integrity

- Visual elements like images and videos should not be deformed, cropped, or incompletely displayed.
- Generally, an unfolded screen should not have loss in the number of content elements, graphical element definition, resolution, or visual size. Ensure that the content information volume on the unfolded screen is not less than three-fourths of that on the folded screen.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154928.90878924052314818381872154648114:50001231000000:2800:6D683EF8D138727AB6B4021BC36B1170E6832862C50FE20447E199DEECD3CA5D.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154929.09727793396976240125298851146119:50001231000000:2800:BECF74379B89D7298FD9CD4A76C3D2C85AB6CDFA431F689DC22066BD57EB1EF1.png) Recommended | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154929.59958198935880693364059053815368:50001231000000:2800:8DB4885F60D6FA96969A4F802B2415E188DFEAD9714FDA188F9BC4327F3D2021.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154929.99779340481026565913639978840436:50001231000000:2800:B0289BEBFD148519880FE7D420F61B56E3CA6839866FE889FA3D2F85C5F9B9D6.png) Not recommended (Enlarge the image too much, and less content is displayed on one page.) |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154929.15663285889693516373612225035190:50001231000000:2800:3C4815B95C0E42FF30B0AE7737C559589DA9A9EE3120BEC562478278020CD30F.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154929.02840860329283894659559481963698:50001231000000:2800:A931E38DF77D8D99CE4258646F41AFB74F659ECED819A1AA76FD15B8C8E6C13C.png) Recommended | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154929.43886429310642185133154587907950:50001231000000:2800:B6CEAC5EFACFE0FC781055431D06302A6F79403004AE4A0451366CD0246133C4.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154929.43809464630902467802432292433593:50001231000000:2800:3B750B44CFD5B15703810A2D4A21FD9C8D6951263378F81801BC68774C7FA1F7.png) Not recommended (Enlarge the content too much, and less content is displayed on one page.) |

#### Finger-Following Interaction

The screen size of a foldable phone in the unfolded state is large, and the operation buttons in the dialog box are not easy to reach. It is advised to implement finger-following dialog boxes for large-sized devices such as foldable phones in the unfolded state and tablets.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154929.07645377314010258190523616702185:50001231000000:2800:FA4D5307309118E244264AD4F910186AB62E0FA93626D942EC766F1E9FE21C19.png)

#### Landscape Adaptation

The display ratio of a foldable phone in unfolded state is close to the ratio of a square. Based on this feature, during application design and development, ensure that:

- The application can be properly displayed on the unfolded screen in landscape mode.
- The layouts in landscape and portrait modes are the same on the unfolded screen. It is recommended that except for some special UIs, the same layout be used in landscape and portrait modes.
- When the screen is rotated between the landscape and portrait modes, the UI layout needs to adapt to the camera notch area. Also, it is necessary to avoid displaying important information in the notch area.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154930.80340470146414658099440227588217:50001231000000:2800:28C5605AC3FDCD2CCECCCE1A5AD93AE5C57AF8B098C5BE3AAEC26A3235B1A9B1.png)

#### Notch Adaptation

When designing the UI layout, ensure that it adapts to the notch area of the camera, so that important information is not displayed in the notch area.

When the device is in portrait mode, the status bar should avoid the notch area. When the device is in landscape mode, it is advised to avoid the entire column of the notch area. For some fixed elements that do not affect content display, such as the tab bar at the bottom, there is no need to avoid the notch area.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154930.81930149463112875931324502672082:50001231000000:2800:73AD981FAC1B306F125F4AABB8EDFADD356FBD329B03BE364057D37161E962E1.png)

#### Text Adaptation

The icon and font size should be consistent in the unfolded and folded states to ensure good readability and user experience. If adjustment is necessary, it is advised to limit changes to within 1.2 times the original size. It is recommended that the text length on a single screen be controlled at around 36 characters, with a maximum of no more than 40 characters.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154931.07602478930975897573266755631356:50001231000000:2800:1A49091AF189D8862ED69BFBC64C027E5C694A9CE8B62AC9B578A88F46C22AD1.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154931.46838037150418500281511373587399:50001231000000:2800:6DB1D16911D82519361D5FB657C283451935948C8A9D0D2EBFE5BFBFB3A9ECB4.png) Recommended | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154931.97483977376819323797501167094420:50001231000000:2800:3D57114E2B16E14C4557A1A4ABC6946371F3FA0920213CFCDA0050F3D3CDB91E.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154931.54473062319695888548044539856130:50001231000000:2800:D1BE2A0B444F672276A745703A03D4F4DF33EB82435F2339DCE1F64727A1D779.png) Not recommended (Enlarge the font too much, and less content is displayed on one page.) |

#### Icon Adaptation

In unfolded state, the icon size should not change significantly. It is recommended that the size in unfolded and folded states remain the same. If size change is necessary, make sure that the enlarged size is not bigger than 1.2 times of the original size.

On an unfolded foldable screen, entry icons are displayed in four main layout modes: relative stretching, orientation layout, extended layout, and relative stretching + orientation layout.

(1) Relative stretching: When the screen is unfolded, the number, size, and layout of the entry icons remain unchanged, and the icon spacings are widened uniformly. Make sure that the left margin, right margin, and icon spacings are not too wide.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154931.47664943916345244345183135167743:50001231000000:2800:2F9921F189A817C1150B93FD55F5FE31F322B1AECD5CA6E365D5A5A1781046E9.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154931.72209776901403065617832474485620:50001231000000:2800:B469F5ED99D3F7EC8A7556D1FB70AD454A31F9555436F3CE8B600E97CE638E02.png) Recommended (relative stretching for icons) |

(2) Orientation layout: When a foldable screen is unfolded, display the entry icons in two rows instead of three rows and make the icons horizontally tiled.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154931.54026347034250044133621575868443:50001231000000:2800:C6EBD25C1FC2097DEA38310982AB2791213BC2BD9A3F76F0CE543BD44917A22D.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154931.97440099239210234660485173753785:50001231000000:2800:3D574DC01B9BB51F602436E028E77DD7AB05C8BAABE7BD57A434BBD4BDD2583D.png) Recommended (Display icons in an orientation layout, and adjust the spacings between icons properly.) |

(3) Extended layout: When a foldable screen is unfolded, display more icons on the screen. A user can check even more icons by swiping horizontally on the screen.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154931.11923928178818733066782032146373:50001231000000:2800:74761FA2F14C63DF899AE0FA42E44D1C35F93BADA5FBD94492BEC2AF31BA5AFC.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.39689947153367808813201896493717:50001231000000:2800:6F60140CA587470B2B5B7B80645C5F21DF75534DE699B4D6CAAA75B4D38A3380.png) Recommended (Display icons in an extended layout, and adjust the spacings between icons properly.) |

(4) Relative stretching + orientation layout: When the screen is unfolded, the icon spacings are relatively stretched while the icon size remains unchanged. It is recommended that the text use an orientation layout and be placed to the right of the icon, preventing excessively wide spacing between icons and text.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.10779289865228123015845310782035:50001231000000:2800:0ADFC23EECA134AD2A6D1CE7139BE97E7C62269516E92A9B11423BB3165D8E52.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.09170971860291373303962175831354:50001231000000:2800:5709BE5A48E8B4E5872813F9A020EB3EF3C7D5AFB08DE711EF27B3C54879BEF3.png) Recommended (relative stretching + orientation layout for icons) |

(5) The following are three common cases of unideal display effects in icon adaption.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.22093243457150784668887441417314:50001231000000:2800:280C11D7EEF514C3274154310820B1710898909BCB36E3C5AC0CD29A2495E792.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.32408060040870555667436469171301:50001231000000:2800:3089424803E026E7FEBDB013CE2F9AF9EE1FAD0B7F8E8667A1C774E4AEF76158.png) Not recommended (Leave wide left and right margins.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.64190701234686160702242503300918:50001231000000:2800:EAF1B80D47B504F46E6EF6C9BE79808E83F6528B3F9B70AC5C52C8E32015CB7F.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.15696408940440067927166543337128:50001231000000:2800:06F827395FA322DA5DEAC2756BB6ADCF132B1F8AA9F39C0A6709C75A33317E7D.png) Not recommended (Display overcrowded information.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.66070684958369346108512068526082:50001231000000:2800:57B9A22AD9FB52A98B90E98E902C945D6CC8D0548B41A3DC5C84AA69419106F8.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.34357660258258268948874698780492:50001231000000:2800:0CF7D0AFB7FC27F44BB46476DB8E9DF45D571D22A32225C831C23F128B9AF113.png) Not recommended (Enlarge icons too much.) |

#### Component Adaptation

#### List

(1) Relative stretching: When the screen is unfolded, the element size remains unchanged, and the list is stretched horizontally.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.60331349244083887132207064046710:50001231000000:2800:3F5EBFA8CB0B0344F67433AE99E7F8442F409F50277AEEE790A8D63F5CC47926.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.49105825651975607145359677190877:50001231000000:2800:B1AD2C0290AD9E4EF0E336207FBD11CD6DF695B8B621CACE0040EBFE995FEFCC.png) Recommended (relative stretching for list items) |

(2) Repetition layout: When a foldable screen is unfolded, keep the element size unchanged and display the content in two columns instead of one column.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154932.00816877564950803020364705374907:50001231000000:2800:2B9821B8F1862B15D14E03F04817A1E4CD078983E562045C13DA0D600C6D294B.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.41431088316404454451600428084904:50001231000000:2800:760319728F3F97B8EFE5B6CD2D50390488E31644A75FC5E5E2F22A3BB6B1C62B.png) Recommended (Display the list using the repetition layout, changed from single-column to dual-column.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.62585120759078017296102366027874:50001231000000:2800:255BDA52D89AB225D28D613E2817EF65F196DA99EBB9DD6F9E92442DB6E47FFF.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.03213937504847460170176799421854:50001231000000:2800:6AFA0D16D3A7FF75524FBE08D5D84B03FFE52AB90EBC3C2F24A5CB9CB2C1AF74.png) Not recommended (Leave wide left and right margins.) |

#### Composite Components

**Top search box + subtab/other components**

(1) Relative stretching: When a foldable screen is unfolded, the element sizes (such as buttons and icons) remain unchanged, with horizontal spacings widened uniformly.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.82745772892888298916814346557385:50001231000000:2800:FE6B23DB3D227EA08C395F0D78BF27731F0517C368050BD8AE7FD8F32277478B.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.74309356774714873684620871089591:50001231000000:2800:D41BA564083CE4C4C28E57DB7B5B1C99B10D998CFCBDDA907716DEC68E485197.png) Recommended (relative stretching) |

(2) Extended layout: When a foldable screen is unfolded, the element sizes remain unchanged with uniformly widened spacing, allowing more tabs to be displayed.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.42006651438737786168916916985438:50001231000000:2800:B446358D29D87E1810426E02DD63DFEF84BE3658AF7F8C3C2127817FA180507C.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.67809764075589214011934994507129:50001231000000:2800:EC1A45722F1551D24F8C143EE40C7428137549B83F852FFD019719E27D574E25.png) Recommended (extended layout) |

(3) Orientation layout: When a foldable screen is unfolded, the horizontal space is significantly expanded. Consequently, the elements within the composite component are arranged in a single row horizontally instead of two rows vertically. You can sort elements displayed in one row by priority.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.83010755235323530630378028182883:50001231000000:2800:FFF69741E331D902A834F8C565E6EE0145B873F928F1B3C8D65AD1B5B9AA20DE.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.17583726586374351688999138303020:50001231000000:2800:7783519F97144862D76E02786CA4DBA987A842AF799394945744305FD11DEFAE.png) Recommended (orientation layout) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154933.38380510782372121504822535653259:50001231000000:2800:F3E690AD6D9954C40346F2CB04117B82ABE0A7522DEF2A34437BBCE5612F4ED5.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.60655842492339608116818046517266:50001231000000:2800:B80095511602973504DE63D82377B95DB9F54E933FD470F58FE9946DA76A98D0.png) Not recommended (oversized elements) |

#### Bottom Toolbar

Extended layout + relative stretching: When the screen is unfolded, icon spacings are uniformly widened via relative stretching, and more tool buttons are displayed via the extended layout. This also applies to the level-2 toolbar.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.43364396913443514075738069954402:50001231000000:2800:B8B7866FF3D7B0D568946C4C049C90E9428C141A8C6FFF42615B725D289192BB.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.79226719767614887656374711196345:50001231000000:2800:E8178E007BAF65391B2F7F645D96506365AA7C4C595993415EF38AF2C7AAB070.png) Recommended (extended layout + relative stretching) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.66131817584579498667229294652068:50001231000000:2800:F3415E2C75EDD3C57EC6580E66236E7031742C70D81A87630EC8717359BA4C93.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.72330550250820831069315041771296:50001231000000:2800:401201B4C4B6406A27B66FC9141BE0EB980E0A01B7C25CB2695484FCA8D3B75F.png) Recommended (extended layout + relative stretching for level-1 and level-2 toolbars) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.75785669601126021818793520472370:50001231000000:2800:B96DFAF8F8FCDC6EA6FCE896705A960EB644FE5BE5364D09E33A1CC5482BEA76.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.09547641135110837283586145184454:50001231000000:2800:62EC85DD5C363ADC8EA6BBAD322355D8A0D4FB9269C9825C56C9D79F29E95860.png) Not recommended (Display overcrowded information.) |

#### Operational Images/Videos/Widgets

Generally, an operational image/video is displayed in widget-based mode or immersive mode.

On an unfolded screen, display of an operational image/video/widget should be adapted according to the page width, element spacings, number of columns, and more. This adaptation should avoid significant reduction in information volume or overcrowded information on the unfolded screen.

**Operational images/videos/widgets displayed in the center**

- In the folded state, a single card is displayed in the center of the screen. When the screen is unfolded, it can display two or three operation widgets horizontally.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.39115703990744092318665401236191:50001231000000:2800:C133B7D6E9EC21E69EB949201BAF24C7FA3F96AA5D282D5C7D89EAA118C872DE.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.31488275646105477431977653098563:50001231000000:2800:9F1332E1B5D3357455EF23FA245B6B4A574FAD8069D824E7DCBF4F955C985A29.png) Recommended (Display two widgets on the unfolded screen.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154934.25136532762270971647584991819595:50001231000000:2800:BE66F30C22003DD881EB7A241C49038E1ED1E1E75486D50537CAA4E03B4B6F1B.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154935.02853992919695220297498966811973:50001231000000:2800:9A575CED9916EAEEC3134132E594338F2D6A4A9B8553A995C038DF2D27C6C146.png) Recommended (Display four widgets on the unfolded screen.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154935.06114920396427151754178786751418:50001231000000:2800:C36EE9F14D5A4E6276D12B5B24F144B34E3B9D55C84C5C503673B709F675BDE0.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154935.01618421990354161137240144646365:50001231000000:2800:1BDE66F5BA9DBB17CE75ADFEEFF0021E256862A36F33D74136FC907DBE6FA49D.png) Recommended (Display three widgets on the unfolded screen.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154935.35188351435696241051657699979134:50001231000000:2800:5B2F0C16B4CF77CDE7FDBD1551775FB8F800CB91C944E9FB8ECE46DAF09B481F.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154935.92553467264526814454854232224631:50001231000000:2800:0BB90AADF72C778CA491AB7C7ACCE1015E8745A36830F9DBB9849154C06AF391.png) Recommended (Display three widgets on the unfolded screen, which is of an innovative style.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154935.82121856817643373642878155200331:50001231000000:2800:EC59EF81B273FF283B24854709665CB17BCFF0B2F11535FDC73FC9A3A95BA346.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154935.85975518810372640635660061793291:50001231000000:2800:48DF4444BB46679D9DC2B910C494B0B9C55BE422BA5F335D57A0CAEFD5D3BB45.png) Not recommended (Proportionally enlarge the operational widget, with its height exceeding half of the screen height.) |

**Immersive operational images/videos/widgets on the home page**

A common issue in foldable screen adaptation is that immersive images, videos, or widgets on the application home screen appear oversized when the device is unfolded. This issue can be addressed through the following solutions, using immersive ad images as an example:

(1) When there are multiple immersive ad images, display them in a horizontally tiled manner when the screen is unfolded.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154935.13963485875724975327676286897425:50001231000000:2800:EC2CD010C27593DDD21E54F2915525A5F0E6F1A8A7298E9C76B191F46F03AE3C.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154935.02787770158007685290578657935001:50001231000000:2800:213FB63DCD58DF46397034F2115DC28D0C92221EBA77B3213E4A7EDF413D691E.png) Recommended (Display multiple immersive ad images in a single row in a tiled manner.) |

(2) When there is a single immersive ad image whose aspect ratio is greater than 2:1, proportionally enlarge the whole image on the unfolded screen.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154936.41410924631050848268327121903948:50001231000000:2800:6AA0686667EF7D75D5EF6BA6AF434BCD6E69507CFF2CF3583C413DD45E7FED55.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154936.52827185874667445025890457305472:50001231000000:2800:291BF09B89111F1F5E3B65CBE485AB17FC7D3818B2087A1582AB1F6DADA2E6C2.png) Recommended (Proportionally enlarge a single immersive ad image with an aspect ratio greater than 2:1 on the unfolded screen, with the image height not exceeding half of the screen height.) |

(3) When there is a single immersive ad image whose aspect ratio is less than 2:1, put the background and ad content elements on different layers. When the foldable screen is unfolded, proportionally enlarge the background and properly crop its top and bottom. Make sure that core information is not cropped, and that the background height does not exceed half of the screen height. Core ad elements can be enlarged properly.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154936.61060454453016045762581536705570:50001231000000:2800:AB3F958A58A2D40616AF0EF35E812B185546FDC20101EFE65BC3E68840D949DA.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154936.99652578078389077930166946058262:50001231000000:2800:7B98F1659AFEF4EE37A88E1C5EB11D1A2B9171CDFC8947E1BAFDA0F74D077F08.png) Recommended (There is a single immersive ad image with an aspect ratio less than 2:1. Intelligently crop the background and properly enlarge core elements, with the background height not exceeding half of the screen height.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154936.93423493741312744577706327300659:50001231000000:2800:3F8157FFE91E41E2704B2C9E6575CAE079EB10C09FC17FE6A15CE751EE071160.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154936.90962337201473780540768792836302:50001231000000:2800:13E6035AA5B52CCCBB8F9D9D4E7A3F3B77F4FEEAC2F90DF3D9B73288BC4981B1.png) Not recommended (Excessively enlarge a single immersive ad image with an aspect ratio greater than 1:2.) |

(4) When there is an immersive ad image containing components such as buttons and tabs, put the background and ad content elements on different layers. When the screen is unfolded, the background is stretched to the full-screen width, with its height unchanged. Adjust content element sizes according to the original layout and responsive design requirements.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154936.81890357098018263419081106684048:50001231000000:2800:DB7C9352605F7DF27A69F4801681155940B2585909C8A9745EA681E4AC0FA02E.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154936.34880246547274479536779757590584:50001231000000:2800:D70E7A817872382D3B1EC6BD48443E4EEDB5FB459AE6DE818A08CB126AEF92E4.png) Recommended (Stretch the background to the full-screen width, with its height unchanged. Use the adaptive layout for ad elements.) |

**Immersive images/videos/widgets on the details page**

Some application details pages adopt large immersive images/videos/widgets to display product details to attract users. On such a page, make sure that when it is displayed on the unfolded screen, the ad can be completely displayed, without missing core information of the product. To solve the issue of ad adaptation to wide screens, it is advised to display multiple ad images/videos/widgets on the unfolded screen.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154936.70137180516325832730358674014760:50001231000000:2800:240600E16806274DE74BB3D6893D9E8FFCABBEDA6058E95B72E3ABA4E6F4B945.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154937.56894159064763121397671972748016:50001231000000:2800:F9222DEC0DC96033E7852D250E39276F977754284750C747C0E72047D7990050.png) Recommended (Display a single immersive image on the details page on the folded screen, and display two immersive images on the page on the unfolded screen.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154937.10805781900238810487950337690759:50001231000000:2800:559E9A3F902C65C08AD89F80A3D92CA00673B03D578DDF82050ADC5770AD18BC.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154937.19868150023333299507430965143502:50001231000000:2800:D58B40C2704D35A67A64F6E46A8DFFCD9BEF2BBDAFD65B2E19DAEC72599F6315.png) Not recommended (Directly enlarge the immersive image on the details page on the unfolded screen, which fails to display the complete image.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154937.91243053529987059360635988173687:50001231000000:2800:5431368A619F997238559B5FB79F0A00F50F1AD339C7A5ED409A9557A37F0DA7.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154937.16137309319036391148871281891047:50001231000000:2800:EBEC51907C87FDF34678B02F15F45FC14ECD3559D2A8DC15B75B30EF8DA8035A.png) Not recommended (Directly enlarge the immersive image on the details page on the unfolded screen, which fails to display the complete core product information.) |

#### Content-based Images/Videos/Widgets

The following are major layouts for content on an unfolded screen: grid layout or waterfall layout and feed layout.

**Images/videos/widgets displayed in the grid layout or waterfall layout**

- For horizontal images/videos/widgets, you are advised to add one column to display them on an unfolded screen.
- For vertical images/videos/widgets, you are advised to add one or two columns to display them on an unfolded screen.
- The number of columns containing images/videos/widgets displayed in the grid layout or waterfall layout on an unfolded screen ranges from 2 to 6.
- When no column is added to display content displayed in the grid layout or waterfall layout on an unfolded screen, make sure that the height of a single image/video/widget does not exceed half of the screen height.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154937.86512663654516891823778114713538:50001231000000:2800:ED8732F92F6C007E43E7A32037220160703CC7272BB720E0BAD6D5C6A7A7B91A.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154938.45897073715000340619106006189571:50001231000000:2800:3CBE1719D330DA1B0AF25A64BBC07A21840E0298D9A5AD4CCDB789BA950572BA.png) Recommended (Display horizontal images in two columns instead of one column.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154938.50708824399782559481998534643733:50001231000000:2800:AEBAB44928E9504D1DE2D5663AD4F263476CA4040E18CE43427AFFEA0AFA56BD.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154938.99331744809665655701152580561348:50001231000000:2800:06E74DB4F8E1655FE001D903DBE26A85BCC5F00A6770A9660483F48DD722018E.png) Recommended (Display horizontal images in three columns instead of two columns.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154938.39474224497985760094607351944089:50001231000000:2800:F6944FB8C3F7723EEC576B715A676B6446549F009B7FFDB656CDA6D7A3D8C3F3.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154938.59050871412722129983969662757223:50001231000000:2800:9482EEC8579E15B3460E86608F3EDB734EA6937B6DF2944191960690E07846A8.png) Recommended (Display vertical images in three or four columns instead of two columns.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154938.23427149973150190648403074437227:50001231000000:2800:AF6EDBA36B355166EBEF80FC9C760F8DB18F79ADBD4F8FA89D384268B619C5D5.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154938.66658771833540283394123674357291:50001231000000:2800:A93AB79966AD96624219F0789D5B1F04C34DE40879C21747E47A5D145C510037.png) Recommended (Display horizontal images still in three columns.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154939.32146964151108635038085405302583:50001231000000:2800:2FC2C9C7BBED0D084183345279E3420D403213909899E1F6FA21142ADDADB323.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154939.52629831877213209783395533571601:50001231000000:2800:A77DBCCF817138B69DC47515D304665F294BB2B0E6F1244D82BCF8963452109B.png) Not recommended (Display images still in one column, with the image being overhigh.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154939.32107760239384550938251728723024:50001231000000:2800:25ED54C9AFCA0A7E838BDD9851FCD795B1FCDBE32FFF6B8D0ADCC9C097970788.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154939.16922701422146304766621610221625:50001231000000:2800:64C54466101536B6254D6607652C501313D5A30BB2745F3CA813DDBD67FB1841.png) Not recommended (Display images still in three columns, with the image being overhigh.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154939.68516138635527757679978591404369:50001231000000:2800:BEBBDE11ADA77E9547479B760BEDE78C4871D49C9E21B05DDC964AF4D9432EDF.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154939.47339815204157850572018670835060:50001231000000:2800:021964DAEA5B57DB2BC228BBB5448F77FB2CD2254B6A44370CD004C0C840BD08.png) Not recommended (Display images in seven columns from four columns, which makes information overcrowded.) |

**Social networking images/videos/widgets displayed in the feed layout**

When designing the feed layout, focus on the adaptation of images/videos/widgets to the folded-to-unfolded transition on the home page and details page.

For the home page or a page that contains multiple feeds, there are three layout recommendations:

(1) For images/videos/widgets displayed in a 9-box grid, it is recommended that the grid height range from half of the screen height to 60% of the screen height. The ideal grid height is about 55% of the screen height.

(2) For a horizontal or square image/video/widget, it is recommended that its height range from one-third to 40% of the screen height.

(3) For a vertical image/video/widget, it is recommended that its height range from one-third to 60% of the screen height. The ideal image/video/widget height is about 50% of the screen height.

For the details page or a page containing several feeds, it is recommended that the height of a single image/video/widget/multi-image grid be less than 60% of the screen height.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154939.76715953581873439177124030589674:50001231000000:2800:D2D2B66ADB08E2EB14FA51776B8F783BC0267073A4327FCACF190F9EB38CF177.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154940.00906857451484607499775829884463:50001231000000:2800:1CAC82E4657559B9017CDA3CC41872D52836A2EFA53E0311A347016C0587D889.png) Recommended (Display images in a grid on the home page. The grid height ranges from half to 60% of the screen height. The ideal grid height is about 55% of the screen height.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154940.07982445264808941459104727395911:50001231000000:2800:5147EE1DAA71DECB11C295365863A39B91B33FE1B73681521E3DD7D598DBB4E6.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154940.71262434795711870523612940789296:50001231000000:2800:1A671034F9AEC5F08078636CAD88FF8D6BD664D91EAA77561619096C4B19B3BE.png) Recommended (Display images in a 9-box grid on the details page, with the grid height not exceeding 60% of the screen height and the complete grid being displayed on one screen.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154940.51414320356423217816537439253186:50001231000000:2800:58BEDD1CE20A7C0F9E9CB88A39E76DDF23F9224D25385F4A8AB202A9CDD9461D.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154940.36519560180268468045826944510303:50001231000000:2800:03C865E0C9FD2414F5F4C9A0E98E3BFC2D645A95B615EE01087A2CE0E0A08744.png) Recommended (Display a horizontal image on the home page, with the image height ranging from one-third to 40% of the screen height.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154940.60445086853478260402553212304394:50001231000000:2800:059FC68D9044C3A0321DD6E5CD3E97E79F214E20C882BD46765B98A76DB7540E.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154940.62676917480533689187649479327357:50001231000000:2800:1E1C5C7F3A1E79B7FADDE97B551C8937E735881F62DB0B4CABEC4E5CF69757DF.png) Recommended (Display a horizontal image on the details page, with the image height not exceeding 60% of the screen height and the complete image being displayed on one screen.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154940.91640705981190049906872895769419:50001231000000:2800:A7D25099A7428565451668308EF76B160A86B18C772020A7E8123C11ADC4FF2C.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154941.37102923075141983419970915969867:50001231000000:2800:E559C373220B69B304BA954BF68809FE848CD5A284AC09C4E35F94CDFF37A5B9.png) Recommended (Display a vertical image on the home page, with the image height ranging from one-third to 60% of the screen height. The ideal image height is about 50% of the screen height.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154941.24889863810880194535021145060050:50001231000000:2800:554116D53239348E6935D84B211B357722790C4B46436A1F5A4153A3B9B07D0E.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154941.36158354854162631287544940603097:50001231000000:2800:C23F825E55FAF6C3445D50499C5C07DFF3EC912A25A47793D2C9421F947D836E.png) Recommended (Display a vertical image on the details page, with the image height not exceeding 60% of the screen height and the complete image being displayed on one screen.) |

**News images/videos/widgets displayed in the feed layout**

When designing the feed layout, focus on the adaptation of images/videos/widgets to the folded-to-unfolded transition on the home page and details page.

For the home page or a page that contains multiple feeds, there are three layout recommendations:

(1) For a single square or vertical image/video/widget, it is recommended that its height should not exceed 60% of the screen height.

(2) For a single horizontal image/video/widget, it is recommended that its height should not exceed 40% of the screen height.

(3) For multiple images/videos/widgets, it is recommended that they be displayed in a tiled manner.

For the in-feed image/video/widget on the details page, it is recommended that the image/video/widget height should not exceed 60% of the screen height. When there are multiple continuous images/videos/widgets, it is recommended that they be displayed in a horizontally tiled manner.

When an image/video is displayed in full-screen mode after the image/video or their corresponding widget is touched, make sure that its complete content is displayed on one screen by default. However, this does not apply to an ultra-long ad image.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154941.66219692611131616354808358659227:50001231000000:2800:1C80A7CE01E5FF9AD89EE2ECC87DD10B719C26C1D59002A09181B5D0332D324E.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154941.14220853900398006214092351357840:50001231000000:2800:760E4805869EB64356E577300F75B7C2CC01F3559195B935854E3ECD4EC09092.png) Recommended (Display more images in a horizontally tiled manner on the home page.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154941.04875970773515656053731305384686:50001231000000:2800:832EE8CE959650D4F9620694968F85FBC69D6B98C5241AEBBB5AC646F6A0FC2A.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154941.84793168879908866337723220531247:50001231000000:2800:A5B51019B06AAB075896C7591635B0493F767249DAB67EA0F8F10B59C328B49B.png) Recommended (Display the image and text separately using an orientation layout on the home page.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154942.13780835819983013566801060862448:50001231000000:2800:BAA71B6493B58D067AF402D7D2925BF450C5EB9F1F5A54078EDDB84FE7F50607.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154942.81505336662131705468634392018432:50001231000000:2800:1EC9302D62AB9D9D4D04E29A1EE7F81003CA401856BE036410D3484619E7E86C.png) Not recommended (Display the enlarged image on the home page, with the image height exceeding 40% of the screen height.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154942.73651970067524964736401737787978:50001231000000:2800:0791A14157DC9B52711AD0D0625F618AEAC5E72DFE2399B0A0C400EFA6E04A1E.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154942.50079037726854240008864491440421:50001231000000:2800:180EB4771906F8A40BEFBDB64F0BC5EB442FDA0323756DB4D18AFCF5834B4697.png) Recommended (Display more images in a horizontally tiled manner on the details page.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154942.74162914559376017605640723212328:50001231000000:2800:DC3A8A48337C45F1E89DB0747C2E5796A22BB96F146CEBE9D85842B9BCD965B1.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154942.37407023643852438398867851449007:50001231000000:2800:EEF6706BA4C604B3D4CAC04A1FB8B38000E79A44B720335B03B791D7634C97B2.png) Don't (Display the enlarged image on the details page, with the image height exceeding 60% of the screen height.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154943.75024340279180535354345783522054:50001231000000:2800:D481049843804FD5887A38C3871900054991BA3C249A33C6A49C89E7764960C1.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154943.42437032481835231106648075264177:50001231000000:2800:C8ADE873C34DFFD9AEBBE597AB63F864D873E466CD2C2CE5FCED7982765AA299.png) Recommended (Display an image whose height does not exceed the screen height by default after it is touched.) |

#### Dialog Box

In application design, the dialog box is a common element, which can be used to display ads and many other types of content. It is recommended that the dialog box sizes on a foldable screen in unfolded and folded states be the same. If size change is necessary, make sure that the enlarged size is not greater than 1.2 times of the original size.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154943.60758831298196107078981723308898:50001231000000:2800:8B699B0BBAB73F35DE169308BE8412F238C311379A85BFF906295D1651E6712D.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154943.66366637316995058286347348750589:50001231000000:2800:7F78BF15652C03D0C7F5EBD0172635844E7996782E60F50D17F3A3B26C5BCFA8.png) Recommended (Keep the dialog box size unchanged.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154943.51961506413494326165826299299017:50001231000000:2800:C181C3E6E57519F7D936ABF79943684735017F04A133560CFF747041E1C21BBE.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154943.91677517546339396532151263819810:50001231000000:2800:585D552043512214E6A3EE6D7AC387B3EB678B9F0379E293764EE3101509226B.png) Not recommended (Enlarge the dialog box too much, causing incomplete dialog box display or inability to interact.) |

#### Other Components

For other UI elements (like buttons and text boxes), it is recommended that their heights in folded and unfolded states be adjusted according to the scaling ratio of the text size. Or, make sure that the increased height is at most 1.2 times greater than the original height. For the element width, design it according to the responsive design requirements of the element. Proportionally adjust the width of some elements (like buttons). Appropriately expand the width of some elements (like lists and text boxes), but make sure that the expanded width does not exceed the screen width.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154943.62817034846777398067035465377105:50001231000000:2800:5D73A6F30A2FC86DE966073E73178179CF4076E6781ABBAC3125FDC632F14A2F.png)

#### Opening-Closing Continuity

When switching between the folded and unfolded states, ensure that the page does not redirect and the focus remained.

#### Page Not Redirected

During the switch from the folded state to the unfolded state, issues that lead to a degraded user experience, such as page redirects, increased operation steps, and more complex interactions, should be avoided.

The original immersive experience of the application should be retained, and changes made to user experience and habits for the sake of content expansion or screen splitting should be avoided.

During switch between the folded and unfolded states, the continuity of the current task must be ensured. Tasks and related state before the switch can be saved and continued, or can be quickly restored, providing continuous user experience and avoiding exceptions such as crash and restart.

- The page content continuity must be supported during the switch between the folded and unfolded states.
- For pop-up layer components that can be closed by touching the surrounding blank area, such as dialog boxes and toasts, continuity during the switch is optional.
- For semi-modal components, the continuity must be supported during the switch between the folded and unfolded states.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154944.40041083086668279279760563860494:50001231000000:2800:FC282658EB9B070CC68763097B19B6D9ABE6F20A493C1522C80EA9C2886048B3.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154944.88182756013304023648528059452192:50001231000000:2800:812B62754C6D2E590B5B7761B61736E0B5137776C86A5F1858D5097CCDD3D17B.png) Recommended (Remain the shooting status and parameters unchanged.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154944.70354110835638351679361126857133:50001231000000:2800:173923A84C6AE15A0E41347F75508D07C43DA98C91784ABFFCB4F3B02D77FB6A.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154944.89582008927553562551763960032135:50001231000000:2800:0D3059C3D9403E1E3D7FB7178F4BDE0A9EB67F451807BEE6FECC3267B470A095.png) Recommended (Remain the reading focus unchanged.) |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154944.39610866062678943279521862233437:50001231000000:2800:5C4128509DDAECD55005BA24FF820F0748CDC02B91EDF59329576E2472209691.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154945.53864674477829968013675508321290:50001231000000:2800:8BFFF3F0DA980345184F89663815F658026021BB423A431FD75AE1D32A881110.png) Not recommended (Page redirected and task interrupted.) |

#### Focus Remained

When there is sufficient display content, the first complete information is used as the start position of the continuity. For example, widget 7 in the following figure is the start position of the continuity.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154945.49976130984808939187968960478460:50001231000000:2800:1CD801A658892EB32B3BACEAF2861F763A03D97DD033B1B3EEF211F5DDD41711.png)

When the displayed content is not enough for a full row, the first content in the current state is used as the starting row content of the other state.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154945.64358601371575517154867875086828:50001231000000:2800:3241A015BFCFFFACA563EC9EE0D869858EB6EB1B59B756BA31996AC458C116FA.png)

For content that can be horizontally swiped, during the switch between the unfolded and folded states, the first complete content on the left is used as the start position of another state.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154945.17662502521627580344907005943839:50001231000000:2800:20C2609724368AF1C4DDB9FF8CC48E550E51D543FB9709054AD4C1F1DB560EFE.png)

For content that can be horizontally swiped, when it is switched to another state and encounters end data, the right area is filled with content.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154945.02541745513007811525058852043773:50001231000000:2800:2848CD342E00F48FB35C2C2D2888024BFA6E85418DE8C50652F8169251EBF6DC.png)

#### Interaction Architecture

On a large-screen device, two pages are displayed at the same time, creating a new operation experience for users. If two pages in an application are associated with each other, you can combine them. It is essential to combine them in a proper way for different scenarios as needed. There are three types of composite pages: hierarchical relationship, principal-subordinate relationship, and parallel relationship.

#### Hierarchical Relationship

Hierarchical relationships fall into two types: multi-level and single-level. Two windows with the hierarchical relationship are the usually called split-view mode.

**Multi-Level**

The multi-level relationship has a complete multi-level structure, for example, complex system settings menus, portals with massive content (such as products on comprehensive e-commerce platforms, media resources like videos, images, and music, and massive news on news websites), and multi-level sub-pages.

The interaction logic of this relationship features the following:

Level-1 categories are generally displayed in a list, so that users can quickly obtain an overview of the entire structure.

Elements on the bottom-level list page are the minimum content elements, such as a single product, a single piece of media material, and a single piece of news, which enables users to easily access specific information and perform operations.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154946.50321304251394773449760143216838:50001231000000:2800:A277B6FAE6253A65F2B503FB275CA1EC6DF5E480DBBF6DAC0AF71FB2C0D169D7.png)

Example of a multi-level hierarchical relationship

**Single-Level**

A single-level structure is generally presented in the form of "list + details". Each element in the list is an end element, and there is no level-2 category list in the element. This structure is applicable to content element lists such as emails, messages, and memos. The interaction logic of this relationship features the following:

The list contains only independent elements with no sublist, and the content attributes on the left and right are fixed, which helps reduce user confusion.

Users can touch an item on the left to have the details displayed on the right.

Through doing so, users can quickly switch between items.

#### Principal-Subordinate Relationship

In a principal-subordinate relationship, the principal page on one side provides an immersive scene, while the subordinate page on the other side displays information such as comments, discussions, and references. The principal-subordinate relationship can be formed into the left-right or top-bottom structure based on the immersive content.

The interaction logic of this relationship features the following:

The two pages are independent of each other but there is an obvious principal and subordinate relationship.

The subordinate side depends on the principal side, and cannot exist independently when the principle side is closed or switched.

The content display on the principal side shall remain undisturbed and uninterrupted, providing an optimal immersive experience.

Users should be able to scroll and view the content presented on the subordinate side. This mode is applicable to information flow, in which users can participate.

The principal-subordinate relationship has the following information architecture styles for different scenarios.

**Floating Panel**

By default, subordinate information is displayed on a floating panel, which is triggered by a specific button or gesture interaction. Subordinate information is generally used as a filter item or more menu items of principal information, without affecting the display of principal information.

Example of using the floating panel in a short video application

Example of using the floating panel in a navigation application (After a foldable screen is unfolded, the floating panel is not stretched, avoiding blocking the main information at the bottom.)

**Sidebar**

By default, subordinate information is displayed on a sidebar, revealing the affiliation through the window size and visual effects. The subordinate page will not influence the information displayed on the principal page, and users can quickly view the content and perform operations on both sides.

Example of using the sidebar in a short video application

#### Parallel Relationship

In a parallel relationship, the content on both sides of the screen is equally important. The content on both sides can be of the same or different types.

For example, when a user compares two similar products in a shopping application, the content on both sides is of the same type. When a user is talking to a merchant on one side and the product is displayed on the other side, the content on both sides is of different types.

The parallel relationship makes product comparison easier and interaction more efficient. In this combination, there is no principal-subordinate relationship between the left and right pages, and the split view has a ratio of 1:1.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154946.26862077478560106084382932036966:50001231000000:2800:B7C6ED4A9F663CC034DD1839F2677A864927212DA2AEDAB5C0747FFC519FD6B9.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154946.46879214287688184459782530812436:50001231000000:2800:D9F233A2E4AE32C277BD15EBCCB5E3B319B514B84FD0BF194EAC81F5B11EEFF0.png) |
| **Same content type** The layouts on both sides are the same, and section content also bears a parallel relationship. | **Different content types** The layout and content on both sides are different, but they are correlated. |

#### Responsive Layout

As screen sizes evolve, the UI displays more information. Common responsive layout modes include: relative stretching, relative scaling, extended layout, orientation layout, repetition layout, and waterfall layout.

#### Relative Stretching

Layout features: The display width of an element on a page is not fixed. Instead, the start and end positions of the element are determined based on a reference object. When the size of the display area changes, the display width of the element changes accordingly.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154946.40074863736168669767405253937621:50001231000000:2800:66763D1003DF2B564AB89DFE01E968E8168E50402BF0670E07D8DDB0269DB9E4.png)

#### Relative Scaling

Layout features: The display size of an element in a layout is not fixed. Instead, the width or height of the element is determined based on a reference object. When the display size of the layout changes, the element size changes accordingly.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154946.23986008189536950122641752454735:50001231000000:2800:A8E3782A9A65C30D62F1DE2699DDA99800C10B50D70CC01E01E2606BEB8296E7.png)

#### Extended Layout

Layout features: When the elements in a component are horizontally arranged and the distance between elements is fixed, the number of elements that can be displayed changes with the display width.

Application scenario: This layout is applicable to the content-intensive screen, where the information architecture of a single-page screen is flat, and the content elements are in a single-layer list or group list structure, for example, the home screen of a portal.

Adaptation rules: Make the onscreen element size or spacing unchanged, and display more elements in the horizontal direction based on the increased screen width.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154947.62767336342999215720432474332304:50001231000000:2800:F948F4A8438AD79F1BCD8963533A13A93656567D62E6799C62757A40818E8B0D.png)

#### Orientation Layout

Layout features: Elements are arranged vertically or horizontally based on the width of the display area.

Application scenario: This layout is applicable to pages with fewer levels in information architecture, such as the home page of a portal and a details page.

Adaptation rules: Check whether the aspect ratio of the layout is obvious, that is, whether it is greater than 4:3. Then, check the width to determine whether multiple elements can fit in. If yes, use the left-right layout. Otherwise, use the top-down layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154947.45455811798240447736285601334916:50001231000000:2800:CB09CA2A56F7C62887CCAD8EA95C1CB4B142481C65ADA95718E7019BC3B8746D.png)

#### Repetition Layout

Layout features: The components with the same attributes are rearranged horizontally in parallel.

Application scenario: This layout is applicable to content-based operation lists, for example, playlists and application list.

Adaptation rules: The width rule of a single element can be defined. As the screen width changes, the number of repeatable elements is automatically calculated. When the width condition is met, the elements are arranged horizontally.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154947.79362378384050851043777775980673:50001231000000:2800:0DB1B53C15F5229263799E74136F78122B1E6F348696260A5BB13CACC83AE1D5.png)

#### Waterfall Layout

Layout features: The waterfall layout extends the original single-column vertical layout to the double-column or multi-column vertical layout.

Application scenario: This layout is applicable to the scenario where content is displayed on widgets. More content can be displayed on the screen through horizontal and vertical expansion of widgets.

Adaptation rules: The width rule of a single component can be defined. As the screen width changes, the number of repeatable widgets can be automatically calculated. When conditions are met, more elements can be arranged horizontally.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154947.45494543369180277874073183757151:50001231000000:2800:62FF2506FE8467C3A59490E2634C118EA4B6F51E6D4035F65D20295C7EA08D9A.png)

#### Layout & Interaction Innovation

Based on six dynamic layout rules, three dual-page interaction architecture rules, and multi-window interaction rules, a variety of innovative layout styles and interaction designs can be implemented on foldable screens. Typical reference paradigms are as follows:

- Split-view layout
- Orientation layout
- Repetition layout
- Waterfall & grid layout
- Temporary dual-window display

#### Split-View Layout

Split-view is a hierarchical layout with left and right views on a screen. It aims to provide a better display effect for a wide-screen device and improve task processing efficiency. This layout is especially suitable for the unfolded state of applications such as File Manager, Contacts, Settings, and Notepad.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154948.19810766318267697350896839901056:50001231000000:2800:4D7B48B96518F2A94EED00E795E64F7CA66C29A284E40894DD91F8BE9AE0590C.png)

Example of the split-view layout of Notepad

#### Orientation Layout

The layout of the foldable screen device is adjusted from the folded state to the unfolded state, so that a movement change of the layout can be implemented, thereby improving reading comfort and browsing efficiency. The following are four common orientation layouts.

**Paradigm 1: Layout adjustment that integrates content on different pages into a single page.**

**Commenting while viewing**

When reading, the detailed content of the article and the comment list are displayed simultaneously in the unfolded state, allowing users to view comments while reading the article.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154948.41211251267892979317293894220128:50001231000000:2800:01599655FC266815D4040D500E3BECD99A33DE19F995B633DDF7F493D5D1FCA6.png)

Example of allowing users to view news and comments at the same time

**Paradigm 2: Orientation layout that changes the content of the same page from a top-bottom structure to a left-right structure.**

**Magazine layout**

This paradigm is often used in the orientation layouts of images and text in a reading scenario. This not only solves the problem of oversized images, but also brings better visual effects through magazine layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154948.55035261196596646365367984046352:50001231000000:2800:79B4D4A64381AE4AE986F47D93E48DD6DD486CA6D5E82F30BA6FDE303B21CF36.png)

Example of orientation layout that changes the news content of the same page from a top-bottom structure to a left-right structure.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154948.87857165473640662121914800534880:50001231000000:2800:099C6B66556D383BFDE3464B871935B8B85D4C5E515D94D0B082E610A9C375ED.png)

Example of orientation layout that changes the life service content of the same page from a top-bottom structure to a left-right structure.

**Paradigm 3: Orientation layout that changes the content with a hierarchical structure to a left-right structure.**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154949.77568597549667439367806215641115:50001231000000:2800:6FA6520A31ADD325D117F2F0BA072C80B28AFDB32D94B9ACDF9F76553FA506DF.png)

Example of orientation layout that changes the home page content with a hierarchical structure to a left-right structure.

**Paradigm 4: Orientation layout that reduces the interference of secondary information to core information in the unfolded state.**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154949.62830609860256753995136202285833:50001231000000:2800:E4AF458FAB9E58F0AA313D7EC6D4CB957E7EEA4295A26F708B3CC929AC7BB89D.png)

Example of orientation layout that moves bullet screens and operation buttons to the surrounding idle areas during video playback.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154949.63408119978206221151581003558730:50001231000000:2800:CB83AB3C550039C652D7F6E99983FF39A3EF2B7E8F2E3B7AFF5F99B625C8C76B.png)

Example of orientation layout that moves participant information from the bottom to the side in the unfolded state during a multi-party video call, reducing blocking of video images.

#### Repetition Layout

On a foldable device, when the device is unfolded, the list and widgets on the page can be displayed horizontally through repetition layout to display more information, improving the page browsing efficiency and avoiding information sparseness.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154949.60232255665312762402092784054637:50001231000000:2800:D49499A107E17ECE069D488DE73D40B2DE0A1521C801BF86CE4F7B6DD4039B58.png)

Example of repetition layout for a list in the unfolded state.

When the repetition layout is used in the unfolded state, the content is generally arranged in a Z-shape from left to right.

Video example of repetition layout for a widget in the unfolded state.

#### Waterfall & Grid Layout

The waterfall layout is suitable for the widget structure. Single-column widgets in the folded state are displayed as double-column widgets in the unfolded state, forming a well-arranged waterfall layout. It can effectively improve the browsing efficiency and enhance visualization effect.

Example of waterfall layout for widgets on the news home page.

The waterfall layout is similar to the repetition layout of widgets. The content is arranged in a Z-shaped shape from left to right, and the heights of widgets can be different.

Example of waterfall layout for video widgets changed from the folded state to the unfolded state.

For grid layout applications, it is recommended that more columns be displayed from the folded to unfolded state. Generally, the best effect is to display three columns horizontally in the unfolded state.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154950.45160241903534105456877069604828:50001231000000:2800:FA3466445A9430CC9F5BF3F33BE787D0260AE6E6E4D105EFE3C7FD78DC4C45C6.png)

Example of grid layout that increases the number of columns from the folded state to the unfolded state.

For pages in the waterfall layout or grid layout, it is advised to adjust the layout by zooming in or out with two fingers to meet the different requirements of different users, such as efficient browsing or large image browsing.

Video example of grid layout adjustment with two fingers.

#### Temporary Dual-Window Display

In video playback or shopping scenarios, temporary dual windows are usually used to implement the experience of "commenting while watching" or "buying while viewing".

**Commenting while watching**

When playing a video, a user can touch the comment button to leave sufficient space for comments without affecting core tasks such as video playback. In this way, the user can watch the video and write comments at the same time.

Example of temporary dual-window display: When watching a video, users can touch the view comments button to push the core content to the left, and comment information is displayed in the right window.

Example of temporary dual-window display: When playing a video, users can touch the comment button to push the core content upwards and shrink the core content, and enter comments in the temporary window at the bottom.

On the video details page where both the video and comments are displayed, it is advised to drag the comment area up or down to adjust the comment area size.

Example of temporary dual-window display: Users can drag the comment title area upward to push the video content upward and zoom out, leaving a larger area for displaying comments.

**Buying while viewing**

In an e-commerce or life service application, it is often necessary to communicate with a merchant while browsing product information. Temporary dual windows may be used to implement experience of communicating with the merchant while browsing product information.

Example of temporary dual-window that allows users to communicate with merchants during shopping.

When playing a video or reading text, if a shopping scenario arises, the shopping process can be completed through a temporary dual-window to ensure that the main task is not interrupted.

Example of users completing shopping and payment through a temporary dual-window when watching live streaming.

#### Multi-Window Interaction

Foldable phones naturally have the advantage of multi-window adaptation due to their large-screen feature. This multi-window interaction manner can significantly improve information processing efficiency, and is particularly applicable to a scenario in which multiple tasks need to be processed at the same time. By making full use of screen space, users can achieve efficient collaboration across multiple tasks, thereby significantly improving work efficiency.

#### Floating Window

Display tasks that need to be used temporarily in a floating window and display tasks that need to be used for a long time in full screen. This enables short-term parallel processing of tasks or quick task handling, thereby facilitating the management of temporary tasks.

Example of floating window display for quick payment, avoiding page redirection.

#### Split Screen

The split-screen feature is suitable for multitasking scenarios where two applications need to run at the same time. It supports two styles: left-right split-screen and top-bottom split-screen. It provides efficient parallel task experience without obstacles on large-sized devices. For example, users can compare prices while shopping, chat while watching videos, and take notes while learning from videos.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154950.89204061519516288527630021435941:50001231000000:2800:F936486D07C440E19BD343032C23D68DCFD1DFF7DA1CB4B7E343ABE58B9EDE9B.png)

Example of split-screen chatting while watching videos.

#### Cross-Screen Drag-and-Drop

After a screen is split or a floating window is displayed, a user can drag the content out of one window and drop it to another window. This feature supports cross-application content transfer. For example, it allows dragging and dropping text, images, videos, or links from one window to another, enabling efficient content interaction and improving multitasking efficiency and flexibility.

#### Semi-Folded State

Foldable devices support a unique semi-folded state, in which the device is placed on the table after being folded in half, providing a convenient hands-free experience. The semi-folded state is suitable for scenarios that do not require frequent interaction, such as watching videos, making video calls, taking photos, and listening to music.

#### Semi-Folded State Adaptation

When the device is held or placed in the semi-folded state, the most comfortable-to-operate region is in the lower half screen, and the viewing angle of the upper half screen is more user-friendly.

Based on the interaction difficulty, the device screen can be divided into the following four regions:

1. Easy-to-operate region: This region is stable and comfortable for finger interaction, in which key components such as buttons and drag bars are placed.

2. Not-easy-to-operate region: This region is not easy to reach, requiring finger extension or holding gesture changes.

3. Difficult-to-operate/Display region: In this region, performing touchscreen interaction easily causes device instability. Therefore, instead of presenting interaction components, this region generally serves as a display region to present browsing content, such as images and videos.

4. Unavailable-to-operate region: This region is generally the semi-folded angle region, in which the operation precision is low and the displayed content is easy to distort. Therefore, do not place interaction components or display important information in this region. You are advised to reserve a blank area between the upper and lower screens.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154950.47965306488884680646528287035387:50001231000000:2800:A1CB235F3A528EFDE41CB1760A8C488619761C73AB67C6BCDCBFBA07E2D39046.png) Holding the device with both hands in the semi-folded state | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154950.44451472652175296703010340137640:50001231000000:2800:734069EF89F2CC6DD0D34B2BE91D887CB72C3C91741E7266559FC736DF02337E.png) Placing the half-folded device in the semi-folded state |

#### Crease Avoidance Specifications in the Semi-Folded State

In the semi-folded state, it is difficult for users to operate the bending area in the middle and the displayed content may be distorted. Therefore, avoid placing contents in the crease avoidance area. It is recommended that the content on the upper half screen be kept away from 16 vp (3 mm) from the middle line upward, and the content on the lower half screen be kept away from 40 vp (7 mm) from the middle line downward.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154950.63274403505429659722190428721451:50001231000000:2800:BF401FC5071188C0A9B5FDBBF02C3135855ABF1953801693D01ED9ED799C0FC5.png)

#### Typical Semi-Folded State Adaptation Cases

The UI layout should be automatically adjusted in the semi-folded state. That is, the browsing content is moved upward and displayed on the upper half screen, and the operation components are moved downward and displayed on the lower half screen, which facilitates more comfortable and efficient user experience.

**Video calls**

In the semi-folded state, the upper half of the screen displays the call page, and the lower half of the screen displays the operation buttons.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154950.58315098666675042036162202843484:50001231000000:2800:82A2C2E68C87A910FBDC02639E01913B9DD01BE7311185A40F9EAB368F2E8DD5.png)

**Videos**

In the semi-folded state, the upper half of the screen displays the video image, and the lower half of the screen displays the video-related operation buttons or surrounding information.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154951.96217259052904453141241931652753:50001231000000:2800:C9999D2D6B3A156DFEA90A694F03DA9C0A695FE7AD6A5F4EE4F36203B238174F.png)

**Short videos**

In the semi-folded state, the upper half of the screen displays content such as profiles, comments, and videos, while the lower half shows operation widgets like input boxes. Short video applications often require gestures to quickly switch between videos. It is recommended that the lower half of the screen support horizontal swiping to switch between videos.

Example of watching a short video in the semi-folded state

**Fitness videos**

In the semi-folded state, the upper half of the screen displays the video, while the lower half shows operation widgets like the play/pause and switch buttons.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154951.01990481545468916795170431239394:50001231000000:2800:1BFE3C37718509DA18B317FAC69CEFB76EB8B8C8C7A5A40E4E5CA335A36DEE7D.png)

Example of watching a fitness video in the semi-folded state

**Photo shoot**

In the semi-folded state, the upper half screen displays a viewfinder image, and the lower half screen displays operation functions such as a viewfinder mode and a shooting parameter control button.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154951.74115550607744925245009349771564:50001231000000:2800:6F3CFE9629AADB5136D8FA4741DF2E563EC88846CB86FE0E3B06CC85369FABA6.png)

Example of taking a photo in the semi-folded state

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154951.98789123720753451663511912647621:50001231000000:2800:7E35CEFC2A7827C1D4F10CBF75DB2DEE68E031798A5CA3157FC651A3F559CE06.png)

Example of recording a video in the semi-folded state

**Audio playback**

In the semi-folded state, the upper half screen displays the album cover, lyrics, and music MVs, and the lower half screen displays audio playback control function.

Example of playing music in the semi-folded state

**Component adaptation - dialog box**

In the semi-folded state, if an operation component such as a dialog box within an application is triggered, display the component in the lower half screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154952.81431439736533059799886189406685:50001231000000:2800:28F2C0D8885DF2CD8DD071535F45BA02A2C8EE05D15C6D7871F640862826221B.png)

**Menu**

If a menu is displayed in the same position as the trigger button, the menu height automatically adapts to the screen height.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154952.82831438674567475999850225287103:50001231000000:2800:0B1E396323DF10FA9927404FDF425B15768EC4F48A3FB4982ECA734322C4B245.png)

**Input dialog box**

Avoid displaying the text box in the crease avoidance area when the phone is in the semi-folded state.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154952.94592007791358099547716166694940:50001231000000:2800:818308C9764745C8DDA572ADFB31C54BF9F3CF6F11DD5219E36463EBFE0872DC.png)

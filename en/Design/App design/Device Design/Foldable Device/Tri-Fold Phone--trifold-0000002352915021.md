---
title: "Tri-Fold Phone"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/trifold-0000002352915021
fileName: trifold-0000002352915021
lang: en
section: "Design > App design > Device Design > Foldable Device"
updated: "2026-02-13 07:49:57"
---
# Tri-Fold Phone

#### Overview

A tri-fold phone is a device with a special form. It is a handy, versatile tool that redefines what a smartphone can do, by supporting seamless switching between Single screen, Dual screen, and Triple screen. A tri-fold phone has a larger screen and more flexible forms, bringing optimal and efficient user experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154955.78824838871675841048028794182631:50001231000000:2800:9FF8FC0CDDEF50649069446977A8FE8CB06C86255D52BD6C7666AB3DD6EA82A1.png)

#### Basic Requirements

#### Screen orientation adaptation

The landscape/portrait aspect ratio of a tri-fold phone varies in Triple screen mode. To ensure a smooth user experience, it is recommended that the application be adapted to the landscape and portrait layouts to achieve seamless handover between different screen orientations. During adaptation, avoid the following issues: the application interface not filling the screen, forced portrait orientation, excessive white space, and disproportionate scaling of page elements.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154955.57534579623598973155414329656166:50001231000000:2800:4DFDC6027C683BFD32C0C78FABFD2C983C3CE72261658E517157047E65FF5B58.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154955.05721113763953577615533090968566:50001231000000:2800:65A85F53CCC715EA0270E7EBDAAE9EC6CB5DFCC1846F950F615BA23C35C472C8.png)

Recommended: responsive layout of landscape and portrait modes in different forms

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154955.93545152646278614245963104802585:50001231000000:2800:54A754B573684F81241A0EB0C86C0A99E6B65DC47AB21C5B7DEB11DDE078FEF6.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154955.47554090828922717363809071057950:50001231000000:2800:A9B69564652FC33657B1639E5672FB445723AA017084780D21B764F15A035E3F.png)

Not recommended

#### Finger-Following Interaction

**Follow-up pop-up box**

To minimize lengthy user operation paths, position a follow-up pop-up box closer to the hand for quicker user interaction in both Dual screen and Triple screen modes. For details about the specifications of the follow-up pop-up box, see [Dialog Box Layout Principles](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/dialog-0000001957012569#section5639104752013).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154955.48873523599919180407355781677443:50001231000000:2800:197759CBA5D509F0E6C7A8E5AA1F70EF268646B1F5787D521840099BB21D6979.png)

**Follow-up sheet**

In Single screen mode, the sheet usually pops up from the bottom of the screen. In Dual screen mode, it is recommended that the sheet be displayed in the middle. In Triple screen mode, the follow-up sheet or the center sheet can be displayed, depending on service requirements.

For details about the specifications of the follow-up sheet, see [Proportion and Display Layout of the Sheet](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/bindsheet-0000001956852753).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154955.73624475315664677735280340104617:50001231000000:2800:68345E7048E645A4A9AA4AF80DB567B61C715B3D75AE2D2E32AC79A8A691F4D9.png)

#### Continuity During Switch Between Folding States

When switching between the Single screen, Dual screen, and Triple screen modes, ensure that the page does not redirect and the focus remained.

#### Page Not Redirected

During the folding and unfolding of a tri-fold device, the continuity of the current task must be ensured. Experience deterioration such as page redirection, increased operation steps, and more complex operations should be avoided. In addition, the task status must be saved and quickly restored.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154955.92506179931524136548974604212487:50001231000000:2800:501472FF2AEA0789E2F74E95B7B3B2BC240AF73E5D8A17B5B16F3ECFB0317A4F.png)

#### Focus Remained

Make sure that the focus area of the content and images browsed by the user are visually stable and the focus does not deviate.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154956.38206693380316538013885662950724:50001231000000:2800:BD5530A5157EC64F48A5557D0D4ECCCA8DCD58CF8C1AD988B99B9990FFBEC089.png)

#### Application Architecture and Application Navigation

#### Navigation Bar

To improve the interaction usability of the device in large-screen mode, it is recommended that you use the side tabs in Triple screen landscape mode and move the bottom tabs to the left based on orientation layout. The navigation options of the side tabs are the same as those of the bottom tabs and are applicable to content apps with simple navigation structures.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154956.91609485679975191327366961707605:50001231000000:2800:C9486A51D902EE34793C80C363CE57C7F1F0AEB2158889B03E393567C7E69CCB.png)

#### Dual-Column

Split-view layout provides a better display effect for a wide-screen device and helps users handle tasks more efficiently. Tri-fold phones keep the split-view layout during folding and unfolding, and the windows on both sides are arranged based on grids. The screen in Triple screen mode is wide. It is recommended that you calculate the width of the content area after subtracting the width of the side navigation bar from the screen width. For details, see [Split-View Layout](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-structure-0000001748539684#section194871434192212).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154956.51001868158527574544084170256696:50001231000000:2800:55CF785F6590480E3BA1B036A0E0A1966F016A9AB56E1A048005B121D66E865C.png)

#### Triple-Column

The Triple screen mode supports triple-column layout. The original parent-child hierarchical pages can be split and displayed in parallel. In this way, the side navigation bar can be fully expanded, making full use of the screen space. In Dual screen or Single screen mode, the navigation bar is collapsed to the navigation button. After you tap the navigation bar, a floating navigation panel will display. For details, see [Responsive Application Architecture](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-structure-0000001748539684).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154956.17182776495603234142990342085356:50001231000000:2800:9C2D3EB586BBAEBD18C9D056A76BC2BB5A9AEAD7FF6D35B25DA53A0C12AE6380.png)

#### Responsive Layout

#### Repetition Layout

To avoid too monotonous structure and too little information, use the repetition layout to improve the page browsing comfort and usage efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154956.81860699798264345604460177775909:50001231000000:2800:2669B11E3AD47923DEFA763EE2C680DC3A75F2A29F3A82FE5C9004D20B524A13.png)

#### Extended Layout

On a wide-screen device, use the extended layout and properly transform and adaptively crop the layout based on the physical size of the device to ensure better display effect.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154956.11723264291880737069203226485534:50001231000000:2800:D5E3DF5E9B435448B9D2C1A2AE0BAAB6B18E87ADE6B0348C0CCE29EC877747E6.png)

#### Orientation Layout

To take advantage of the screen width and avoid monotonous horizontal extension of content in wide-screen mode, use the orientation layout to change the up-down structure to the left-right structure.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154956.31260099080943386379482448198285:50001231000000:2800:6777885F1EE7C3D0C69AA125D04E7690399FA7B391C9653E8EACC07567248E79.png)

For details, see [Responsive Layout Methods](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449).

#### High-Value Scenarios

#### Commenting While Viewing

To make better use of the screen space of tri-fold phones, it is recommended that the comment area be moved to the right in Dual screen and Triple screen modes to enable commenting while viewing. This layout applies to scenarios such as audio and video entertainment, news reading, and image and text notes.

**Video and Music Applications**

When watching short videos, the comment area pops up from the bottom of the screen in Single screen mode. In Dual screen mode and Triple screen mode, it is recommended that the comment area be expanded from the right to enable commenting while viewing. This could avoid affecting the video watching experience and improve the user experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154956.29574067878064916059241193803355:50001231000000:2800:35BC7A37C20F009E7E35357F0CB609AE6F3821EEA4AB8083670316ABB580A64C.png)

**News**

To ensure immersive reading experience, news details are displayed in full screen by default. Users can also manually switch the layout and move the comment area to the right to enable commenting while viewing. For details, see [News and Reading Applications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples4-0000001746657290).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154956.81160191770438329166300394164591:50001231000000:2800:753F3B1039C3126F3B684974EB726B562807227610E2D85B6EE77963AC9CFA96.png)

**Image and Text Notes**

Orientation layout is recommended for displaying notes in Dual screen and Triple screen modes: Move the text to the right of the picture for side-by-side note viewing. In Dual screen mode, we recommend the 6:4 ratio of the image and text area widths. In Triple screen mode, we recommend the 1:1 ratio.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154957.77249046538815398379518618652504:50001231000000:2800:E009A650DD86D9BCB41E2DD5D34D31C61143AEC8120C8B8940C5CE00C02C5907.png)

#### Value-added Experience

**Free Multi-Window**

Free Multi-Window is available on a tri-fold phone in Triple screen mode. Multiple application windows can be opened at the same time, and users can adjust the size, position, and stacking level of each window as needed, achieving efficient multitasking. The application window can be adjusted between the minimum level and full screen. For details, see [Tablet Free Windows](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/pad-0000001823654157#section1768267204717).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154957.05815055738603902462756337845283:50001231000000:2800:4DBCD2F9F4864271FDE07918D85909FDBCDCAE5F4D8E43B27802F1010FA70AB5.png)

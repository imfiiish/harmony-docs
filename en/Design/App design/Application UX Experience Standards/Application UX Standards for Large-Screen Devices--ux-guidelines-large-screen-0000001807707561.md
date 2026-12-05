---
title: "Application UX Standards for Large-Screen Devices"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-large-screen-0000001807707561
fileName: ux-guidelines-large-screen-0000001807707561
lang: en
section: "Design > App design > Application UX Experience Standards"
updated: "2026-11-13 13:07:11"
---
# Application UX Standards for Large-Screen Devices

#### Function Integrity

3.1.1 Screen Orientation Adaptation

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.1.1 | Screen orientation adaptation |
| Standard Description | The application can be switched between landscape and portrait display modes on unfolded foldables and tablets. If the screen aspect ratio is close to 1:1, the landscape and portrait layouts must be the same. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/S4HgRNHmRWaaQDFN6HKeGg/en-us_image_0000001953748345.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=15747BA4C48BBE16C3048F9A2D4A24175CF10D8C9F6B81E7210A047B96148206) Example of adapting to the landscape responsive layout of a foldable device ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/M-S1PLGoRhaIsgewniHCnw/en-us_image_0000001953868313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=4979573EA584A0654C22B75897A8B4986804FDC4E3BCDFAA2AE14B277140635D) Example of adapting to the landscape responsive layout of a tablet ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/W8XeaUBITwGr9Gn70hd--w/en-us_image_0000001953748797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=96842CB2C1F3AC47BBC24311E37715286B4C6DDDC0133E94BFFA563DE54A8FF2) Example of the same landscape/portrait layout of a device with the screen aspect ratio close to 1:1 |  |
| Test Method | Rotate the device and observe the rotation process and the screen layout. |  |
| Determination Criteria | The application must be adapted to the landscape display mode and can be switched smoothly between the landscape and portrait modes without frame freezing. For devices with the screen aspect ratio close to 1:1, the landscape-mode and portrait-mode layouts are normal and consistent. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability |  |  |

3.1.2 Multi-window Adaptation

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.1.2 | Multi-window adaptation |
| Standard Description | The application needs to adapt to vertical floating windows as well as horizontal and vertical split-screen modes, with great adaptation effects and entire-process interactivity. For example, in the vertical split-screen mode, issues such as a dialog box being too large to be closed, resulting in interrupted interactions, should be avoided; also, problems like overly large content display that leads to low interaction efficiency and a poor browsing experience should be prevented. Video and game applications need to adapt to horizontal floating windows. The application needs to adapt to resizable floating windows on a tablet, ensuring that the application content is properly displayed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/yCBjQUQmSDKYZrFzykD-WA/en-us_image_0000001926724220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=56FBACC4E7ACE502FF49B538678B40D835A9D52BBB7DC9C07E8890853C66D1A1) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/myj9woa1Q4KyBei7yZlYzw/en-us_image_0000001956261365.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=C433ACB2E065DB5D9FF823361BC523D7ED242584700D07760503C91F8D75D6A1) Examples of adapting to vertical floating windows, horizontal floating windows, vertical split screens, and horizontal split screens |  |
| Test Method | Enable the floating window and split-screen modes on the device, and check whether the multi-window function can be triggered, whether the multi-window display layout is normal, and whether the application is running properly. |  |
| Determination Criteria | The floating window and split-screen modes can be enabled on the device. The layout of the floating window or split-screen modes functions as intended without any exceptions such as frame freezing, crash, screen flickering, deformation, or misplacement. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about floating windows, see [Developing Application Windows (Stage Model)](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-application-window). 2. For details about the split-screen mode, see [Product Details Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section112893356386). |  |

#### Reasonable and Visually Appealing Layout

3.2.1 Reasonable Layout

3.2.1.1 Basic Layout Requirements

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.1 | Basic layout requirements |
| Standard Description | When a foldable device is in the folded/unfolded state or switched between landscape and portrait modes, the UI elements such as images and videos in the application cannot be misplaced, truncated, deformed, or blurred. |  |
| Test Method | Check the display effect of the application on a large-screen device (including foldables or tablets). |  |
| Determination Criteria | The application UI layout functions as intended with the key information displayed properly and the UI elements such as images and videos should not be misplaced, truncated, deformed, or blurred. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about subscribing to folding status change events, see [display.on('foldStatusChange')10+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayonfoldstatuschange10). |  |

3.2.1.2 Appropriately Sized Icon and Text

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.2 | Appropriately sized icon and font |
| Standard Description | Suggestions on the text/icon physical size: (Recommended) On unfolded bi-folds and tri-folds, text and icons are 1 to 1.2 times the size used in the folded state. (Recommended) On tablets, text and icons are 1 to 1.5 times the size used on bar phones. (Mandatory) The maximum scaling factor for text and icons must not exceed 1.2 (foldables) or 1.5 times (tablets). To avoid information overcrowding, limit the number of icons in a single row as follows: 1. (Recommended) No more than eight icons are displayed per row on unfolded bi-folds in landscape/portrait mode, dual-screen tri-folds in landscape/portrait mode, triple-screen tri-folds in portrait mode, and tablets in portrait mode. 2. (Recommended) No more than 13 icons are displayed per row on triple-screen tri-folds in landscape mode and tablets in landscape mode. 3. (Recommended) No more than 12 icons are displayed per row on Visions. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/fE33h9YDRW6tjBxUHPNNWg/en-us_image_0000002360929497.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=706F2A63B6FEF7F4EDCBA57A053D586566A72B984F6C9ABA35990705EEEFC8A9) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/kp2BCkWdS0Ke9BdRVOa4Zw/en-us_image_0000002326931038.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=215ED8095D3CD1E3F8C7418A6E13CBA8E9C2FB328639DC0EB5518897591B2C7C) Recommended (evenly enlarging the icon spacing + orientation layout) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/7sgh6KFQQY-XqKF6UGj8vA/en-us_image_0000002327090894.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=22A706904C9CEA426318E5989A294650330670F6113E9852CCA16C4744F1EA52) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/QkYEfUsOQtu-D4MEPJK0ZA/en-us_image_0000002361009337.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE319A22B0166156682F7F6BDFE419C6D186302A1E1DF9D480BA48040AD1CFC7) Not recommended (excessive information density) |  |
| Test Method | Observe and obtain the font/icon size and display effects on a foldable device in both the folded and unfolded states, as well as on a device in both landscape and portrait modes. |  |
| Determination Criteria | The font/icon size and number of icons on a foldable device in the unfolded state do not exceed the specified thresholds. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about the icon size, see [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size). 2. For details about the font size, see [fontSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#fontsize). |  |

3.2.1.3 Appropriately Sized Dialog Boxes

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.3 | Appropriately sized dialog boxes |
| Standard Description | (Recommended) On unfolded bi-folds and tri-folds, the height of the dialog box is 1 to 1.2 times that of the folded state. On widescreen foldables, the height of the dialog box is less than 90% of the available vertical space (screen height minus the height of the status bar and navigation bar). (Recommended) On tablets, the height of the dialog box is 1 to 1.2 times that of bar phones. The minimum size of a dialog box on PCs is not smaller than 360 vp × 240 vp, and the maximum size is not greater than the size of the current application window. The width of a dialog box on Visions is less than 36% of the total screen width, and its height is less than 80% of the total screen height. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/rVRo0ZheRyC8geYThUGfJA/en-us_image_0000002360929509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C33609B10DE4AE57E7F0C7DB27CAA2FDD195CD2C26682AC75F0974EE70DF910) Example of dialog boxes with a moderate size |  |
| Test Method | Observe and obtain the dialog box size on a foldable device in both the folded and unfolded states, as well as on a device in both landscape and portrait modes. |  |
| Determination Criteria | 1. The height of a dialog box on a foldable device in the unfolded state or a tablet is 1 to 1.2 times that on a foldable device in the folded state or a bar phone. 2. The size of a dialog box on a PC is not smaller than 360 vp × 240 vp and not greater than the size of the current application window. 3. The width and height of a dialog box on a Vision do not exceed the percentage thresholds relative to the total screen width and height. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about how to check the current folding status, see [display.on('foldStatusChange')10+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayonfoldstatuschange10). 2. For details about how to set the size of a custom dialog box, see [CustomDialogControllerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontrolleroptions). |  |

3.2.1.4 Appropriate Information Density for Grid Images

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.4 | Appropriate information density for grid images |
| Standard Description | Requirements on the height of grid image components (relative to screen height): (Mandatory) For both grid and waterfall layouts, the height of a single image row must be constrained between 10% and 50% of the screen height. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/jNyBZ71WTKivG4nKW2bTww/en-us_image_0000001807707581.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5A654420908EFFAC3309116F61A8963025F62F8E905280399C59A6D748C7C4D) Example of wide grids ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/H_piJXU0RXaNily3rpKYjg/en-us_image_0000001956157537.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=10AFA73CEF9954385063B6B496BC635DC7D379B0FC41D1CA03908107A46A63EA) Example of aggregated grid images used as thumbnails in content streams |  |
| Test Method | Observe and obtain the proportion of components on a large-screen device (including foldables or tablets). |  |
| Determination Criteria | The component proportion meets the requirements. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about the common size, see [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size). 2. For details about the number of rows and columns in a grid, see [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) and [Recommended Videos](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#en-us_topic_0000001744653537_li19261618201020). |  |

3.2.1.5 Appropriate Information Density for Single Images

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.5 | Appropriate information density for single images |
| Standard Description | Requirements on the proportion of large single-image components (component height/screen height): 1. (Mandatory) For a single image or carousel card that spans the full width of the content area, its height must not exceed 50% of the screen height. 2. (Recommended) For an immersive single image that extends to the window edges, its height should not exceed 60% of the screen height. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/X-uxHps7TzWLkFtmgNSJyw/en-us_image_0000001926874316.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CCDD64A0512E632F968FDF83BAAA2ACFBAD10E5BF75079274BC2460DE5E46E7) Example of widget ad images ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/LYYW9lgHSna6OYev2WKCwg/en-us_image_0000001926715068.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=1583CF8FCECA6ED83FF6119CB699A13DDC8B6E5F267DE684E5EB1C1B312456DC) Example of immersive ad images |  |
| Test Method | On a large-screen device (foldable device or tablet), observe and obtain the proportion of content components. |  |
| Determination Criteria | The component proportion meets the requirements. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Banner](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#en-us_topic_0000001744653537_li139671645597). |  |

3.2.1.6 Appropriate Information Density in the Upper-Lower Text-Image Structure

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.6 | Appropriate information density in the upper-lower text-image structure |
| Standard Description | (Recommended) The image scaling factor does not exceed the specified limits and the component height ratio meets the requirements. (Mandatory) The image scaling factor does not exceed the specified limits or the component height ratio meets the requirements. 1. (Recommended) In the upper-lower text-image structure, images in information streams are left-aligned, while images in reading scenarios are center-aligned. 2. (Recommended) Images on unfolded bi-folds and tri-folds do not exceed 1.2 times the size used in the folded state, and those on tablets do not exceed 1.5 times the size used on bar phones. 3. (Recommended) On widescreen devices such as tablets, unfolded bi-folds and tri-folds, and PCs in maximized window mode, properly arrange images and text through extended layout or orientation layout to avoid oversized images. Height proportion requirements for images in the upper-lower text-image structure: 1. For information streams, the height of non-grid aggregated images cannot exceed 40% of the screen height, and the overall height of long images or grid aggregated images cannot exceed 60% of the screen height. 2. For content details pages, the image height cannot exceed 60% of the screen height. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/8POO0aX9R-GIHvYNM2e3NA/en-us_image_0000001928959988.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=32AF95DE3AB3EF2703C77C2FA4C0A05FAA35E1D3A023B388D2712E43ABED1848) Example of the upper-lower text-image structure at entries on the home page ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/8nJyaKzqQ8S0c1tmLK3_yw/en-us_image_0000001926884516.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CCED4799E7FD72CECB97B6360BFFCAD7F0B6CA64BBE21B1BA5C638B9046D17D) Example of the upper-lower text-image structure on detail pages |  |
| Test Method | On a large-screen device (foldable device or tablet), observe and obtain the content magnification ratio and component proportion. |  |
| Determination Criteria | The content magnification ratio does not exceed 1.2, and the component height ratio meets the requirements. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Dynamic Cards](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-community-app#en-us_topic_0000001758831130_li1420045031813). |  |

3.2.1.7 Single-Line Text

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.7 | Single-line text |
| Standard Description | (Recommended) Considering user reading behavior, limit characters per line on widescreen devices: a maximum of 40 characters on unfolded bi-folds, dual-screen tri-folds (landscape/portrait), triple-screen tri-folds (portrait), and tablets (portrait); a maximum of 52 characters on triple-screen tri-folds (landscape) and tablets (landscape); a maximum of 38 characters on Visions. Text segmentation or hybrid text-image layouts can also be used to improve the reading experience. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/IMnR0wV_TG2hp8LlP0G1QQ/en-us_image_0000002326931058.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=468BA0DD9285885650190B79DF4EF811A4F848A5DDBEFE5654539F09B803FE2A) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/Myn1Wl7OS86fHQ42S699_w/en-us_image_0000002327090906.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=5237827E5828C159D24CF6E3D87B6B969CBD99906A202014C57562DC841236FF) Recommended (The number of characters in a line of text does not exceed the threshold.) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/bU-rzeUIThCjgOvznFPzYQ/en-us_image_0000002361009341.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=7397ABD0D196F541C80AD02852A766A50B61F85EE3EECD9760360599EA5F7C8D) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/E7F4tz2BTza9glwbawLX7w/en-us_image_0000002360929525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0891E6BAC7199D21970982AC69ACBD30303D7174E952A2156EA861D8BAB2389) Recommended (Improve text reading experience by mixing text and images or segmenting text.) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/ZuQ2ybN1Q5qW2VbpkJ0sog/en-us_image_0000002326931062.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9B32400E9C00E408E273A82E1EEE5B747269BDAA5A60688D4EB950EB42D8B98) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/3aE_0Q2wQFCvBEJfv23tuw/en-us_image_0000002327090914.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E44C0F38A03D9BB6ACC67F6B5C6AC9DC65847B4D1A73D2C34CD5F26C74D152E) Not recommended (Too many characters in the long text make it difficult to read.) |  |
| Test Method | On a foldable device in the unfolded state, check the maximum length of a single-line text. |  |
| Determination Criteria | Check whether the number of characters in the single-line text exceeds the threshold and whether there are a large number of long texts. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [fontSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#fontsize). |  |

3.2.1.8 Moderate Margin

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.8 | Moderate margin |
| Standard Description | Generally, you are not advised to use margins to control the amount of information. Avoid setting excessively large left and right margins. The left margin must be less than or equal to 20% of the screen width. It is recommended that the margins of different pages in an application be the same. For the same application on different devices, you can adjust the margin based on the screen width. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/qwyA963qScSaLpOGdqVsHA/en-us_image_0000001954039933.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D8A7DA6EC0CC08F385219B5A47AB8AB8ABD4AD85507F12B67F29750FD8B389A) Example of moderate white space on the left and right |  |
| Test Method | Observe the margins of the application page. |  |
| Determination Criteria | During the folding status changes, the margins of the same page remain relatively consistent. There is no significant difference in the margins between different pages within the same application. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | You are not advised to use margins to control the amount of information. Avoid setting excessively large left and right margins. |  |
| System Capability | For details, see [margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin). |  |

3.2.1.9 Appropriate White Space

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.9 | Appropriate white space |
| Standard Description | On large-screen devices, the white space ratio within pages or components should not exceed 70%. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/YiiX7WvsSXiAu5kKQIs_3w/en-us_image_0000002587336838.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBE77951BFE887C4A1DA3B1CB75734407B3010A5E1FCB58C1E5232B6744CCF27) (Not recommended) The white space ratio of the UI is 75%. |  |
| Test Method | Calculate the area proportion of white space across the UI. |  |
| Determination Criteria | The white space ratio does not exceed 70%. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

3.2.1.10 Efficiency-oriented Layout

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.10 | Efficiency-oriented layout |
| Standard Description | For efficiency-oriented applications, such as Files, Settings, Notes, and Instant Messaging, you are advised to use the column layout. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/1uXjx9YHSRe1sxy9BXZMVg/en-us_image_0000001926721628.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=92F02E241D27B4F50F74988DE8AA8C0C69D4F55871C5339CC7E48AC24676DA3D) Example of the column layout |  |
| Test Method | Launch the application that meets the conditions and check whether the page is displayed in multiple columns. |  |
| Determination Criteria | If an application that meets the conditions does not adapt to the column layout, it does not meet this standard. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | Only for some types of applications |  |
| System Capability | For details, see [Page Development](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-communication-app#section10532313132614). |  |

3.2.1.11 Browse-oriented Layout

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.1.11 | Browse-oriented layout |
| Standard Description | For browse-oriented applications or pages, such as the home pages of AppGallery and video applications, you are advised to use the grid or waterfall layout to improve the visual appeal and browsing efficiency. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/Dq8qHiT2S9aBAgJiH0mIMw/en-us_image_0000001953920777.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAC457B10A3FD0CC88E7AA7DA6C41F4F63D342825F56CA8A8C449E9718DD178B) Example of the grid layout |  |
| Test Method | Launch the application or page that meets the conditions and check whether the grid or waterfall layout is used. |  |
| Determination Criteria | If an application or a page that meets the conditions does not adapt to the grid or waterfall layout, it does not meet this standard. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | Only for some types of pages |  |
| System Capability | 1. For details about the waterfall layout, see [Dynamic Cards](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-community-app#en-us_topic_0000001758831130_li1420045031813). 2. For details about the grid layout, see [Recommended Videos](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#en-us_topic_0000001744653537_li19261618201020). |  |

3.2.2 Aesthetic Layout

3.2.2.1 Layout Innovation

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.2.1 | Layout innovation |
| Standard Description | 1. The page layout is improved through orientation layout, repetition layout, widget-based design, and deformation, offering a distinct and superior aesthetic compared to that on bar phones. 2. To boost immersive experience and screen space utilization in news reading and video browsing scenarios, allow users to drag the divider vertically to adjust the height of the comment section on foldables for an expanded comment viewing area. On tablets in landscape mode (the comment panel defaults to the right side), allow users to drag leftwards to adjust its width. Implement free window resizing on PCs, with the content area and comment section adapting their layout dynamically as window size changes. Allow users to manually switch the layout to offer a more free large-screen experience. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/G4p-l33uQvWMbAPYloFj0g/en-us_image_0000001953921613.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=A07E9BF50654CA22D704200456D0CFA9D08DCEDE40104151156A7A44F2874246) Example of improving reading experience by implementing "watching while commenting" through orientation layout |  |
| Test Method | Open the page that meets the conditions and check whether the user experience of the page is significantly improved compared with that of the page on bar phones. |  |
| Determination Criteria | If user experience is not improved or deteriorates compared with that of the page on bar phones, this standard is not met. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability |  |  |

3.2.2.2 Information Aggregation

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.2.2 | Information aggregation |
| Standard Description | On large-screen devices, it is recommended that the search box, subtabs, and title bar be aggregated for display. For music applications, it is recommended that the playback bar and bottom tabs be aggregated for display. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/5dj9rjMtQRS0yA_OPL4owg/en-us_image_0000002617860323.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=781E8E962E122A203C8FD70ADD1BA7DBAF37F90B816751EB608CF983F47D0DE7) Example of aggregated display of the search box, subtabs, and title bar ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/94dm2xVQTRmrDUDuqxU_iA/en-us_image_0000002617780243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5AB94B9CCBCDC1240246AFAB4A2B06E7C7A205AEC58D38307FE020D596F864F) Example of information aggregation in a music application |  |
| Test Method | Check whether the corresponding components are aggregated when the application runs on widescreen devices such as tablets. |  |
| Determination Criteria | If the application implements information aggregation for display, this standard is met. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | Foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

3.2.2.3 Immersive Title Bar

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.2.3 | Immersive title bar |
| Standard Description | The application uses an immersive window title bar to reduce the hierarchy at the top of the window. The height of the top fixed area should be moderate, with the title bar height between 40 vp and 72 vp, and the top fixed area height not exceeding 25% of the window height. |  |
| Test Method | Start the application on the PC and check whether the top area of the default window and maximized window meets the requirements. |  |
| Determination Criteria | If the application implements the immersive title bar, this standard is met. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Immersive Title Bar in the Freeform Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive#section18705614278). |  |

3.2.2.4 Width Ratio of the Application Side Panel

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.2.4 | Width ratio of the application side panel |
| Standard Description | 1. The application uses a side panel with an appropriate width, which does not interfere with the content area. The side panel size changes as the window is stretched. Users can adjust the size and collapse/expand the side panel. As the single side panel's width changes and adjusts the content area, its width cannot exceed 40% of the window width. 2. Both the left and right panels can be displayed in an application at the same time. The content area must occupy at least 60% of the window. |  |
| Test Method | Start the application on the PC and check whether the content area of the default window and maximized window meets the width requirements. |  |
| Determination Criteria | If the width of the content area is not less than 60% of the window width excluding the width of the side navigation pane/panel, this standard is met. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

3.2.2.5 Rounded Corners of Windows

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.2.2.5 | Rounded corners of windows |
| Standard Description | When an application is started in the default window, the default rounded corners are used. |  |
| Test Method | Start the application on the PC and check whether the rounded corners of the non-full-screen window meet the requirements. |  |
| Determination Criteria | If the default rounded corners are retained for non-full-screen application windows, this standard is met. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

#### Easy Interaction

3.3.1 Easy to Operate

3.3.1.1 Easy-to-Tap Button

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.3.1.1 | Easy-to-tap button |
| Standard Description | The page layout on large-screen devices like foldables and tablets should be thumb-friendly. Core components, including key navigation elements, floating buttons, and toolbars, must be placed within the comfortable thumb zone, avoiding hard-to-reach areas. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/IiWnerzaShaRV1dMVi0esg/en-us_image_0000001807866601.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF865E9CEFCFB9C4B67C91A46A08762899A20BCEAF0D1136D5B28D2030524226) Easy-to-interact interactive target distribution on multiple devices 1 Easy to interact 2 Interactive 3 Difficult to interact |  |
| Test Method | Check whether the core operations of the navigation, floating buttons, and toolbar are in the easy-to-interact areas. |  |
| Determination Criteria | If the core operations of the navigation, floating buttons, and toolbar are in the easy-to-interact areas, this standard is met. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables and tablets |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

3.3.1.2 Easy-to-Use Keyboard

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.3.1.2 | Easy-to-use keyboard |
| Standard Description | The page layout should facilitate easy two-handed operations on large-screen devices such as foldables and tablets. During text input, the keyboard layout should avoid hard-to-reach areas. |  |
| Test Method | Check whether the keyboard in the application is in the area where your thumbs are easy to interact. |  |
| Determination Criteria | If keyboard operation components are not placed within hard-to-interact regions, this standard is met. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables and tablets |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about custom dialog boxes, see [Custom Dialog Box (CustomDialog)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box). 2. For details about menu control, see [MenuOptions10+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#menuoptions10). |  |

3.3.1.3 Easy-to-operate Dialog Box

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.3.1.3 | Easy-to-operate dialog box |
| Standard Description | It is recommended that the position of a dialog box triggered by a specific context or component element in an application follow the triggering element. For example, a dialog box triggered by tapping a button, or a dialog box triggered after a text-related menu operation is performed by touching and holding a piece of text. If the dialog box automatically invokes the keyboard for input or if it is contextually independent, it does not need to follow the triggering position. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/QKkLT_EPQTqJRfHHaTmhIg/en-us_image_0000001954044913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=967258903464B3A28E0AE7D3D883758BCFAAE4D7E32F0CE7CCF9169254BBD777) Examples of the deletion dialog box following the deletion icon |  |
| Test Method | Trigger a follow-up dialog box and check whether the dialog box follows the triggering position. |  |
| Determination Criteria | The dialog box that meets the conditions does not follow the triggering element. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Layout Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-convenient-life#section198228193385). |  |

3.3.2 Efficient Interaction

3.3.2.1 Temporary Floating Window

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.3.2.1 | Temporary floating window |
| Standard Description | A floating window can be used to carry temporary tasks that require cross-application or cross-instance redirection in an application, such as sign-in, payment, and navigation. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/TqbIrKzpTJC0mFFOCg4VZw/en-us_image_0000001953925529.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=0311AB650A1EA005F561A8BCCD230AC0E79917DC7EBF08E16E864968B02D03C3) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/qmytBKr5T_WHZHhlk7_6xg/en-us_image_0000001953925649.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFF284766341BE07B744317D1014E0A50E02086307DC53658CF51B4C106161A7) Examples of the payment/navigation task in a temporary floating window in an application |  |
| Test Method | Start a temporary task that meets the conditions in the application, check whether the task is completed in a floating window or other shallow interaction modes, and check whether the device UI layout is normal. |  |
| Determination Criteria | When a temporary task is started, the task can be completed in a floating window or other shallow interaction modes without frame freezing, crash, function exceptions, or UI layout exceptions. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables, tablets, and PCs |  |
| Special Items to Be Considered | Only for some types of pages |  |
| System Capability | For details, see [Developing Application Windows (Stage Model)](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-application-window). |  |

3.3.2.2 Temporary Dual-window Display

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.3.2.2 | Temporary dual-window display |
| Standard Description | Temporary dual windows can be used to carry temporary auxiliary tasks, for example, viewing comments while video watching, tapping a product to expand product details while live shopping, and communicating with the customer service personnel on the product details page. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/eU7BZrDCTx-PdQo5WYylTg/en-us_image_0000001926886128.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=71E00EF71D96ADB64B4BF3BE99410C2E748E4267C2928148C8E93572BC82EF7F) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/nhWnr6m_QjuyfaQL7unAiA/en-us_image_0000001954045569.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E119BF538A6A3ECB165917A4E6213E3C5AF82A0343DF0DC567F653098E52DF1) Examples of temporary dual windows in an application |  |
| Test Method | Start a temporary auxiliary task in the application, check whether the task is completed in temporary dual-window or other shallow interaction modes, and check whether the device UI layout is normal. |  |
| Determination Criteria | When a temporary auxiliary task is started, the application enables the temporary dual-window or other shallow interaction modes to complete the task without frame freezing, crash, or function/display exceptions. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables, tablets, and PCs |  |
| Special Items to Be Considered | Only for some types of pages |  |
| System Capability | 1. For details about how to implement sidebars using **SidebarContainer**, see [All Comments](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#en-us_topic_0000001744653537_li10952411168). 2. For details about how to implement the left-right layout using the **Row** component, see [Product Details Page - Side Panel](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section8305102524814). |  |

3.3.2.3 Layout Scaling

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.3.2.3 | Layout scaling |
| Standard Description | On large-screen devices, it is recommended that flexible layout scaling be implemented. Examples include adjusting grid column counts, resizing the width of side panels, and scaling image-text layouts to accommodate diverse user preferences and usage scenarios. Example of adjusting the number of columns in a grid layout |  |
| Test Method | Check whether the application supports layout scaling on widescreen devices such as tablets. |  |
| Determination Criteria | The application supports layout scaling without any display anomalies. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | Foldables and tablets |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Overview](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/practices-overview-0000001746498066). |  |

#### Mouse, Touchpad, and Keyboard Interaction

3.4.1 Interactive Component Responsive to Cursor Hovering

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.1 | Interactive component responsive to cursor hovering |
| Standard Description | When the cursor hovers over an interactive component of the application, the component or the cursor must provide corresponding visual feedback to indicate the component's interactivity and convey the semantics of the corresponding interaction behavior. You should select a proper cursor style for interaction. The cursor style provided by the system is preferred. For details, see [Cursor Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-cursor-0000001795531205). Component: The visual feedback of the appearance indicates the component's interactivity. Cursor: The visual feedback of the appearance conveys the semantics of the current interaction behavior. |  |
| Test Method | Hover the cursor over an interactive component of the application and check the component and cursor. |  |
| Determination Criteria | Visual feedback is displayed for the component and cursor, indicating the component's interactivity and the semantics of the current interaction behavior. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

3.4.2 Single-Object Selection

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.2 | Single-object selection |
| Standard Description | The mouse or touchpad can be used to select the objects that support the selected state on the interface. Mouse: When the cursor hovers over the target object, click to select the object. Touchpad: When the cursor hovers over the target object, tap with one finger to select the object. Component: The selected object needs to provide the corresponding visual feedback to convey its selected status. |  |
| Test Method | Check the objects that can be selected in the application. |  |
| Determination Criteria | The object can be selected using the mouse and touchpad and the visual feedback is provided after it is selected. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio). |  |

3.4.3 Multi-Object Box Selection

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.3 | Multi-object box selection |
| Standard Description | The box selection operation can be performed to select multiple objects. Mouse: Hold down the left mouse button and drag the cursor to box-select multiple objects. Touchpad: Press the touchpad with one finger and drag the cursor to box-select multiple objects. |  |
| Test Method | Check whether multiple objects can be selected in the application. |  |
| Determination Criteria | Multiple objects can be selected using the mouse and touchpad by box selection. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem). |  |

3.4.4 Multi-Object Continuous Selection

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.4 | Multi-object continuous selection |
| Standard Description | The keyboard hot key+mouse/touchpad combinations can be used to continuously select multiple objects. Mouse: Left-click the first object, hold down Shift, and left-click the last object to select all objects from the first to the last. Touchpad: Tap the first object with one finger, hold down Shift, and tap the last object with one finger to select all objects from the first to the last. |  |
| Test Method | Check whether multiple objects can be selected in the application. |  |
| Determination Criteria | Multiple objects can be continuously selected using the mouse and touchpad. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem). |  |

3.4.5 Multi-Object Click/Tap Selection

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.5 | Multi-object click/tap selection |
| Standard Description | If multiple objects can be selected in an application, the keyboard hot key+mouse/touchpad combinations can be used to click-select/tap-select multiple objects. Mouse: Press Ctrl and left-click to select multiple objects in sequence. Touchpad: Press Ctrl and tap with one finger to select multiple objects in sequence. |  |
| Test Method | Check whether multiple objects can be selected in the application. |  |
| Determination Criteria | Multiple objects can be click-selected/tap-selected in sequence using the mouse and touchpad. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox). |  |

3.4.6 Object Click/Tap

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.6 | Object click/tap |
| Standard Description | For a clickable/tappable component on the application UI, the corresponding function is triggered by clicking/tapping using the cursor. Mouse: - For objects supporting the selected state: When the cursor hovers over an object, double-click the object to select it. - For objects not supporting the selected state: When the cursor hovers over an object, click the object to select it. Touchpad: - For objects supporting the selected state: When the cursor hovers over an object, double-tap the object with one finger to select it. - For objects not supporting the selected state: When the cursor hovers over an object, tap the object with one finger to select it. |  |
| Test Method | Check the clickable/tappable components in the application. |  |
| Determination Criteria | - For objects supporting the selected state: The corresponding function is triggered by double-clicking with the mouse or double-tapping with the touchpad. - For objects not supporting the selected state: The corresponding function is triggered by clicking with the mouse or tapping with the touchpad. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Click Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click). |  |

3.4.7 Page Content Scrolling

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.7 | Page content scrolling |
| Standard Description | When the content to be displayed exceeds the application window, scrolling is allowed to browse the content that is not displayed. Mouse: - Click the window scroll bar and drag the scroll bar to browse the content. - Scroll the scroll wheel in the content area to browse content vertically. - (Recommended) Press Shift and scroll the scroll wheel in the content area to browse content horizontally. - (Recommended) Click the scroll wheel in the content area and move the cursor away from the initial position. The content scrolls continuously in the direction where the cursor deviates. Touchpad: - Tap the window scroll bar with one finger and drag the scroll bar to browse the content. - Swipe horizontally or vertically with two fingers in the content area to browse content horizontally or vertically. |  |
| Test Method | Check the application UI. |  |
| Determination Criteria | The content can be scrolled using the above-mentioned methods. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll). |  |

3.4.8 Text Selection

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.8 | Text selection |
| Standard Description | Multiple texts can be selected in the text content area. Mouse: - Hold down the left mouse button and drag on the target text to select a text of any length. - Left-click the target text twice and select the corresponding phrase. - Left-click the target text three times to select a complete paragraph. Touchpad: - Touch and hold the touchpad with one finger and drag on the target text to select a text of any length. - Double-tap the target text with one finger to select the corresponding phrase. - Tap the target text three times with one finger to select a complete paragraph. |  |
| Test Method | Check the text content area in the application. |  |
| Determination Criteria | A text can be selected using the above-mentioned methods. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [textSelectable12+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#textselectable12). |  |

3.4.9 Rotation

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.9 | Rotation |
| Standard Description | The mouse or touchpad can be used to rotate the objects that support rotation on the interface. Mouse: Hover over an object, and while pressing Ctrl and Shift, scroll up and down using the mouse wheel to control the object's rotation angle. Touchpad: Hover over an object, touch the screen with two fingers rotating around the object as the center to control its rotation angle. |  |
| Test Method | Check the objects that can be rotated in the application. |  |
| Determination Criteria | The object can be rotated using the keyboard and mouse, or touchpad gestures. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Rotation Gesture](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-gesture-events-single-gesture#rotation-gesture-rotationgesture). |  |

3.4.10 Zoom

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.10 | Zoom |
| Standard Description | The mouse or touchpad can be used to zoom in/out the objects that support zooming on the interface. Mouse: Hover over an object, and press Ctrl while scrolling up/down to zoom in/out the object. Touchpad: Hover over an object, and spread/pinch with two fingers to zoom in/out the object. |  |
| Test Method | Check the objects that support zooming in the application. |  |
| Determination Criteria | The object can be zoomed in and out using the keyboard and mouse, or touchpad gestures. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about how to scale the grid layout, see [Recommended Video Area Resizing](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#en-us_topic_0000001744653537_li8459423139). 2. For details about how to adjust the font size, see [Community Comment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-community-app#zh-cn_topic_0000001758831130_section121911956268). |  |

3.4.11 Drag and Drop

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.11 | Drag and drop |
| Standard Description | The mouse or touchpad can be used to drag the draggable objects on the interface. Mouse: Hover over an object, and while pressing the left mouse button, move the mouse to drag the object. Release the left mouse button to drop it. Touchpad: Hover over an object, then touch and hold the object with your finger, drag it to the desired location, and release the finger to drop it. |  |
| Test Method | Check the draggable objects in the application. |  |
| Determination Criteria | The object can be dragged and dropped using the mouse or touchpad gestures. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Implementing Unified Drag and Drop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-drag-event). |  |

3.4.12 Context Menu Display

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.12 | Context menu display |
| Standard Description | For an object that supports displaying a context menu on the interface, the context menu can be opened using a mouse or a touchpad. Mouse: Hover over an object, and press the right mouse button to display the menu. Touchpad: Hover over an object, and tap or press with two fingers or touch and hold the touchpad with one finger to display the menu. |  |
| Test Method | Check the objects that support displaying a context menu in the application. |  |
| Determination Criteria | The context menu can be opened using the mouse or touchpad gestures. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Menu Control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu). |  |

3.4.13 External Keyboard Input

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.13 | External keyboard input |
| Standard Description | The application supports text input using an external keyboard. When the external keyboard is connected or disconnected, the application can automatically switch between the external physical keyboard and the virtual soft keyboard without requiring a restart. |  |
| Test Method | Enter text in the text area in the application and check for the disconnection and reconnection of the external keyboard. |  |
| Determination Criteria | When the keyboard is disconnected or reconnected, the application can automatically switch between the physical keyboard and the virtual keyboard without interrupting typing. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Handling Keyboard Input Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-development-guide-keyboard). |  |

3.4.14 Full Keyboard Operations

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.14 | Full keyboard operations |
| Standard Description | In the application, the main task flows support keyboard focus navigation, with the Tab key to activate focus, the Tab+arrow keys to move the focus, the Space key to activate the focused action, the Enter key to enter the focus, and the Shift+F10 keys to open the context menu. |  |
| Test Method | Check the main task flows in the application. |  |
| Determination Criteria | Focus navigation operations can be performed using only the keyboard. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Focus Control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus). |  |

3.4.15 Common Shortcut Keys for Frequently Used Functions

|  |  |  |
| --- | --- | --- |
| Standard No. | 3.4.15 | Common shortcut keys for frequently used functions |
| Standard Description | The application's shortcut key definitions should primarily refer to the [general shortcut key specifications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-keyboard-0000001928070488#section24201034102812), avoiding redefining shortcuts for common functional operations, for example, Ctrl+C for copy, Ctrl+V for paste, Ctrl+X for cut, and Ctrl+Z for undo. The application's shortcut keys should not conflict with system-defined shortcut keys. For details, see the [system-defined shortcut key specifications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-keyboard-0000001928070488#section24201034102812). For other frequently used functions, custom shortcut keys can be defined, such as using the Enter key to send or submit, or the Space key to play/pause media. |  |
| Test Method | Check the shortcut keys of the application. |  |
| Determination Criteria | The common shortcut keys for frequently used functions can be used normally. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Precautions for Using Keyboard Shortcuts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-keyboardshortcut#precautions-for-using-keyboard-shortcuts). |  |

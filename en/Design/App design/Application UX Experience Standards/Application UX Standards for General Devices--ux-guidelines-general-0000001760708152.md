---
title: "Application UX Standards for General Devices"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-general-0000001760708152
fileName: ux-guidelines-general-0000001760708152
lang: en
section: "Design > App design > Application UX Experience Standards"
updated: "2026-11-13 13:07:01"
---
# Application UX Standards for General Devices

#### Basic Experience

#### Application Navigation

2.1.1.1 System Back Operation

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.1.1 | System back operation |
| Standard Description | Users can perform the system back operation on all pages. The back/close/cancel button must be displayed on all full-screen pages except the level-1 pages. (Except for full-screen immersive scenarios and circular wearable screens) |  |
| Test Method | Use the side back gesture to check whether the system back operation can be performed on the current application user interface (UI). Check whether the back/close/cancel button is displayed on all full-screen pages except the level-1 pages. |  |
| Determination Criteria | Users can perform the system back operation on all pages. The back/close/cancel button is displayed on all full-screen pages except the level-1 pages. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Page Return](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navigation#page-return). |  |

#### UI Layout

2.1.2.1 Basic Layout Requirements

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.2.1 | Basic layout requirements |
| Standard Description | The application can be properly displayed on devices with different screen sizes. Images and videos should not be misplaced, truncated, deformed, or blurred. |  |
| Test Method | Check the in-application UI layout. |  |
| Determination Criteria | The application can be properly displayed on devices. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size). |  |

2.1.2.2 Notch Area Adaptation

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.2.2 | Notch area adaptation |
| Standard Description | The UI layout needs to adapt to the camera notch area. If important information or interactive elements (such as bottom tabs/top tabs, toolbars, title bars, search boxes, input boxes, floating buttons, and banner notifications) are obstructed by the camera notch, it is necessary to locally avoid displaying over the notch area. If important information or interactive operations are not obstructed by the camera notch, there is no need to avoid displaying over the notch area. Floating components or features (such as dialog boxes and sidebars) and scrollable content, such as lists and widgets, do not need to avoid displaying over the notch area. If an application supports landscape/portrait rotation, the UI layouts must meet the preceding notch adaptation requirements. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/HCDbREe0QbCBts5WsX-wsg/en-us_image_0000001926611874.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=18E06D3B27FCF6068615DBC68AC4FF5C29B65192551EDAEB9A865DB15B447ED8) Example of input boxes/buttons avoiding the camera notch area ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/EzQDwIW3S_u_GWejek3pFA/en-us_image_0000001953818185.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=B324E8749468F0455B4266851B4E15CFF2094AC26B25A8D520334FD191AD5940) Example of not implementing notch avoidance with interactions or core information not obstructed by the camera notch area |  |
| Test Method | Rotate the device and check whether important information and interaction operations, such as tabs, toolbars, title bars, search boxes, input boxes, buttons, and key text content, are blocked by the camera notch area in landscape and portrait modes. |  |
| Determination Criteria | In landscape/portrait mode, the UI content is displayed properly with the normal layout. No important information or interaction operation is blocked by the notch area, and no asymmetric large area is left blank due to the notch avoidance. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

#### Human-Machine Interaction

2.1.3.1 Avoiding Conflicts with System Gestures

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.3.1 | Avoiding Conflicts with System Gestures |
| Standard Description | The gestures used by an application should not conflict with the system gestures. Do not design gestures that may conflict with system gestures, such as edge gestures, knuckle gestures, and gestures with three or more fingers. |  |
| Test Method | Perform gesture operations in the application and check whether the gestures conflict with the system gestures. |  |
| Determination Criteria | Gesture operations in the application do not conflict with system gestures. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

2.1.3.2 Typical Gesture Duration Design

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.3.2 | Typical gesture duration design |
| Standard Description | The typical application gesture design must meet the following parameter restrictions: - The contact duration of the touch and hold gesture should be 500 ms, and the duration can be adjusted within 400 ms to 650 ms. - The interval of the double-tap gesture must range from 70 ms to 400 ms. |  |
| Test Method | Perform gesture operations in the application, and observe and record the gesture operation duration. |  |
| Determination Criteria | - The duration of the touch and hold gesture is within 400 ms to 650 ms. - The interval of the double-tap gesture ranges from 70 ms to 400 ms. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about the minimum time for triggering the touch and hold gesture, see [LongPressGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture#apis). 2. For details about the tap interval of the double-tap gesture (not configurable currently), see [TapGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-tapgesture#apis). |  |

2.1.3.3 Interactive Target

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.3.3 | Interactive target |
| Standard Description | 1. The touch target on a smartphone, tablet, or foldable device must meet the following minimum size requirements: The touch target for primary interactive elements or components should be at least 48 vp × 48 vp (recommended) and must not be smaller than 40 vp × 40 vp (mandatory). 2. On PCs, the interactive target for the keyboard and mouse should be at least 5 mm, and that for the touchscreen should be at least 7 mm. 3. On Visions with the pointing remote as the core interaction tool, the interactive target for the remote-controlled cursor should be at least 4 cm (recommended) and must not be less than 2.5 cm (mandatory). 4. The touch target on wearables must meet the following minimum size requirements: The touch target for primary interactive elements or components should be at least 46 vp × 46 vp (recommended) and must not be smaller than 40 vp × 40 vp (mandatory). |  |
| Test Method | Check and calculate the size of the button tapping area on the application UI. |  |
| Determination Criteria | 1. The touch target for touchscreen interaction should be at least 40 vp × 40 vp. 2. On PCs, the interactive target for the cursor should be at least 5 mm, and that for the touchscreen should be at least 7 mm. 3. On Visions, the interactive target for the remote-controlled cursor should be at least 2.5 cm. 4. The touch target on wearables should be at least 40 vp × 40 vp. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size). |  |

2.1.3.4 Height Requirements for Scrollable Components

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.3.4 | Height requirements for scrollable components |
| Standard Description | The height of the primary scrollable component must be no less than 20% of the screen height. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/XvffFv1LSDiGty5gLNJklQ/en-us_image_0000002616350313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=02C63C235A62E9AA85E31D1B06CEC28E2C9E91F0F1771B8DF5735C66542559A9) |  |
| Test Method | Observe and obtain the height of the scrollable component area. |  |
| Determination Criteria | The height of the scrollable component area is no less than 20% of the screen height. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones and foldables |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

#### Visual Style

2.1.4.1 Color Contrast

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.4.1 | Color contrast |
| Standard Description | The colors used in an application must meet the minimum contrast requirements: - The color contrast ratio between the icon or title text and the background is greater than 3:1. - The color contrast ratio between the text and background is greater than 4.5:1. - For the dark mode of Visions, the recommended text-to-background contrast ratio is in the range of 5:1 to 15.1:1. Specifically, the ratio for the body text to background ranges from 11:1 to 15.1:1. - For wearables with dark backgrounds, text sized 11 pt and below must maintain a contrast ratio of at least 8:1, while text sized above 11 pt must maintain a contrast ratio of at least 5:1. |  |
| Test Method | Obtain the background color information and calculate the color contrast ratio between each component and the background. |  |
| Determination Criteria | - The color contrast ratio between the icon or title text and the background is greater than 3:1. - The color contrast ratio between the body text and background is greater than 4.5:1. - For the dark mode of Visions, the text-to-background contrast ratio is in the range of 5:1 to 15.1:1. Specifically, the ratio for the body text to background ranges from 11:1 to 15.1:1. - For wearables with dark backgrounds, text sized 11 pt and below must maintain a contrast ratio of at least 8:1, while text sized above 11 pt must maintain a contrast ratio of at least 5:1. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about setting the background color for a component, see [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor). 2. For details about setting the font color, see [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#fontcolor). |  |

2.1.4.2 Font Size

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.4.2 | Font size |
| Standard Description | The font size of an application must meet the following requirements: For smartphones/foldables/tablets, the text font size should be greater than or equal to 12 vp (recommended) and must not be less than 8 vp (mandatory). For PCs, the text font size should be greater than or equal to 14 vp (recommended) and must not be less than 10 vp (mandatory). For Visions, the font size of all text should be at least 16 vp (recommended) and must not be less than 14 vp (mandatory). The recommended font size for body text is 22 vp to 26 vp. For wearables, the text font size should be greater than or equal to 13 vp (recommended) and must not be less than 10 vp (mandatory). |  |
| Test Method | Observe and obtain the in-application text size. |  |
| Determination Criteria | 1. The font size on smartphones/foldables/tablets must not be less than 8 vp. 2. For PCs, the text font size must not be less than 10 vp. 3. For Visions, the text font size must not be less than 14 vp. 4. For wearables, the text font size must not be less than 10 vp. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [fontSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#fontsize). |  |

2.1.4.3 Icon

2.1.4.3.1 Application Icon

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.4.3.1 | Application icon |
| Standard Description | Application icon resources must be layered and the size must meet the following requirements: The application icon resources must be divided into foreground and background layers. The sizes must be 1024 px × 1024 px. Resources must not be cropped with rounded corners, nor have internal padding added. The background layer of the application icon must not contain transparent pixels. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/gCJB2S4mRAm5RXILLr-LKA/en-us_image_0000001932344958.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB60903FE7B8BC9500D00B993D1C2FCC90466D8FC9CB21753E42AFF28CEB4762) The preceding figure shows an example of correct resources. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/wgB1woxMTbemUBdYMnC3jg/en-us_image_0000001932185970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A63622F6628B5D943FF8D848097F92ABA2653BE4E84E7F93B86E53CE432070F) The preceding figure shows an example of incorrect resources. |  |
| Test Method | Obtain the layer and size information of the application icon and check the icon display effect on devices. |  |
| Determination Criteria | The application icon consists of the foreground image and background image with the size of 1024 px x 1024 px. The application icon is displayed properly and completely, without noticeable blurring, stretching, compression, or aliasing. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

2.1.4.3.2 UI Icon

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.4.3.2 | UI icon |
| Standard Description | The size of an application UI icon must meet the following requirements: For smartphones/foldables/tablets, the icon size should be greater than or equal to 12 vp (recommended) and must not be less than 8 vp (mandatory). For PCs, the icon size should be at least 14 vp (recommended) and must not be less than 10 vp (mandatory). For Visions, the icon size should be at least 26 vp (recommended) and must not be less than 22 vp (mandatory). For wearables, the icon size should be at least 20 vp (recommended) and must not be less than 16 vp (mandatory). |  |
| Test Method | Obtain the size of the application UI icon. |  |
| Determination Criteria | 1. The size of in-app UI icons on smartphones/foldables/tablets must not be less than 8 vp. 2. The size of an application icon on PCs must not be less than 10 vp. 3. The size of an application icon on Visions must not be less than 22 vp. 4. The size of an application icon on wearables must not be less than 16 vp. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size). |  |

2.1.4.3.3 Icon Clarity

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.4.3.3 | Icon clarity |
| Standard Description | The icon must be clear and legible without noticeable blurring, stretching, compression, aliasing, or other visual artifacts. |  |
| Test Method | Check the icon display effect on devices. |  |
| Determination Criteria | The icon is displayed properly without noticeable blurring, stretching, compression, or aliasing. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

2.1.4.3.4 Cursor Clarity

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.4.3.4 | Cursor clarity |
| Standard Description | The cursor must be clear and legible without noticeable blurring, stretching, compression, aliasing, or other visual artifacts. |  |
| Test Method | Check the cursor display effect on devices. |  |
| Determination Criteria | The cursor is displayed properly without noticeable blurring, stretching, compression, or aliasing. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Tablets and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

#### Animation Effect

2.1.5.1 Animation Transition

2.1.5.1.1 Hierarchical Transition

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.1.1 | Hierarchical transition - left-right displacement |
| Standard Description | The system transition is recommended. The page transition is subject to the left-right displacement motion mode. The frame-by-frame direct switching or up-down displacement switching is not allowed. Spring curves are preferred. |  |
| Test Method | Play the transition between pages with the upper-level and lower-level relationships and check the animation effect of UI switching. |  |
| Determination Criteria | The upper-level and lower-level page transition in the application uses the left-right displacement movement mode. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details about how to implement page transition with the **Navigation** component, see [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation). |  |

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.1.2 | Hierarchical transition - fade-in and fade-out |
| Standard Description | The system transition is recommended. The page transition is subject to the fade-in and fade-out motion mode. The frame-by-frame direct switching or left-right/up-down displacement switching is not allowed. Spring curves are preferred. |  |
| Test Method | Play the transition between pages with the upper-level and lower-level relationships and check the animation effect of UI switching. |  |
| Determination Criteria | The upper-level and lower-level page transition in the application uses the fade-in and fade-out motion mode. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Transition Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation). |  |

2.1.5.1.2 Search Transition

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.2.1 | Search transition - shared elements |
| Standard Description | It is recommended that the shared element mode be used for transition. The search box is used as a continuous element to connect the previous and next UIs. Other elements can be faded in and out or adopt other transition modes. The frame-by-frame direct switching, left-right displacement switching, or non-shared element transition is not allowed. |  |
| Test Method | Use the search transition function and check the animation effect of UI switching. |  |
| Determination Criteria | The search box is used as a continuous element to connect the previous and next UIs during UI transition. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, and large-screen devices |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Transition Scenario Design](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation). |  |

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.2.2 | Search transition - fade-in and fade-out |
| Standard Description | If the page only shows the search icon or search function button without a search box, use the fade-in and fade-out mode for transition. The frame-by-frame direct switching is not allowed and the left-right displacement switching is not recommended. |  |
| Test Method | Use the search transition function and check the animation effect of UI switching. |  |
| Determination Criteria | After the search icon or search function is tapped, the page transition starts using the fade-in and fade-out motion mode. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, and large-screen devices |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Transition Scenario Design](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation). |  |

2.1.5.1.3 New Transition

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.3.1 | New transition - general transition for smartphones |
| Standard Description | The system transition is recommended. The page transition is subject to the up-down displacement motion mode. The frame-by-frame direct switching or left-right displacement switching is not allowed. Spring curves are preferred. |  |
| Test Method | Create a page and check the animation effect of UI switching. |  |
| Determination Criteria | The new page transition uses the up-down displacement mode. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Phones |  |
| Special Items to Be Considered | None |  |
| System Capability | For details about how to implement page transition with the **Navigation** component, see [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation). |  |

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.3.2 | New transition - selecting an appropriate transition effect based on different scenarios in widescreen mode |
| Standard Description | It is recommended that different transition modes be used based on the position of interaction buttons. With the interaction button at the bottom, the page transition is subject to the up-down displacement mode. With the interaction button on the side, the page transition is subject to the fade-in and fade-out motion mode. The transition between pages with the upper-level and lower-level relationships is subject to the left-right displacement mode. Spring curves are preferred. |  |
| Test Method | Create a page and check the animation effect of UI switching. |  |
| Determination Criteria | The new page transition is subject to the up-down displacement, fade-in and fade-out motion, or left-right displacement mode. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables, tablets, PCs, and large-screen devices |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Transition Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation). |  |

2.1.5.1.4 Editing Transition

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.4 | Editing transition |
| Standard Description | The system transition is recommended. The page transition is subject to the fade-in and fade-out motion mode. The frame-by-frame direct switching or left-right/up-down displacement switching is not allowed. |  |
| Test Method | Use the UI editing function and check the animation effect of UI switching. |  |
| Determination Criteria | The editing page transition is subject to the fade-in and fade-out motion mode. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, and large-screen devices |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Transition Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation). |  |

2.1.5.1.5 Shared Element Transition

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.5.1 | Shared container transition |
| Standard Description | For elements with clear borders that continuously exist before and after the transition, the shared container transition mode is recommended. During the transition, the same container is maintained. The frame-by-frame direct switching or left-right/up-down displacement switching is not allowed. |  |
| Test Method | Tap the widget container on the UI and check the continuous elements. |  |
| Determination Criteria | An element with clear borders is expanded from a widget or list to a window. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Shared Element Transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-shared-element-transition). |  |

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.5.2 | Shared element transition |
| Standard Description | For elements that continuously exist before and after the transition, the fade-in and fade-out motion mode or shared element transition mode is recommended for transition within the container. The frame-by-frame direct switching or left-right/up-down displacement switching is not allowed. |  |
| Test Method | Tap an image or a video on the UI and check the continuous elements. |  |
| Determination Criteria | Whether the elements that exist before and after the transition are the same. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see "Using geometryTransition" in [Shared Element Transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-shared-element-transition). |  |

2.1.5.1.6 Orderly Element Transition

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.1.6 | Orderly element transition |
| Standard Description | For the layout with components arranged in groups, different delays or curves are set for each component group to offer an experience of orderly dynamic arrangement. The frame-by-frame direct switching is not allowed. |  |
| Test Method | Tap the page to check the animation effect of new page. |  |
| Determination Criteria | Component groups orderly enter the page. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

2.1.5.2 Animation Duration

2.1.5.2.1 No Missing Animations

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.2.1 | No missing animations |
| Standard Description | Unless for special purposes, transition animations must be used for the switching between adjacent UIs or the entry and exit of large elements. The frame-by-frame direct switching is not allowed (including the lack of animation design and loss of implementation effect). |  |
| Test Method | Perform operations on the application UI and check the animation effect of UI switching. |  |
| Determination Criteria | Transition animations are present when switching between adjacent UIs within an application. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

2.1.5.2.2 Minimum Transition Animation Duration

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.2.2 | Minimum transition animation duration |
| Standard Description | The animation duration of a full-screen page transition (such as level transition, new transition, editing transition, and search transition) should not be shorter than 200 ms on devices smaller than 8.5 inches, should not be shorter than 250 ms on devices with the size of 8.5 to 12 inches, and should not be shorter than 300 ms on devices larger than 12 inches. |  |
| Test Method | Perform operations on the full-screen UI in the application to switch UIs, and observe and record the transition animation duration. |  |
| Determination Criteria | The duration of the transition animation during full-screen UI switching is at least 200 ms. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Page Transition (pageTransition)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation). |  |

2.1.5.3 Animation Orchestration and Frame Content

2.1.5.3.1 Launch Page Animation Duration

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.3.1 | Launch page animation duration |
| Standard Description | It is recommended that a launch page with content be displayed less than or equal to 3s in full-screen mode, and a launch page without content be displayed less than or equal to 300 ms. |  |
| Test Method | Observe and record the full-screen display duration of a launch page. |  |
| Determination Criteria | The launch page with content is displayed in full screen for less than 3s. The solid black/white launch page is displayed in full screen for less than 300 ms. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

2.1.5.3.2 Consistency Between the Swiping Feedback Animations and Swiping Gestures

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.3.2 | Consistency between the swiping feedback animations and swiping gestures |
| Standard Description | The UI will respond to the users' swiping gestures on the screen with corresponding up-down or left-right displacements. The swiping effect should smoothly follow the users' gestures and display at an appropriate speed. |  |
| Test Method | Swipe on the screen and check the feedback animation. |  |
| Determination Criteria | The up-down displacement feedback animation displays with users' swiping gestures. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | This standard does not apply to operations performed using the mouse wheel. |  |
| System Capability | For details, see [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll). |  |

2.1.5.3.3 Consistency Between the Overscroll Feedback Animations and Overscroll Gestures

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.3.3 | Consistency between the overscroll feedback animations and overscroll gestures |
| Standard Description | When a page is swiped to its edges—whether swiping up or down to the top or bottom, or swiping left or right to the edge—a feedback animation should be displayed. |  |
| Test Method | Swipe the application UI to the edge and check the feedback animation effect. |  |
| Determination Criteria | When an interface is swiped to its edges, a feedback animation is displayed. |  |
| Standard Level | Strongly recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | This standard does not apply to operations performed using the mouse wheel. |  |
| System Capability | For details, see [edgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#edgeeffect). |  |

2.1.5.3.4 Consistency of the Deceleration Animations and Gesture Release

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.1.5.3.4 | Consistency of the deceleration animations and gesture release |
| Standard Description | For a scrollable page, if the scroll speed reaches a certain threshold, the content should continue to scroll after the gesture is released. The scroll speed should gradually decrease over time until it comes to a complete stop. |  |
| Test Method | Scroll a scrollable page and observe the scroll speed after the gesture is released. |  |
| Determination Criteria | The scroll speed gradually decreases over time until it comes to a complete stop. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, large-screen devices, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll). |  |

#### System Features

#### Navigation Bar

2.2.1 Bottom Navigation Bar Adaptation

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.1 | Bottom navigation bar adaptation |
| Standard Description | There is a navigation bar at the bottom of the screen on devices such as smartphones, foldables, and tablets. The application must adapt to the bottom navigation bar. The bottom-fixed components, input keyboard, and bottom-floating buttons of an application must be raised upwards to prevent these elements from being obscured by, or causing overlap with, the navigation bar. Additionally, to create a seamless and immersive experience, the background color of the application's bottom area should match or blend with the background color of the navigation bar. The scrollable content in an application can be displayed under the navigation bar. When the content of an application is scrolled to the bottom, any bottom-located functional elements must remain accessible and are not blocked by the navigation bar. Components such as dialog boxes and semi-modal elements in an application should be raised above the navigation bar to prevent accidental touches. In immersive scenarios, such as game-playing and full-screen video playback, the navigation bar is automatically hidden and can be displayed when users swipe up from the bottom edge of the screen. |  |
| Test Method | Check whether the navigation bar avoidance adaptation has been performed in the above-mentioned scenarios. |  |
| Determination Criteria | The navigation bar does not block the components within the application. And the navigation bar and in-application operations do not interfere with each other, reducing the likelihood of accidental touches. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, and tablets |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin). |  |

#### Notification

2.2.2 Notification

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.2 | Notification |
| Standard Description | The application notification design must comply with [notification specifications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-notification-0000001793074217). - Provide valuable notification content for users. - Avoid sending notifications with the same content to disturb users. - Use the corresponding [standard layout template](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-notification-0000001793074217#section375985153712) based on the notification content and type, such as dialog, text, and image preview notifications. - Avoid using notifications as gadgets or advertising boards. - For details about how to notify users of the status of ongoing tasks, see [Live View](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-live-view-0000001955186861). |  |
| Test Method | Check the application notification content. |  |
| Determination Criteria | Application notification design complies with the notification specifications. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about live view, see [Live View](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-navigation#section168841418408). 2. For details about notification management, see [@ohos.notificationManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager). |  |

#### Live View

2.2.3 Live View

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.3 | Live view |
| Standard Description | The style of live view notifications must comply with the design specifications and be designed based on the live view style template. For details about the live view style template, see [Live View - General Widget Templates](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section116896132810). |  |
| Test Method | Check the live view style. |  |
| Determination Criteria | The live view style complies with the live view style template. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, Visions, and wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Live View](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-navigation#section168841418408). |  |

#### Multi-Window Interaction

2.2.4.1 Floating Window Adaptation

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.4.1 | Floating window adaptation |
| Standard Description | The application can run in floating window mode. - Bar phones and foldables: support proportional scaling of the application floating window and horizontal floating windows in immersive scenarios such as games and video playback. - Tablets: support infinite zoom of application floating windows and horizontal application floating windows. For details about adaptation support, see [Multi-Window Interaction - Floating Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-multi-window-interaction-0000001795392917#section865385641914). |  |
| Test Method | Enable the application floating window mode, adjust the floating window, and check the floating window display. |  |
| Determination Criteria | The application can run in floating window mode and supports the following functions: - The proportional window adjustment is supported on bar phones and foldables, and the infinite zoom adjustment is supported on tablets. - Horizontal floating windows are supported in immersive scenarios, such as games and video playback, and on tablets. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, and tablets |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Developing Application Windows](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-application-window). |  |

2.2.4.2 Split-screen Adaptation

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.4.2 | Split-screen adaptation |
| Standard Description | The application can run in vertical and horizontal split-screen modes. - When the application is running in split-screen mode, the application layout must be properly displayed and no element display exception occurs. - The application split-screen ratio can be adjusted. During the ratio adjustment, the elements must be properly displayed without any deformation or compression. For details about adaptation support, see [Multi-Window Interaction - Split-screen Mode](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-multi-window-interaction-0000001795392917#section45872633319). |  |
| Test Method | Enable the vertical and horizontal split-screen modes for the application respectively, adjust the split-screen ratio, and check the display effect. |  |
| Determination Criteria | The application can run in vertical and horizontal split-screen modes with the adjustable split-screen ratio. In any split-screen ratio, the application layout is properly displayed and no element display exception occurs. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Product Details Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section112893356386). |  |

2.2.4.3 Picture-in-Picture Adaptation

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.4.3 | Picture-in-picture adaptation |
| Standard Description | Video, conference, video call, and live streaming applications can run in picture-in-picture mode. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/41JuCqJ9ScWm5B8HB8rWRg/en-us_image_0000002585832714.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F60C5B551DB50951F4D19851CDA2E00E192323016737D75DB27238A80010535) |  |
| Test Method | Enable picture-in-picture mode for the application and verify the display effect. |  |
| Determination Criteria | The application supports running in picture-in-picture mode, with the layout displayed properly and no element rendering issues. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [PiP](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/pip-0000001927422624). |  |

#### Dark Mode

2.2.5 Dark Mode

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.5 | Dark mode |
| Standard Description | The application must support the dark mode to ensure that the UI is displayed in dark color after the system is switched to the dark mode and that no legibility problem occurs due to unadapted display. |  |
| Test Method | Enable the dark mode on the device and check the background color of each element on the UI. |  |
| Determination Criteria | After the dark mode is enabled, the UI is displayed in dark color with all elements legible. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, PCs, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability |  |  |

#### Status Bar

2.2.6 Status Bar

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.6 | Status bar |
| Standard Description |  | The application must be adapted to the status bar for display. - Adopt the immersive and integrated background design to ensure the effect integrity and prevent the status bar area from being cut separately. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/3eQF8SkdQV2aiHQu_b2Ctw/en-us_image_0000001926636300.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=931173D41DBCA02A4FA694C92D3A3509B88701F8C845228F7600561EDBCE10E6)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/9zUrsMLiRHW44wCkK_zDnA/en-us_image_0000001782135916.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C27A7C9D0CFE2E260FDEE3F2EA901EB233E5EE2070C9F786F1514EABE8842CE) Recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/f5gFHk3gTqqjXLTxWqToLg/en-us_image_0000001953716437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=7912A791F750EF12A502DF0E2857B5EB3C1F7C41544B9A1FE587C65DFD32A508)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/bExekUcKTpSpfxV-PKMwYA/en-us_image_0000001782295576.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2CA336F589AEB0C2FF97007F45227EC2F1FE9FC5B80494BBE4F3C460698DF89) Not recommended |  |
| - Select a proper status bar color (black or white) based on the background color of the status bar area on the page to ensure the legibility of the information displayed on it. |  |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/QJFjmP1XQ0KgJ3p7D5aTJg/en-us_image_0000001926637148.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=13401E52958458D2162AE07177B50172D9E9062C513D65B06ECD20172BF053FB)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/rMrEGWf9TGWTc028wusc8A/en-us_image_0000001782137432.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=590903FD7AA76545535B10CF77D2E61CF850B50520238C5995818A728919B188) Recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/Z-dd2jAOSZWvav81UHCJBg/en-us_image_0000001953836829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AF78120F288FA8AF3CE503C059E6CCEAE3B567C341775707FB908714E7E89FD)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/5Y-ntSmOQBaN8BQJXB1o-Q/en-us_image_0000001828856885.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAF9BA59EDDBDA1FEA541A35D2401E4432B9B6B4E8F790AA13EA7623FE3E44A1) Not recommended |  |
| - Avoid using colors with significant contrast on the left and right areas of the status bar background to ensure the legibility of the information displayed on it. |  |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/cjx8CSgXQ9OfjyI1KJMReg/en-us_image_0000001926488300.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAB02AB35D5782D439E0CCE9C6D00D323A0E1D99A9C580A2E71F82CBBE520DD9) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/kxccm3eUSAKRc7Fv-_RyiQ/en-us_image_0000001829016813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5B862F71DE649343D9EF347C6C51FAF53F8DFEDBB5F136D547A6CD4556CF69D) Recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/IFe1qjRAT3mAdOZd99L7Rg/en-us_image_0000001953728913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=52DCDCE60DF641EA32C153734F741D936145C9035988EE2867688F6CF64B0E3A) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/38G6giTxRxKK_dTQ7xAJFw/en-us_image_0000001782297092.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=A82BD71C8667317518EEC8CFA872C1E30FAF340286FED85A8CBBCA530672637C) Not recommended |  |
| Test Method | Check the UI layout of the application. |  |
| Determination Criteria | - Check whether the status bar area is integrated with the application. - The text and icons on the status bar are clear. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | 1. For details about how to set the full-screen mode for the main window, see [@ohos.window-setWindowLayouFullScreen9+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9). 2. For details about how to set the properties of the status bar, see [@ohos.window-setWindowSystemBarProperties9+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowsystembarproperties9). |  |

#### Immersive Experience

2.2.7.1 Swiping for Immersive Experience

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.7.1 | Swiping for immersive experience |
| Standard Description | The swipe-to-immerse function must be implemented, allowing users to hide components such as the title bar and navigation bar at the top and bottom by swiping or tapping, thereby maximizing the content display area for easier browsing and information consumption. |  |
| Test Method | For UIs within the application, check whether title bars, navigation bars, and other components hide upon vertical swiping or tap events if the UI falls under content-browsing scenarios such as news feeds and novel reading. |  |
| Determination Criteria | In content-browsing UIs, components can be hidden through swiping and tapping. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Smartphones and foldables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Widescreen Foldable Phone](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/flip-0000002321233974). |  |

2.2.7.2 Immersive Mode for Short Video Scenarios

|  |  |  |
| --- | --- | --- |
| Standard No. | 2.2.7.2 | Immersive mode for short video scenarios |
| Standard Description | For short video scenarios, minimize margin indents while preserving the integrity of core information. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/j6I7XFyyQCGWAxrLeF6tBg/en-us_image_0000002616358931.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=38D64F1E5A28496D8041B527217F68586D961AC146CB9BAC7FE101D106C8A3C1) |  |
| Test Method | Play a short video and check the UI display effect. |  |
| Determination Criteria | Layout rendering is intact without any display anomalies. Short video playback pages feature zero vertical margin indents and moderate horizontal margin indents. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Smartphones and foldables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Widescreen Foldable Phone](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/flip-0000002321233974). |  |

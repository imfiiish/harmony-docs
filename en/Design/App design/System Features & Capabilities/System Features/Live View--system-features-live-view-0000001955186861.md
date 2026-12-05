---
title: "Live View"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-live-view-0000001955186861
fileName: system-features-live-view-0000001955186861
lang: en
section: "Design > App design > System Features & Capabilities > System Features"
updated: "2026-02-02 06:52:45"
---
# Live View

Live view is a notification form that helps users focus on ongoing tasks and quickly view and process the notified events in a timely manner. It comes in three states: card state, capsule state, and immersive state.

Live views feature timeliness, time-specific periods, dynamic updates, and visibility (immersive live view during screen lock period).

**Timeliness**

The live view content is a notification of an ongoing or real-time process. The information is valuable to users in a specific period. For example, ongoing user activities like active calls or timers are appropriate for live views. System status events such as permission requests or standby mode are not. A flight ticket purchased two days in advance does not trigger a live view immediately; instead, it is sent shortly before departure, with the exact timing determined by service rules.

**Time-specific period**

An event or service needs to last for a period of time with the definite start time and end time, rather than a one-off reminder or message. For example, ride hailing and food delivery last for a certain period from the start to the end, so they are applicable scenarios of live view messages. On the contrary, notifications about weather and movie tickets are one-off and do not belong to live view messages.

**Dynamic updates**

Live views must be updated dynamically to reflect real-time status, allowing users to access the latest information. For example, users need to be notified in a timely manner in live view messages in case of emergencies such as boarding gate changes and order cancellation during ride hailing.

**Visibility (immersive live view during the screen lock period)**

The lock-screen immersive live view allows more data to be displayed and dynamically refreshed on the locked screen in a visualized manner, helping users focus on ongoing tasks on the locked screen. For instance, it can display the live location of ride-hailing vehicles, the real-time status of food delivery, or updated album covers during music playback, allowing users to quickly grasp key information and perform crucial actions.

#### Notification Mode

Live view messages can be displayed in the form of widget on the lock screen or in the notification panel. In addition, live view messages can be displayed:

1. In the form of capsule in the status bar. The floating widget is expanded after the capsule is tapped.
2. In the form of capsule and widget on the lock screen. Touch and hold or tap the widget header to enter the lock-screen immersive live view.

The plurality of display manners can enable information to reach the user in real time, so that the user does not repeatedly enter and exit a page of an application or a service. Live view varies with different display positions. The full live view is displayed on the top of the notification panel. For other display positions, the presentation is based on user settings and service importance.

1. Live view messages of the same event activity are displayed in one form in different scenarios. For example, if the landing page of the current event is in the foreground, there is no capsule. When the landing page of the current event is on the notification panel or lock screen, the live view capsule is not displayed on the status bar.
2. The live view widget on the notification panel is displayed on the top by default to avoid disturbing users due to misuse.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145239.10985626573933181763974333324222:50001231000000:2800:08BAED597472762C73A2E17AF0D4935C855F7998E3753D3C5CC11878BD9B71EB.png)

#### Application Scenarios

1. The activity must be of great concern to users and requires real-time viewing or shortcut operations.
2. The activity must have a start time and an end time, and it should not last for too long.
3. Users have a clear expectation on receiving live view messages of the activity. And generally the live view messages are triggered by user operations.
4. The live view messages must be valuable to users.

#### Design Principles

**Content design**

- Displaying valuable information: provides important information about the current event, displays the simplest important content in the capsule, and displays the key content that users are concerned about on the widget.
- Avoiding repeated sending: After the live view is displayed, common notifications with repeated content are not sent for the same event.
- Privacy information anonymization: Do not display user privacy information in a live view. If the information must be displayed, anonymize it.
- Avoiding advertising: Live view notifications should not be employed for marketing or advertising.

**Interaction design**

- Automatic clearing: A clear end event must be set for each live view activity, and the messages are automatically cleared within a proper period after the user process ends.
- Shortcut operations: If necessary, shortcut operation buttons are provided for users to facilitate operations.

**Visual design**

- Compatible with dark and light modes: The display effect of images and highlight colors in dark and light modes must be considered to ensure that users can clearly view key information in both modes.
- Unified highlight color: The same highlight color is used on each display interface. The brand color of an application is recommended. If the brand color is not suitable for text reading, a similar color value can be provided to ensure that the user can quickly capture the application feature for memory.

#### Basic Interaction

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145240.95076772761237582299059691533964:50001231000000:2800:3EC70EC82236C1F05D3717BFE47CF32F0329B973127D3528727E4A134506FA58.png)

Touch a capsule to display a floating widget. The capsule disappears. Touch the blank area of the widget to access the details page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145240.71100514605860179176035178455104:50001231000000:2800:DB2CE4A4D99230FCF1929E020705A55AF21304946A51F2DA2B0F2E8B0CC03643.png)

Enabling the immersive mode: This mode is enabled by default after the screen is locked. Alternatively, users can enable the mode manually by touching the header image of the lock-screen widget or touching the lock-screen capsule.

Disabling the immersive mode: Allow users to exit the mode by using the back gesture, swiping down to collapse the window to a capsule, or swiping up to enter the lock-screen widget state.

#### General Widget Templates

To help users focus on ongoing tasks and quickly view and process tasks in real time, live view provides various widget templates to display visualized process information and brief operations.

- The widget must meet the requirements of most users and provide detailed process information and frequent operations.
- The widget is used to display in the floating state, on the locked screen, and on the notification panel.

#### Template Structure

A widget is composed of the mandatory fixed area, and the optional auxiliary and extension areas.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145240.03034206002433737520879249205847:50001231000000:2800:443DF77938224DDFB7F9E47616570580224EAEE519AE2A5600799FCD66EE2C55.png)

|  |  |
| --- | --- |
| **Fixed area** Application icon on the left: indicates the source of a live view. The system directly displays the application icon.Primary text: briefly describes the current progress.Secondary text: provides details or supplementary information about the current progress.If a main or secondary text is too long, truncate it. The marquee mode is not supported. Control the number of characters properly. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.97570193776115281590830362540651:50001231000000:2800:0400D4FD77891BFBF2B71F00FD670D63594B0F232B9950723F46A88B226CDDCC.png) |
| **Auxiliary area** An auxiliary area is of 44 vp × 44 vp and supports the display of images, capsules with text, icons and logos, and plain texts.Users can upload resources with customized element sizes and alignment modes in a specified area. Truncation is not recommended.The recommended text size is 8 vp to 12 vp (10 vp by default).The extension button is of 44 vp × 70 vp (width) and must be right-aligned within the area.Font of 10 vp (value range: 8 vp to 12 vp), capsule height of 22 vp, and solid color background are set by default. If the auxiliary area is deployed, the width of the fixed area is occupied. You can deploy it as required. Ensure that users can clearly view key information in both dark and light modes. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.16504922414680920194876161019234:50001231000000:2800:C3F57286327DE83446D22CEC55F7A461913A262639848A9DB812B5E6A22D5831.png) |
| **Extension area** Supports progress visualization template, emphasized text template, left-right text template, and live scores template. The detailed design is based on the service type and requirements. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.07093049058472732195641812820046:50001231000000:2800:EAC8255C088F1CAE0268C326CF0557C01BD4ADE9341A9604AC731BD6F264CA99.png) |

#### Template Types

Currently, widget templates include basic templates, progress visualization template, emphasized text template, left-right text template, live scores template, and navigation template.

* The following "application color" refers to a color value that is uploaded by an application and that can represent a brand recognition of the application.

|  |  |  |
| --- | --- | --- |
| **Basic Template** **Applicable to scenarios with few displayed contents and simple operations and without the need for an extension area** If there is no content to be displayed in the extension area, the widget is only of the 1 × 4 size. The icon, text, and auxiliary area rules for a 1 × 4 widget are the same as those of a 2 × 4 widget.Provide necessary functional operations and guidance in the auxiliary area for the 1 × 4 widget configuration. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.05005317032805461070514073875538:50001231000000:2800:8FEB49817C3AE667D856650CEE6A5E9C1F8FF729C168AB062FC3E83476032892.png) |  |
| **Progress visualization template** **Applicable to scenarios that require displaying a complete process and the current step, such as ride-hailing and food delivery** Icon: It can be the source application or service icon.Text: Two-line primary and secondary texts can be displayed to provide the current node information and details. Keywords of the secondary text can be highlighted in one color which must be the same as other custom colors such as the capsule background color.Auxiliary area: Auxiliary information such as offering and merchant images can be added in this area, which occupies the text area.Extension area: The current progress and nodes can be displayed in a visualized manner. Two to five nodes can be displayed and the progress bar can be set in three styles to form different image display styles. It is recommended that the custom highlight color for a progress bar be the same as the text highlight color and capsule background color. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.60386470076373000584433240427626:50001231000000:2800:624B5C38A09E17F55BFCEEDCC87A6C77EEBDC072C33924CFC62BC00BEF486BDA.png) |  |

**Progress styles**

1. You can customize the number of activity process nodes (up to 5 nodes), node icon, and progress bar style. The progress bar indicator (picture area) can display the visual style of the delivery personnel, vehicle, and delivered goods in the specified area.

2. The widget content is affected by the back page due to the opacity and blurry effect of the back board. Therefore, during application design, you are advised to use a round back board to increase the contrast and customize the highlight color of the node back board. If the highlight color is not uploaded, the completed progress is highlighted in blue (#317AF7), and the uncompleted progress is displayed in black and white (10% black/white) by default. If the round back board is not required, design an icon with high color rendering and recognition and display it in the specified icon area. The background color of the completed and uncompleted part in a progress bar are the same as that of the completed and uncompleted progress nodes, respectively.

- To use a system round back board, upload an icon in SVG format. To customize a back board, upload an icon in PNG format. The style without a back board will cause abnormal progress bar connection and is not recommended.

3. When style 2 is used, illustrations such as the delivery personnel can be displayed in a fixed area to temporarily cover the progress bar node. However, the nodes at the start and end of the progress bar must be displayed.

- The picture can be scaled proportionally. The maximum height of the picture area is limited, and the width can be customized as required. Flat and long illustrations are not recommended because they may cause problems such as slow progress movement and unbalanced proportion.

Style 1: Use dots to show the activity progress. It is recommended to adopt the application color for the completed part in a progress bar and node back board.

Style 2: Use a strip to show the activity progress. It is recommended to adopt the application color for the completed part in a progress bar.

Style 3: Use a thick strip to show the activity progress. It is recommended to adopt the application color for the completed part in a progress bar. You can also set the progress bar without a picture to highlight the progress bar style.

Image types

1. Bubble mask: The system provides fixed-size bubble templates. Applications can customize them by cropping to reveal a centered circular area, which has a fixed size of 32 × 32 vp.

2. Custom mask: The system limits the length and width of the mask. The maximum height is 56 vp. Applications provide resources based on design requirements.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.18808312325851029426709248460579:50001231000000:2800:7555FCC95A697D1130B21A04162949CC19BF5EA1556D6FB8B7EF9C22C7B7F470.png)

|  |  |  |
| --- | --- | --- |
| **Emphasized text template** **Applicable to scenarios where some text information needs to be emphasized, such as meal pickup and queuing** Icon: It can be the source application or service icon.Text: Two-line primary and secondary texts can be displayed to provide the current node information and details. Keywords of the secondary text can be highlighted in one color which must be the same as other custom colors such as the capsule background color.Auxiliary area: Auxiliary information such as offering images can be added in this area, which occupies the text area.Extension area: The emphasized text (for example, the text **72988** in the figure. To ensure coordination, English letters and digits are recommended.) and complementary text (for example, **Pickup code**) can be displayed in this area. You can customize the color of the text underline and specify whether to show it. Related details can be displayed on the right. The emphasized text area and picture area share the widget width.a. Underline color: You are advised to use the application color as the underline color. If the application color is not suitable for browsing, a similar color value can be provided to ensure that the user can quickly capture the application feature for memory. The underline length is slightly longer than the text length. b. Picture area: Images or vector illustrations related to notifications of an application can be displayed in a specific style (for example, in the center or on the right) in this area. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.58602201751293084748583962497283:50001231000000:2800:DD48AAF0B998D78C6E4A1D5E2827D486276EF60F6383665390D80D32DC9BBA78.png) |  |
| **Left-right text template** **Applicable to scenarios where information is symmetrical, such as high-speed railways and flights** Icon: It can be the source application or service icon.Text: Two-line primary and secondary texts can be displayed to provide the current node information and details. Keywords of the secondary text can be highlighted in one color which must be the same as other custom colors such as the capsule background color.Auxiliary area: Auxiliary information such as flight/high-speed railway No. can be added in this area, which occupies the text area.Extension area: The departure location/departure time and destination/arrival time can be displayed in this area. The center chart style can be replaced (with the image of an airplane or a high-speed railway, for example) based on the service type.a. When a vector image is transferred, the image is displayed in 18 vp × 18 vp by default, and three dots are displayed on the left and right sides, respectively. b. When a non-vector image is transferred, the image is centered based on the original size transferred by the application. If the height exceeds 32 vp (maximum height), the image is scaled proportionally. c. Note that the picture area has a maximum height limit. Ensure its content remains legible when displayed on cards in both light and dark modes. Avoid using colors that are too similar to the card's background, such as very light tints or dark grays. *The extension area supports two styles: emphasized and balanced, which differ in their font size combinations. The emphasized style employs larger primary text to create emphasis, whereas the balanced style uses a relatively smaller font size to accommodate more information. The style can be set via the [FlightLayoutStyle](https://developer.huawei.com/consumer/en/doc/harmonyos-references/liveveiw-liveviewmanager#section1181383342218) field, with the emphasized style being the default. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.01982620568420584108393788714840:50001231000000:2800:BC82CA16E19ED33A1B618272D8903CC9B55C6AE3DA3D0AACD8ADCFE74EA77952.png) Emphasized style ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.68925033191732411244772197064161:50001231000000:2800:487AF18E58039398E4F1580640ABDA4DEBA3367F931F7BB3378CE32F0E5C9D63.png) Balanced style |  |
| **Live scores template** Icon: It can be the source application or service icon.Text: Two-line primary and secondary texts can be displayed to provide the current node information and details of a competition.Extension area: Names and logos of two teams are displayed with the real-time score. You can choose to display the auxiliary information or **VS** in the middle area between the two teams.a. Use a PNG image without a back board as the team logo picture for display. b. Elements (such as section, time, and competition name) to be displayed in the middle area between the two teams are customized by the competition. c. If a team name exceeds the maximum length, use its abbreviation or truncate the name. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.79251859504394640463609300727555:50001231000000:2800:BA388F6671476EA0DF2FBE6FCF0AD5BD6ED1378DEC606A913376BC535A7C2C51.png) |  |
| **Navigation-dedicated template** Image on the left: displays the main direction of the current navigation.Right auxiliary area (56 × 36 vp): displays the application's logo by default (see "Default" in the figure). It also accepts custom resources. The display can be controlled via methods like transparent borders (see "Example 1" and "Example 2" in the figure), with the resource centered and right-aligned by default.Extension area: displays lanes evenly based on the number of lanes (1 to 11 lanes can be displayed). Note that the primary and secondary lanes should be distinguished by colors to facilitate user understanding.To ensure proper rendering in both light and dark system modes, the system applies a recoloring capability to resources. (1) When providing lane information resources, use PNG or SVG formats. If resources in other formats (like JPG) are uploaded, they will be displayed as-is and will not support recoloring. (2) For resource output, primary and secondary paths must use the same color with varying opacity. Dual colors are not supported, as they can lead to loss of information in the icon resources. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145241.85981369283474686336261622600636:50001231000000:2800:32D2FAEFB666A3C018DDF06D3120D0B9536735B065E1F92FD090AAE697E57DD1.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145242.26633943334020975350150580010541:50001231000000:2800:679BAE6B2ED57FA165CF5CF00F4FF5AC06591532B151110F2B58C461C7E0648A.png) |  |

#### General Widget Template Usage

Select the most suitable display style from the preceding templates based on different nodes of a task for the service.

For example, in the ride hailing scenario, use the emphasized text template to display the license plate number and the progress visualization template to display the real-time distance to destination after the passenger gets in the vehicle.

You can also use the visualization progress template to display the entire service process.

Example 1: Use different templates to display information in different phases.

Highlighted when the driver picks up the passenger: vehicle color and license plate number.

Highlighted after the trip starts: distance to the destination and estimated arrival time.

Example 2: Integrate information and update the information in the same widget.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145242.97257789680113293901777499453962:50001231000000:2800:CF075A0C08D082688631D32C593F5A1D2701B0D3EFA3CC7A18D5DB0C32021F61.png)

#### General Capsule Templates

The live view is displayed through a combination of hardware and software integration on devices with a centered punch-hole camera. It dynamically interacts and coexists with fixed status bar elements (such as time, signal, and battery indicators), resulting in adaptive layout adjustments.

The capsule must display the most minimalist and critical content, ensuring users can grasp the information at a glance.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145242.16919150862207144794577355695520:50001231000000:2800:87EE27E394FDB3CC9E4B4EC8696F8E60EECB866224F2B095B4DCDE59BC428796.png)

**Scenario Types**

The live view capsule is centered on devices with a center punch-hole, leveraging hardware-software integration. On devices with a side punch-hole or no hole, it is positioned on the left.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145242.34645935808326275465660658945054:50001231000000:2800:60B912AA0A31E8B2E25341D869A2EC12DD64CDF583EE6AF00E5C1838AEC18EF4.png)

**Common capsule elements**

1. Capsule: The system provides a default style with a subtle black gradient or solid black with transparency (#000000), which adapts automatically based on the context.

2. Icon: It serves to indicate the service or application source. A custom service icon or application logo must be provided to enhance readability and identification of the capsule.

3. Text: You can upload one or two segments of text, which must be concise to avoid redundancy and excessively long scrolling marquee effects. The color is fixed at #FFFFFF and cannot be customized.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145242.36956126785488219533684467264283:50001231000000:2800:E22CD5AFF20CC32F44C1459DBB0B0D490E7A3333E290BF29A12D3141EEBDEA73.png)

4. The auxiliary icon area provides a circular slot on the right (clipped by the system) for displaying secondary visual information, such as a traffic light countdown.

* Spatial priority: The secondary text area will be compressed by this right-side slot. When space is insufficient, the text will be truncated and fade out gracefully.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145242.75810453402225420164830888747299:50001231000000:2800:B39D23F080C410F76DE7E7C0E41F79C5ED81EE2F396E3363B7AB23CC7DF56594.png)

**Icon design principles**

1. To ensure capsule consistency and visual appeal, the system will crop icons into a concentric circular shape. Specific resource requirements and cropping effects are as follows:

Vector icon resources: Must include safe margins for cropping to prevent key graphic elements from being cropped.

Application icons: Avoid additional margins to ensure complete fill and prevent irregular polygonal cropping.

2. By default, the system will generate a circular plate behind the icon using the provided brand color. Any custom color effects beyond this must be baked directly into the icon asset.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145243.58653974316937627527696470844689:50001231000000:2800:17EF0FDC8203EED92ACCA1256F2D2D62E2589E884F78966729C9430097002575.png)

**Text layout principles**

For single text segment, the icon is displayed on the left, and the text is displayed separately on the right. For dual text segments, the icon and the primary text are displayed on the left, while the secondary text is displayed on the right.

To ensure overall capsule aesthetics, information efficiency, and a comprehensive user experience:

1. Adopt the dual-text layout where possible.

2. Break down excessively long single text segments into dual-text format.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145243.27132874384399777595817451035919:50001231000000:2800:F58B08F18E38B47D1DC2C9BF84FD0D55B473FA6244456AABEE5911002AB0088C.png)

**Text length principles**

To ensure adaptive display across various device screens (including those with single and pill-shaped cutouts):

1. Recommended character limits: 1 to 3 Chinese characters for the primary text and 1 to 6 Chinese characters for the secondary text

2. If overlength text is provided: Display with fade-out effects based on available space on different devices, with marquee scrolling support.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145243.54994405987661868292512049722264:50001231000000:2800:59AF4BD1DBF3F6DECA5AA13C977C22BBF63395A8185ED78749879DE72B8B472A.png)

**Marquee design principles**

1. To avoid usability issues caused by simultaneous scrolling text on both ends, only the secondary text (right side) supports marquee scrolling.

2. In dual-text layout, if the primary text is too long, it may be truncated without scrolling; if the secondary text exceeds the limit, it scrolls twice before stopping.

Conclusion: Prioritize concise primary text + moderately longer secondary text. Avoid excessively long content to ensure optimal display.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145243.69689850561838629120807583603108:50001231000000:2800:D045ECE834514E821843655AC38EA8D0B4A40591B2C0EC0857B6316DA7F6377F.png)

#### Lock Screen Templates

To help users focus on ongoing tasks and quickly view and process tasks in real time, live view provides various widget templates to display visualized process information and brief operations.

#### Lock-screen Capsule

The most important content and operations need to be displayed in the lock-screen capsule, so that the user can quickly obtain information and perform key tasks.

The content in the fixed area and auxiliary area is displayed, which is the same as that in the live view widget.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145244.69279029853133902048610610869219:50001231000000:2800:46685639E52B435F62735A5718804B779F7BBBF326F12C5CE6A526089907EC36.jpg)

|  |  |
| --- | --- |
| **Fixed area** Application icon on the left: indicates the source of a live view or is a service-dedicated icon. For the former situation, the system directly displays the application home screen icon. For the later situation (such as the navigation arrow), upload a 36 vp × 36 vp image to avoid being cropped by a circle mask.Primary text: briefly describes the current progress.Secondary text: provides details or supplementary information about the current progress.Ultra-long main and secondary texts are truncated and displayed in fadeout mode, with support for marquee mode. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145244.62662853562775156677654224298356:50001231000000:2800:017B9DFC0DF7ADB33769D6328E5D8CE542F93362B6D6E2D3D95ADB839543596B.jpg) |
| **Auxiliary area** Auxiliary area: 36 vp × 36 vp.Supported display: images, capsules with text, icons and logos, and plain texts. Users can upload resources with customized element sizes and alignment modes in a specified area. Truncation is not recommended.The recommended text size is 8 vp to 12 vp (10 vp by default).If the auxiliary area is deployed, the width of the fixed area is occupied. You can deploy it as required.The extension button has a width ranging from 36 vp to 70 vp and must be right-aligned within the area.a. Font of 10 vp (value range: 8 vp to 12 vp), capsule height of 22 vp, and solid color background are set by default. b. You can customize the background color and transparency. Ensure content visibility against both dark and light backgrounds. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145244.73790265981668915772806550811619:50001231000000:2800:693D81A07B59549056C72D1697C73CB3C53E29885C5C86CF869A20F4AE9DA76F.jpg) |

#### Lock-screen Immersive Live View

To help users quickly view the task status and perform quick operations on the locked screen, live view displays more data in a visualized manner and provides more quick operations with screen locked.

The lock-screen immersive widget supports visualization area, fixed area, auxiliary area, and extension area. The data in the fixed area, auxiliary area, and extension area is the same as that in the live view widget. The visualization area is mandatory for the lock-screen immersive widget.

**Visualization area**

Supports real-time update of processes on the locked screen. If the extension area is not displayed, the proportion of the visualization area increases.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145244.25641746773337658082354563244859:50001231000000:2800:138CB0609E1553C4A0CBFE032473B102958BD0229679C1004C5ED0E11D77D911.jpg)

Currently, maps and static images can be accessed. The map visualization area supports interactive operations such as map dragging and zooming in or out, which are applicable to scenarios such as navigation, ride hailing, and food delivery. Static images in the visualization area can be displayed and refreshed, which are applicable to scenarios such as music and sports events.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145244.13136796324749194387066165047833:50001231000000:2800:C95475E9D56865F7C939AC613B96B0358F7577A087E8616B1C8E22EE21EFBFD0.png)

#### Ultra-Long Text Display Rules

Design the text content based on the available width and recommended text length of the widget or capsule.

1. It is recommended that the character string be completely displayed and the number of characters be properly controlled.
2. The Marquee mode and line breaks are not allowed. If the content cannot be completely displayed in one line, the content is truncated with ... displayed.
3. If there is an auxiliary area, the text display space in the fixed area is occupied, and the number of displayed characters decreases.

#### Widget Fixed Area

Without an auxiliary area: A maximum of 23 English characters or 16 Chinese characters can be displayed in the primary text. A maximum of 28 English characters or 19 Chinese characters can be displayed in the secondary text.

With an auxiliary area: A maximum of 18 English characters or 13 Chinese characters can be displayed in the primary text. A maximum of 22 English characters or 15 Chinese characters can be displayed in the secondary text.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145244.99842783369695619064367197094524:50001231000000:2800:C2451E019E6DD8F9FBD7BD8752D2F3D2608BB44BD922B5A9E583265C925FA3FE.png)

#### Widget Extension Area

Emphasized text template: A maximum of 20 English characters or 13 Chinese characters can be displayed in the complementary text. A maximum of seven English characters or nine digits can be displayed in the emphasized text.

Left-right text template: The primary text displays time in HH:MM format. A maximum of eight English characters or five Chinese characters can be displayed in the complementary text.

Live scores template: A maximum of eight English characters or five Chinese characters can be displayed in the complementary text.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145244.85821145533226679520826798930842:50001231000000:2800:D8C2453E877563759F1F63758EC978096512C2B777E44DADF79D5B0B89FC217E.png)

#### Lock Screen Templates

**Lock-screen capsule**

Without an auxiliary area: A maximum of 15 English characters or 10 Chinese characters can be displayed in the primary text. A maximum of 18 English characters or 12 Chinese characters can be displayed in the secondary text. Ultra-long main and secondary texts are truncated and displayed in fadeout mode, with support for marquee mode.

With an auxiliary area: A maximum of 11 English characters or 8 Chinese characters can be displayed in the primary text. A maximum of 14 English characters or 9 Chinese characters can be displayed in the secondary text. Ultra-long main and secondary texts are truncated and displayed in fadeout mode, with support for marquee mode.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145245.52680207440235195983436013649612:50001231000000:2800:DEA11652FF11F669363D12595DD75A7F2F7A9868CF118E3FBC7B189253E6C2A0.png)

**Lock-screen immersive live view**

(1) Widget fixed area

Without an auxiliary area: A maximum of 19 English characters or 14 Chinese characters can be displayed in the primary text. A maximum of 26 English characters or 17 Chinese characters can be displayed in the secondary text.

With an auxiliary area: A maximum of 15 English characters or 11 Chinese characters can be displayed in the primary text. A maximum of 21 English characters or 14 Chinese characters can be displayed in the secondary text.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145245.64218618162858118451799085393183:50001231000000:2800:3E8DC7A09CC05D5568CFBBCDDF5F8FD2261F21C15334C46E2A904476DB59E7E0.jpg)

(2) Widget extension area

Emphasized text template: A maximum of 20 English characters or 13 Chinese characters can be displayed in the complementary text. A maximum of seven English characters or nine digits can be displayed in the emphasized text.

Left-right text template: The primary text displays time in HH:MM format. A maximum of eight English characters or five Chinese characters can be displayed in the complementary text.

Live scores template: A maximum of eight English characters or five Chinese characters can be displayed in the complementary text.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145245.74066677266854810677455980622388:50001231000000:2800:85E971F2747BE89578F5AB7808D75B8D302D133E51E802DA62D5542354C8DBCB.png)

#### Design Templates and Resources

Applications can customize the content to match their own scenarios using the live view notification style templates.

[HarmonyOS + Live view notification style templates.zip](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260202145245.00203353194797640956700758923474:50001231000000:2800:FBF8F6B371FC39D9215CE552CB8D007D0CD23ABB51C682A496FBD5B16F03D0B8.zip?needInitFileName=true)(.sketch)

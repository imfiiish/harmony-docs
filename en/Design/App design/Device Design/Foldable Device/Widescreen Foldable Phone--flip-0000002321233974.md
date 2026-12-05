---
title: "Widescreen Foldable Phone"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/flip-0000002321233974
fileName: flip-0000002321233974
lang: en
section: "Design > App design > Device Design > Foldable Device"
updated: "2026-02-13 07:50:09"
---
# Widescreen Foldable Phone

A widescreen foldable phone is a type of foldable phone. When unfolded, it is a bar phone. When folded, the size of the phone is half of the unfolded size, making it more convenient to carry. Compared with the internal screen, the external screen has a smaller size, which imposes higher requirements on application display and operation and requires targeted design.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155001.42023351076342595160988358042895:50001231000000:2800:B0D5EF2DF9FE3C69E4156830A3F5599C2861C6037B45A36489AABB6DFC144188.png)

#### General Requirements on Basic Experience Design

#### Layout Integrity

When a foldable device is in the folded/unfolded state or switched between landscape and portrait modes, the UI elements such as images and videos in the application window cannot be misplaced, truncated, deformed, or blurred.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155001.13804613514508502256464972097279:50001231000000:2800:F9B780FD3B6DE79E9EE236F9FB945B9AFF5DC6A4514CAD08CD087BFD049CCB24.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155002.78043347314344079011569060469475:50001231000000:2800:9CE64C344D2FD0708D2BC325456DAA8415E172221517EA7A426848B0205AABC0.png) |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155002.83299494372531997932520481291476:50001231000000:2800:351D40AB0431C48856B1212F4A5CD97D442C9962990A0C0C3C514FBAE94159A7.png) Not recommended (incomplete pop-up window) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155002.61057691990072200935951762440909:50001231000000:2800:DB4FE826BA75C2AD18C550D9F334D92F247D19E49A070428B23583BAC81553B9.png) Not recommended (incomplete video display and elements overlapped) |

The size of the text and icons on the external screen should be the same as that on the internal screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155002.41113326746254132748957296947757:50001231000000:2800:7E4CF286D95DB420DFB3B1760AD9488E16D6005A2C95C3E899959C02A77E1574.png)

#### Navigation Bar Adaptation

The navigation bar is not displayed on the external for more vertical space.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155003.75157186710098221713205627672859:50001231000000:2800:D92EC34AD0142A9C998B8E499513AFB649CB950DFFF52E6AAEDC9BB4A3BBB767.png)

#### Status Bar Adaptation

The status bar is hidden on the external screen for more vertical space.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155003.62457874396670925254425952527633:50001231000000:2800:35F70F7BAAF6E67C4C1A525BAA4C8564F4F158AAD313E063B5B9FC3EF5AD9C3A.png)

#### Multi-Window Adaptation

The external screen does not support floating windows and split-screen view. For the floating windows or split-screen view displayed on the internal screen, the focus window will be displayed in full screen on the external screen, and the non-focus window will be moved to the background after the device is folded.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155003.94354326018847190499024593779601:50001231000000:2800:F42AA3DE112F138C7FADE7EE454CC3DB65417AC487BC48B621441FA1F574A79B.png)

#### Picture-in-Picture Adaptation

The external screen supports the picture-in-picture (PiP) feature, allowing users to start PiP by tapping the PiP button or swiping up on the video details screen.

If a PiP window has been opened on the internal screen, the window seamlessly gets displayed on the external screen after the device is folded.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155003.34909843136697221526399427598716:50001231000000:2800:76D8EE2F4A9862B626AB657B425F4B5C4F621F9C04BD6D063F35F71A13BC491E.png)

#### General Application Architecture

The basic layout structure of an application is as follows:

- Title area: The title, subtabs, and search icon are displayed in the title area at the top.
- Content area: The content area displays the main content of the page. Common content areas include lists, grids, and waterfall layouts.
- (Optional) Bottom area: The bottom area is an operation area, which typically includes bottom tabs or a toolbar.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155004.46992804263002300162377658353888:50001231000000:2800:75593CCBABE097596B93E883CFC2E05DE4A21FD876675DCE30C2BBC066DD3EE5.png)

(General architecture of the internal screen)

The application architecture of the external screen should be the same as that of the internal screen to ensure that the features and display are complete and interactive.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155004.86845901694068441319939794263450:50001231000000:2800:63CF73D826D50096B7DED30101A637097AA16C2AB665F14AE5391D5929BA38FF.png)

(General architecture of the external screen)

**Waterfall Layout**

- When the device is folded, the application UI complies with the basic layout structure to ensure normal feature operation.
- The content that cannot be displayed on the current screen due to window height changes can be viewed by scrolling. During the swiping, the top and bottom structures such as the title bar and bottom navigation bar can be temporarily hidden.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155004.64630459162023238673600564475463:50001231000000:2800:4BCE01EC9EC6FDDE40C705976C4BA736EC628D9C604992551A431DB9553BC9EB.png)

**Fixed Layout**

In the fixed layout of the external screen, elements on the screen should allow a certain amount of compression and shape adjustment to ensure that the content is completely displayed and features are complete and interactive.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155005.31661448781101585576001866073537:50001231000000:2800:09CBDCD290F11E91C8B1CFEE43056BA4E8112C479029E2905F61180DD3B8ACCF.png)

#### Using Swiping for Immersive Experience

The external screen has a small screen size. To facilitate browsing and information obtaining, you can use the swiping or tapping method to hide controls such as the title bar and navigation bar at the top and bottom to provide more information.

**Hide all**

When the user slides on the application content area, hide the controls at the top and bottom to help the user focus more on the page content.

For details about the development guide in this scenario, see [Sliding for Immersive Browsing](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-purax-guide).

**Partially hide**

When the user slides on the application content area, hide some of the top and bottom bars to increase the visible space of the content area, while retaining lightweight content to ensure that necessary features can be used.

#### Banner Adaptation

The banner area of an application is displayed in immersive mode at the top of the screen. The banner size of an application on the external screen needs to be compressed, and the maximum height cannot exceed 60% of the screen height. After the compression, make sure that the image and text are not distorted and the core content is completely displayed in the window, for example, a video application.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155005.73134395948703897706609381951140:50001231000000:2800:2C1931C31738048F663AF0D7ECA261C06B7B576B8E0537261D6552F2453DEBE9.png)

#### Component Adaptation

#### Title Bar

The large title of an application on the external screen is displayed as a small title to reduce the blank area and increase the display space for core content.

For details about the development guide in this scenario, see [Title Bar Adaptation for the External Screen](https://gitee.com/harmonyos_samples/SmallWindowScene).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155005.45891078734643235700241398076100:50001231000000:2800:C9B090811E3BCE4B3ACE9B9816AD8F91A18D4166C94428D84893BA12D2EDB63B.png)

#### Search Box

The search box of an application on the external screen is switched to a search icon and displayed in the same row as the title bar.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155006.28316149745223238619167138893443:50001231000000:2800:DD16D22B2D4814DB0DE83D7AFBCF5138F6023721553D8C77542D373396FF741C.png)

#### Index Bar

The external screen uses a segmented index bar. Users can hold down on a specified segment to select a letter for indexing.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155006.12531571773259038765620384946758:50001231000000:2800:64B3DD38917468761AD800C9C240C7821D40D4093C69AFA3752C3EFCA9A8FF96.png)

#### Dialog Box

It is recommended that you use the system pop-up box component to better adapt to different screen sizes and maintain consistent experience.

Pop-up boxes include system pop-up boxes, privacy statements, permission pop-up boxes, prompt pop-up boxes, Toast, and operation pop-up boxes.

The pop-up box on the external screen must be completely displayed on the screen, including the pop-up box body and interactive objects (such as buttons) outside the pop-up box body. The maximum height of the pop-up box displayed on the external screen cannot exceed 90% of the screen height.

For details about the development guide in this scenario, see [Dialog Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-purax-guide).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155006.44088208027934710342434299924779:50001231000000:2800:8567C4C32806B8E890CA48C2F34940CCD48869EDAECD8D4D9171A8FB83FEB070.png)

#### Sheet

The sheet component must maintain its complete functionality on the external screen. The content beyond the window can be viewed by swiping. The sheet's maximum height is limited so that the sheet stays at least 8 vp from the top of the window.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155006.15617151247997172430881502439336:50001231000000:2800:E31889F7BB0270E6E6D25F20E9D2423A049A196784B202593FE551E165392547.png)

#### Typical Scenarios

#### Image-Text Details Page

**Single image**

On the external screen, an image-text content details page is displayed with the image above the text. The image is resized proportionally, and its height cannot exceed 60% of the window height. Make sure that the image and text are displayed in the window at the same time.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155007.00431981826524905148597602327488:50001231000000:2800:EF9AC7EDC6A3305CC6CF27AA3173B1D7C2F4938AD785D7EE275EB2E6A36159F5.png)

**Multiple images**

On the external screen, an image-text content details page is displayed with images above the text. The images are resized proportionally, and the original images that are displayed by swiping are displayed in the extended layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155007.36857804707947575637537852488323:50001231000000:2800:94B4ADAA0AE95CF77515C9A8907FA35D4B74079BA0E3B95ECBABE18D7BD5ED50.png)

#### Long Video

**Video playback details**

- The video image area of the video application on the external screen is completely displayed in the window, and a fixed area is set at the top.
- When you swipe up on the page, the fixed area at the top can be resized proportionally to 40% of the screen height. Swipe down to restore the area.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155007.14518499105919526318780213846047:50001231000000:2800:6E9588454D2872C286AABCF25C903C8AB4DB74B912D52B5B2E509276C2DAFF49.png)

**Video playback in full screen without rotation**

The video is played in full screen on the external screen. The window does not rotate and the current direction is retained.

#### Short Video

**Short video playback details**

- The video area of short videos and live broadcasts is complete on the screen.
- For video windows with a horizontal aspect ratio (16:9, 21:9, or 4:3), ensure that the width fills the screen and the height is adaptively scaled.
- For video windows with a vertical aspect ratio (9:16), ensure that the height fills the entire vertical content area and the width is adaptively scaled.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155008.19938035082066754219562731221462:50001231000000:2800:3C78E561B2700ADB8C87C4DB53F37C0A68B72A8FA09765C1FB5147C70997696F.png)

**Side component**

The side components of an application on the external screen should avoid being cut off or overlapping, and they should support swiping.

**Live broadcast bullet comments**

For a live broadcast application on the external screen, the maximum height of bullet comments at the bottom of the application screen cannot exceed 50% of the window height.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155008.53737310940698011735689674048778:50001231000000:2800:ABA683BE9522F0427701D9C0632C3CBC24D8C0CCE7D7A9F07F4F842FDC44EE40.png)

**Comment area**

- The default minimum height of the comment area of an application on the external screen is 40% of the screen height.
- The comment input box must be completely displayed.
- The comment area can be pulled up to occupy the full screen, and restored when being pulled down.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155008.30609154984764293067103548550472:50001231000000:2800:C1FBD7BD45866EF678B4FE3C2E367BC52B48A10B6F56CFB962FF04CC118A9B75.png)

**Login page**

- Minimize the blank area.
- Fix the operation areas at the top and bottom.
- Make sure that the content can be viewed by swiping when it cannot be displayed completely on the screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155008.93599299742459254582852743021193:50001231000000:2800:FE55E815D2E9FE9A8A21E98400D126EDEE9ACC633842B26D8868BAB325611894.png)

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155008.81709382988979706076538187866174:50001231000000:2800:867BF80BEF1171B51C05137FDD4D1F8F52354D0CFEE600EEDDCEF0190482FF08.png)![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155009.90648379890699571809957175066490:50001231000000:2800:C4F0B6C44BAA2EE43193561F7965B0CA3B00A22B4AA8CC6108CF0010B65DA166.png) Not recommended (elements overlap) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155009.06303523123876738391628377743513:50001231000000:2800:6C980C8D28E8A2D70A7FF49951F689A17D4E536FBB982D61425679DCE7B5D169.png)![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155009.56673601839801715308849764602427:50001231000000:2800:8EE18F1EB9E1F8B9BAF16977041C01B7340816B457C1ABA611297178A81813AF.png) Not recommended (The page layout is fixed and cannot be scrolled, causing content being cut off.) |
|  |  |

---
title: "Window Framework"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/window-0000002321868010
fileName: window-0000002321868010
lang: en
section: "Design > App design > Device Design > Computer"
updated: "2025-10-31 09:17:25"
---
# Window Framework

Users view and interact with application content through windows. On computers, a window can be viewed and operated as an independent object. Generally, users can open, close, resize, minimize, and maximize it. It also supports split-screen view.

**Main Window**

A main window is used to display the currently used application. Windows of different applications can be cascaded, but generally, only one main window on the desktop is active.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171722.40516503029596258656820725210211:50001231000000:2800:BC97ED8CF2EF840D19BADDBB5F7475F3BCD77FFB866F26C04A3C6D018831C3FA.png)

**Subwindow**

Subwindows, launched from and dependent on the main window, can be classified as modal or non-modal depending on the application scenario. When the main window is closed, the subwindows are closed as well. Subwindows can also be moved and resized as required.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171722.69404737757249069322576001502598:50001231000000:2800:3EF6B561899211BEEF0C78B38E114F21689E316EA9F4DAEC8D6CE8A07AD21EE9.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171722.32140775612673980400672604594482:50001231000000:2800:B560E0FDA3CACACD40E7A7416D3E53D21FCEAF32F69B4C66C587095A1583A6AF.png) |
| **Modal window** Before a modal window disappears, the application beneath it cannot be operated. It is recommended that a modal window be in the middle of the screen. When the window appears, the main window beneath it is covered with a black overlay. A modal window moves relative to the main window, and is minimized when the main window is minimized. | **Non-modal window** It is a more independent subwindow, which can be operated in collaboration with the main window. It is recommended that a non-modal subwindow be at the operation position. When the window appears, there is no black overlay on the main window beneath it. A non-modal subwindow does not move or minimize with the main window. |

#### Window Composition

A window consists of a container layer and a content area.

The container layer is used to display the application brand and control the entire window. It usually contains the title and buttons such as the minimize, maximize, and close buttons, and supports window operations.

The content area is used for users to interact with application content.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171722.21798634514120680242371561094400:50001231000000:2800:68631A3F8CB848287626254530B1B50AC322FF66088A883426D40271EE93A18C.png)

#### Container Layer

Mandatory elements: window controls (maximize icon, minimize icon, and close icon)

Optional elements: application icon and window name

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171723.14771189816238401236094793075550:50001231000000:2800:DCC093A018D2640AB98BBDC1ADEABF66F252B7D275BEB4C5A20472B8A4AFEFB5.png)

The height of the window title bar can be customized. When designing computer applications, you are advised to combine the application toolbar with the window title bar to reduce the number of layers on the top of the window, so that the content area can contain and display information more efficiently.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171723.72714718252207152817145670373502:50001231000000:2800:8968A0DE0F20E0B5D76C4D2ABABA3677C47F5F93514711BDC464A0839C54EE4B.png)

Compact 40 vp: Content can be customized when components such as toolbar and search are not required.

Default 56 vp: applies to common components such as title bar, toolbar, and search bar.

Medium 64 vp: applies to the toolbar with icons and text. When users switch the toolbar display type, the column height changes accordingly.

Large 72vp: The value can be extended to the maximum value if required.

**Application examples:**

|  |  |  |
| --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171723.35949768509105482810846807534809:50001231000000:2800:502C819A507E01B316F346092F8B430B7192E8B9ACB48468C55D065FD0020EF7.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171723.93860952161090450509069024811512:50001231000000:2800:33D432E0FBE85EC01EABA9924F0E0E093DF70C92C42B8385AF72AA3DE3253CE7.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171723.25815246154364510890192836302820:50001231000000:2800:C2FCED9255F60882C24A87F584B5D99E7C48E4FB643804D427A93E872A5643D6.png) |
| Browser: Use a compact title bar to save space on the top. | Notepad: Use the default title bar to contain common editing tools. | Weather: The application background covers the entire window, making it more immersive. |

If an application is not adapted to the system, the window provides the default title area background, application icon, application name, and window control button. Design the top area based on the application scenario to avoid using only the basic title bar.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171723.56540854536983417377333931637447:50001231000000:2800:3AFAC1915D0740A0421FE74E4DBEF33746C204DFF913CE5C3731A50985E9A9D6.png)

#### Content Area

The content area is where an application displays information. Pay attention to layout changes caused by window resizing and apply responsive rules to ensure an optimal display.

Common content area layouts include single-column, dual-column, and triple-column layouts. For details about the layout adaptation and responsive rules, see [Application Layout](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/app-design-0000002353509845#section195431623181117).

#### Interaction Rules

The window title bar provides the maximize, minimize, and close buttons. Users can also double-click the title bar to maximize the window or restore the window size.

When the window is maximized, the status bar and shortcut bar are retained by default. Users can change the setting to automatically hide the bars. If necessary, applications such as video and game applications can be configured to enter the immersive full-screen mode.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171723.99050738991875662921002880822300:50001231000000:2800:280F619B4E00EEB2DDB25F2BA8F8E40312F0D89B8DCE8F83CA75A83D68C04F78.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171724.60403392845938325288464487583069:50001231000000:2800:14F74CFB4D2298D139F7F922E062ED13C48F03F93EF9411EDDA4ADEBE923CA81.png) |
| Maximized by default | Full screen |

#### Visual Rules

#### Window Size

Windows are displayed in the default size when they are started for the first time. The windows can be stretched to any size and can be maximized or split. During design, in addition to the default size, you should also consider the responsive rules to ensure that the window display is proper when the window is maximized, split, or minimized.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171724.19625154969715232603902955312114:50001231000000:2800:878219C6F442106FCCCC85328A8AD6D1FB09D05DD8119174FE92E1A100864552.png)

Default size: 1200 x 800 vp (reference value)

Minimum size: 360 x 240 vp. It can be set to a value greater than this value as required.

#### Three Window Buttons

The maximize, minimize, and close buttons are arranged from left to right in a window.

|  |  |  |
| --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171724.01412964847295528989202251788705:50001231000000:2800:E8B7671339F51CB2741C334F44D1573C8E6078B451D99387327A68AAC67A842F.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171724.69858644533307254362493795594901:50001231000000:2800:5EC06CB2FC218D1DF005BCB8D44606657FFE55A7FA7657C0A76144AD98300C6C.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171724.83644106816459413609870687989291:50001231000000:2800:CE8ABACEB10338994405C5C7BCEC88BDCDEFC4142D849AC134B55386B5F8EFF4.png) |
| Default state | Hover | Click |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171724.14242289166531835208805350976129:50001231000000:2800:201C0E5C54BDDE829D8B2832347EC74AB9CE1275FAAD5B01A0DBB0E73196C375.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171724.81614437295409728196989689994608:50001231000000:2800:A0DD6BB74A8F1EBF2E1179EF34201C208C6ACA55B9450B8428A1572F76DE42E8.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171725.90447363723114483291894311406292:50001231000000:2800:C1171B89745842FFB985D60DFC5AF298D873715DABB9F906A21C51FAF6F2A901.png) |
| Default state | Hover | Click |

#### Dark/Light Mode

Applications need to adapt to the Dark/Light mode of the system.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171725.74804755988816162230953744283635:50001231000000:2800:1C1DA9312EE828A95FF13EE2829C849B2C376A882182CFC91025B5B1E223DACF.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171725.55377078931049300351259531388953:50001231000000:2800:0D80005697B9BC7BC7B545859C7D6BDCAFE1451CF8C3280D132B4777B475EF3E.png) |
| Light mode | Dark mode |

---
title: "Multi-Window Interaction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-multi-window-interaction-0000001795392917
fileName: system-features-multi-window-interaction-0000001795392917
lang: en
section: "Design > App design > System Features & Capabilities > System Features"
updated: "2025-10-31 08:49:29"
---
# Multi-Window Interaction

Large-screen devices, such as foldable devices in unfolded state and tablets, have advantages such as concurrent running of multiple tasks and efficient task processing.

The system provides three types of multi-window interaction modes: floating window, split-screen mode, and Picture in Picture (PiP). These modes provide better experience for users in running multiple tasks concurrently and processing temporary tasks conveniently on large-screen devices.

#### Multi-Window Modes

| **Mode** | **Positioning** | **Experience Benefit** | **Applicable Scenario** |
| --- | --- | --- | --- |
| Floating window mode | Used to temporarily process another task when there is already an existing task or concurrently process multiple tasks during a short period of time | Fewer switchovers between tasks | Concurrent running of multiple tasks in multiple applications Concurrent running of multiple tasks in a single application |
| Split-screen mode | Used to run two applications or tasks concurrently for a long period of time | Multi-task concurrency | Concurrent running of multiple tasks in multiple applications Concurrent running of multiple tasks in a single application |
| PiP mode | Used to process tasks and run the current application or another application concurrently in a specific scenario | Concurrent execution of multiple tasks in specific scenarios | Video playback, live broadcast, video conference, video call, and cockpit driving video recording |

#### Basic Requirements

- Good layout

Applications should elegantly adjust across device sizes and orientations, ensuring consistency across layouts. You should perform responsive design for application element layouts to adapt to different screen sizes (including full screens, floating windows, and switchover between split screens), orientations (including portrait mode, landscape mode, and rotation between them), and system adjustments (including system font changes and system display mode adjustments), thereby avoiding element display errors and maintaining a highly available and good layout.

- Special processing for the layout in a window

In the floating window and split-screen window, you need to reserve space with the height of a horizontal bar on the application page to avoid overlapping between the drag-and-drop bar and the tappable area at the top of an application. Overlapping between the two areas may prevent users from performing operations on applications. The system status bar needs to be hidden in a split-screen window.

- Continuity of application tasks

When an application is displayed in a split-screen window or a floating window, the application should not be interrupted unexpectedly. For example, the application will not restart or exit unexpectedly during switchovers between different screen modes, rotations between portrait and landscape orientations, system font changes, and system display mode adjustments. Besides, the tasks previously running on the application can quickly resume and the related status can be retained to provide users with good experience with high continuity.

- Concurrent running of multiple tasks

For example, a user is playing a game or watching a video while using another application. As long as the game or video application is still displayed on the screen, you must ensure that the game or video keeps running properly and that it will not be suspended due to the use of another application by the user.

- Audio conflict handling

During video or music playback, if a user starts another application on the screen and triggers a new audio task, you must ensure that the original application can process the audio as expected by the user, for example, temporarily suspending the audio or video or decreasing the volume, to ensure that the user can hear the sound from the new audio.

- Multi-window experience switch

Users can tap the horizontal bar at the top and drag and drop to switch between split screens and floating windows. In this way, multi-window experience integration is implemented.

| **Window Switchover** | **Interaction Mode** |
| --- | --- |
| Floating window to split-screen mode | Tap the horizontal bar on the top of a floating window, and drag and drop it to the left or right edge of the window. |
| Split-screen mode to floating window | Tap the horizontal bar on the top of the split screen, and drag and drop it to the middle of the screen. |
| Left-right split screen swap | Tap the horizontal bar on the top of the split screen, and drag and drop it to the other side of the screen. |
| Switch between PiP and floating window | Not supported. |
| Switch between PiP and split-screen mode | Not supported. |

#### Floating Window Mode

A floating window is used to temporarily process another task when there is already an existing task or to concurrently process multiple tasks during a short period of time.

For bar phones and foldable devices in the folded state, only one floating window can be expanded per screen. Tablets and unfolded foldable devices allow for a maximum of two floating windows to be expanded simultaneously on a single screen. Floating windows can be minimized and collapsed into the sidebar for easy access. They are designed for quick interactions in immersive scenarios, like replying to messages while gaming or watching videos, or using the calculator during online shopping sessions.

#### Floating Window Ratio and Adaptation

**Floating window ratios on multiple devices**

The floating window is on the right by default. When the device screen is rotated to switch between landscape and portrait modes, the window returns to the default position and the window ratio remains unchanged.

| **Device** | **Vertical Floating Window** | **Horizontal Floating Window** |
| --- | --- | --- |
| Bar phones or foldable devices in folded state | 3:4.575 | 16:9 |
| Foldable devices in unfolded state | 9:16 | 16:9 |
| Tablets smaller than 11 inches | 9:16 or 3:4 | 3:2 |
| Tablets larger than 11 inches | 9:18 or 3:4 | 3:2 |

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164921.41911904443525962187090376944164:50001231000000:2800:F55E73B39D08BF9FE48D6657957A92924CB9D6047E87F20CF7345ACC0AD3CC14.png)

**Free floating window adaptation on tablets**

On bar phones and foldable devices, the floating window supports only proportional scaling.

On tablets, the floating window supports stepless zooming. When the floating window is displayed in full screen mode, you can swipe inward from the lower left or right corner to trigger a large floating window.

Applications on tablets need to adapt to the 3:2 horizontal floating window. The adaptation rules are as follows:

**Adaptation of side navigation**

- When the application is displayed in full screen, the navigation bar is displayed on the side. In a 3:2 horizontal floating window, the side navigation remains the same. When you switch to the vertical floating window, the navigation bar is displayed at the bottom of the floating window.
- When the application is displayed in full screen, the navigation bar is displayed at the bottom. In a 3:2 horizontal floating window, the bottom navigation remains the same.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164921.25723312360298507818474603110044:50001231000000:2800:5067E4426C2F2FD4D893F9BF0893E355152055B5C03D982B852ECFAEE1A0C288.png) |
| Example of side navigation in a 3:2 horizontal floating window |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164922.18051412121553295506912458062922:50001231000000:2800:2E03EBC16C2E7F8F558957C1F5AF3E861D18B0BF28641B31C4F81B27E67A12D9.png) |
| Example of bottom navigation in a vertical floating window |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164922.49252841784520063033422054366285:50001231000000:2800:9F3946AB8ABB6C401B7FC2404800DF53DB824C2C972DBBAB23FD1D1CE9F3C44F.png) |
| When the application is displayed in full screen, the navigation bar is displayed at the bottom. In a 3:2 horizontal floating window, the bottom navigation remains the same. |

**Adaptation of column layout**

When the application is displayed in full screen, the column layout is displayed. In a 3:2 horizontal floating window, the column layout remains the same. When it is switched to a vertical floating window, the application is not displayed in the column layout.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164923.17316800771613089916655174307749:50001231000000:2800:EE811409AC1C4DC7192C100B865716A4BEF1BB9E9F64D96CCC040865E8C8DDDF.png) |
| Example of column layout remained in a 3:2 horizontal floating window |

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164923.75467129537050360392722348539108:50001231000000:2800:19B2FBE8E2BE7C27B84EA729F4BFD1BE516C85842643FEEA63FD319F80C3439A.png) |
| Example of column layout changed in a vertical floating window |

#### Types of Floating Windows

Currently, the following two floating windows are supported:

- Application floating window: The floating window supports all functions of an application. Users can switch between different functions of the application in the floating window. Generally, the floating window of an application has tabs at the bottom for users to implement quick switchover between different functions.
- Task floating window: The floating window carries a specific task. Only functions related to the task can be performed in the floating window. Generally, the floating window of a task has no tabs at the bottom and cannot implement switchover between different functions.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164924.92136507826269098054689280873569:50001231000000:2800:B0765D24850B988693C31DB4FC21DA047148EE7DAFCC23A5CE0AB280C4620D17.png) Application floating window | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164925.80116018604636753090025706657318:50001231000000:2800:6502B92A82B6E49B52F5D16E07FCF9D6DFACF032DA86A4546BDA32276D0104B0.png) Task floating window |

#### Use Case of Floating Windows

**Temporary task processing**

Display tasks that need to be used temporarily in a floating window and display tasks that need to be used for a long time in full screen. In this way, tasks can be processed concurrently for a short time or be processed quickly. Trigger temporary task processing in the following ways:

- One-step small window gesture triggering
- In-application Dock triggering
- In-application specific button triggering

To have a more natural interaction experience, you are advised to use a specific button in the application to trigger the floating window.

For example, when a video is played in full screen, if a user needs to pay for the video or purchase a VIP, the user can tap the payment button to display a floating window of the payment screen. The floating window allows the user to quickly complete the payment process, avoiding full-screen page redirection and making the video playback process smoother. In-application floating windows are also suitable for scenarios such as temporary attachment viewing, call making, map viewing, instant messaging (IM) chatting, and login.

Example of triggering a payment floating window in an application instead of redirecting to the payment page

Example of triggering a map floating window in an application instead of redirecting to the navigation page

#### Cross-Window Drag-and-Drop

After the floating window mode is enabled, a user can drag the content out of one window and drop it to another window. This is the so-called cross-window drag-and-drop operation.

Example of the cross-window drag-and-drop operation

#### Split-screen Mode

The split-screen mode applies to scenarios where two applications are concurrently running on screen for a long time. For example, a user browses products while watching shopping guides, plays games while watching videos, and takes notes while watching learning videos.

#### Split-screen Styles

Currently, both horizontal split-screen and vertical split-screen modes are supported. A large-sized device can provide a better task concurrent experience without blocking after split-screen adaptation.

- The vertical split-screen mode is suitable for concurrent general tasks, for example, IM chatting while shopping.
- The horizontal split-screen mode is suitable for concurrent tasks with horizontal layout content such as videos, games, and conferences, for example, IM chat while watching a video.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164925.47645932411225473587018143942697:50001231000000:2800:32933490665715745D407CBFB5CBBFE3E862253F163DA5C0BE6A9D094F1E7A38.png) Vertical split-screen mode | Horizontal split-screen mode |

**Layout adaptation of the horizontal split-screen mode**

In the horizontal split-screen mode, the title on the top, tabs at the bottom, and core operation buttons on the page must be completely displayed.

Applications that support the landscape mode of the bar phone need to be adapted to the landscape mode. The following is an example.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164925.65718406591633327371740717533185:50001231000000:2800:B87567D2FF3C20C144A8975380165F6FDEB1D3F0B25FAF97E4A081F9A2BC6E5B.png)

Example of horizontal split-screen adaptation for Gallery

#### Split-screen Types

Currently, two split-screen types are supported: application split screen and task split screen.

- Application split screen: different applications are displayed on different split screens. For example, MeeTime and a browser are displayed on different split screens.
- Task split screen: different tasks in a single application or the same task can be displayed on both screens. For example, when using Notepad in full screen mode, a user can touch and hold the sidebar and drag the Notepad icon to display two note tasks in Notepad on the different split screens. The task split-screen mode is available for multi-instance applications.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164926.50766060648547427050740004498447:50001231000000:2800:38E46C25627EEFA06DC86877D5918DE5666A84F9E5F84E19B53CA1A08296B341.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164927.79566962602303604038246266412914:50001231000000:2800:E5CB757D103734F94DAA6CF6A8F7AC1BEEA55854F3C7A42CF76D11E0130BBF45.png) |
| Application split screen | Task split screen |

#### Use Case of Split Screens

**Cross-application task concurrency**

Two tasks of different applications can be executed concurrently in split-screen mode. There are two ways to trigger cross-application split-screen task concurrency:

- One-step split-screen gesture triggering
- In-application Dock triggering

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164927.56109754807021689058638816612006:50001231000000:2800:59BA9CB6E05AB5E31B5866FF4024EE77715F0C1ED35EEFD3FEB44AFE80E4319E.png)

Example of concurrently executing two tasks of different applications in split-screen mode

**In-application task concurrency**

For an application that supports multiple instances, split screens can be used to implement the multi-task concurrency of the application.

To trigger screen splitting for in-application task concurrency, use the one-step split-screen gesture triggering method (leveraging the system's split-screen interaction capability) or the in-application Dock triggering method. However, it is recommended that you trigger task split screen through the in-application entry for a natural interaction experience. Trigger the task split screen mode in either of the following ways:

- Tapping the in-application button
- Tapping a specific function in the application

|  |
| --- |
|  |
| Example of tapping the in-application split-screen button to trigger task split-screen display |

|  |
| --- |
|  |
| Example of tapping the in-application full-screen button to exit task split-screen display |

|  |
| --- |
|  |
| Example of tapping the in-application split-screen button to trigger task split-screen display |

|  |
| --- |
|  |
| Example of tapping the close button to exit task split-screen display |

|  |
| --- |
|  |
| Example of tapping the mini program link to trigger task split-screen display |

**Cross-window drag-and-drop**

After a screen is split or a floating window is displayed, a user can drag the content out of one window and drop it to another window. This is the so-called cross-window drag-and-drop operation.

|  |
| --- |
|  |
| Example of the cross-window drag-and-drop operation |

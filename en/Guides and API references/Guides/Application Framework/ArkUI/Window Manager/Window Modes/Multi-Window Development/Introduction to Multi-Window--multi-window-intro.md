---
title: "Introduction to Multi-Window"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-window-intro
fileName: multi-window-intro
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Window Manager > Window Modes > Multi-Window Development"
updated: "2026-12-02 11:51:28"
---
# Introduction to Multi-Window

Multi-Window is a multitasking solution that allows multiple application windows to run simultaneously on the same screen in floating windows, split-screen views, or multitask views. With this feature, users can arrange the size and position of each window to fit their needs.

#### Floating Windows

A floating window is a non-full-screen application window that floats on the device screen. It is perfect for users to quickly switch to another task while they are in the middle of something else, like checking a message while browsing.

On smartphones, only one floating window can be displayed on a single screen. On foldable phones in the unfolded state and tablets, up to two floating windows can be displayed on a single screen. When the maximum number of floating windows has been reached, opening a new floating window will replace the oldest unused one.

#### Types of Floating Windows

There are two main types of floating windows:

- Portrait floating windows: They are great for news, social media, and shopping applications.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/_d2zTBZ4Q1u4NZt56Qtx1Q/en-us_image_0000002828669383.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=64192EF24D740770C9FD2521F0D273F5050A755E43AF3F59AE06613A8B88CEBA)
- Landscape floating windows: They are ideal for landscape games and full-screen video playback.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/u8ox3VEoRl6p2QoDahlclg/en-us_image_0000002800269502.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=974774F61ADAC438410C515D1D0334A1E1CA742875F224D0F3ABC0822BA2CF70)

#### Triggering and Restoration of Floating Windows

Floating windows can be triggered in any of the following ways:

- Triggered by a gesture: When an application is running in full-screen mode, users can swipe up from the bottom of the screen to the top-right hot zone to open a floating window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/08u1aNgeRL2VL9R4WksHKA/en-us_image_0000002800109566.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=115B9A35915F03EB8193EEB7F8AFA05E4175113494BE311E97AD06E8BEC98029)
- Triggered by a notification: When a notification is received and displayed (not collapsed yet), users can pull down the notification to open a floating window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/C_ah-gFVT9KR11mT4V2CYg/en-us_image_0000002828549459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B92C626726E2C1DFB4797BE03649ECE39E0D49A4198E57522D6F7CA6950F58F)
- Triggered from the side dock: Users can swipe from the edge of the screen to display the side dock, and then tap an application that supports floating windows on the dock to open a floating window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/SPh0jji0Riu9wA8b9Pn2aw/en-us_image_0000002828669385.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E4E524DE3E8B65644C84C6D8DC19A5FA954D432FB48822AA9F8B510394BA5C5)
- Switching from split-screen mode: When an application is running in split-screen mode, users can drag the top bar of the split-screen pane to the hot zone to shrink the pane into a floating window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/dEkpNRhNQPamYw9gp6RMDg/en-us_image_0000002800269504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=78F451A2735F296F8026514AC8A586906414ED5AC6E92DB9B69CCDA5C7C65768)

Floating windows can be restored in either of the following ways:

- Restored from the recent task center: If a floating window has been enabled for an application, this application is displayed together with full-screen applications in the recent task center. Users can tap the widget of this application to restore its floating window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/Q9HP_dlkQV-PzzK_Hdv_Fg/en-us_image_0000002800109568.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D5DBCC86311B89A4E54D6D5EF31486BE944DC5F78619519515CD06074B011F0)
- Restored from the sidebar: After being minimized, an application for which a floating window has been enabled is temporarily stored in the sidebar on the screen. Users can tap or long press the sidebar to expand the task selection screen and then tap the widget of this application to restore its floating window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/qbmL0lqVREG798dmhJdizg/en-us_image_0000002828549461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=C32FDE1F29F6DCB50DA1565F9EF24F511DEC2F4AE8D9F1BA1AC1B016A994137E)

#### Precautions

- PC apps running on tablets do not support floating windows.
  If the [deviceTypes tag](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#devicetypes) in the **module.json5** configuration file of an application contains **2in1** but does not contain **phone**, the system determines that the application is a PC application.
- In multi-window mode, the window dimensions are determined by the system and are not restricted by [WindowLimits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#windowlimits11).

#### Split-Screen Views

Split-screen applies to scenarios where two applications are concurrently running on the screen for a long time. For example, users can watch shopping guides while browsing through commodities, watch videos while playing games, or take notes while watching videos.

#### Triggering of Split-Screen Views

- Triggered by a gesture: When an application is running in full-screen mode, users can swipe up from the bottom of the screen to the top-left hot-zone, and then tap another application icon or widget that supports split-screen mode on the home screen to enter the split-screen mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/pcjzm_iRTb671VJvzDljHA/en-us_image_0000002828669387.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0AF9E97DDE96CC3BC6A211E30D21BB85378391CB05E6AA6A42EC7CAE7817E72)
- Application-initiated: Applications can proactively enable split-screen mode. For details, see [In-Application Split-Screen Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-window-support#in-application-split-screen-mode).
- Triggered from the side dock: Users can long press an application icon on the dock bar and drag it outward to activate the split-screen mode with the foreground application that supports split-screen views.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/AoUixlC6Sh2Ajv482L5BIw/en-us_image_0000002800269506.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=31A7907B2E5C6F1FFC11FAB9AE96ACDADEEAA7D02283B2A440114CAF16F58E92)
- Switching from a floating window: Users can drag the top bar of the floating window to the hot zone to convert it into a split-screen view with the foreground full-screen application.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/0PcGkKvESeiOcxZZGu1Sww/en-us_image_0000002800109570.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8FE818948AF4900F952E37896DC27EEDCBB2AFF571F6AC31C4E46C1C9883BB1)

#### Precautions

- In multi-window mode, the window dimensions are determined by the system and are not restricted by WindowLimits.

#### Multitask Views

Starting from HarmonyOS 5.0.1, the multitask view is available on foldable devices and certain tablets.

The multitask view is designed to help users efficiently handle multiple tasks when the foldable device is in the unfolded state. With this feature, users can run multiple applications on the same screen simultaneously and quickly switch between them, breaking through the physical limitations of the screen.

The multitask view supports up to three windows on foldable devices (up to four windows on some tablets).

#### Styles of Multitask Views

On dual-fold devices, the multitask view supports two window sizes: small and large. On triple-fold devices and tablets, the multitask view supports three window sizes: small, medium, and large. The size and position of the windows can be adjusted.

- Window size and aspect ratio of the multitask view on dual-fold devices
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/Z7RvsD77SgqHuTfBjul5yw/en-us_image_0000002828549463.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=22ED991CC7B195BA3F15AD1E1A4603321D58B0B802EF4907C24FCCCA3356DB50)
- Window size and aspect ratio of the multitask view on triple-fold devices or tablets
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/Mu-6hKkXSKOizPpgypVG8Q/en-us_image_0000002828669389.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BE4A9E15EFF799877E33711E09ED55BE2CA0DC54F986C4A411723B5965695FB)
- Window states include tiled and sliding-side layouts.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/fBsNyaOXRK6b-ypQo-ljRQ/en-us_image_0000002800269508.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=251E26C11079D73319F1F70BBE60ED1825F5F78D73868FDD8EED717E171DC1C4)

#### Entering Multitask Views

- Triggered by gestures:
  When an application is running in full-screen mode, users can swipe up from the bottom of the screen to the middle-top hot zone, and then tap another application icon or widget that supports the multitask view on the home screen to create a multitask view layout.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/qNQlzIANTPWoP7gyYOOdFA/en-us_image_0000002800109572.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=F102EC39B1325FBF0C52544214E5D0EF7457D35FF69ACECC40977B46372AFC31)
  When an application is running in split-screen mode, users can swipe up from the bottom of the screen to the middle-top hot zone, and tap another application icon or widget that supports the multitask view on the home screen to create a multitask view layout.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/mOf7OatARW6P8EpJ1LOZHw/en-us_image_0000002828549465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C228097F7964966FF6108836408F326022213E20286B7D9B7B8ED2765CCC8D7)
  When an application is running in split-screen mode, users can swipe up from the bottom of the screen to the top-left hot zone, and tap another application icon or widget that supports the multitask view on the home screen to create a triple-small-window multitask view layout.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/vjL0efRPS6qwb5wwXP7DpQ/en-us_image_0000002828669391.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=128A3CD65A996AB269D73C59F7DAE82C782B2E587548C1FAD404F545E1F17E36)
- Triggered by the top bar:
  When an application is running in full-screen mode, users can tap the top bar of the application, select **Multitask view**, and tap another application icon or widget that supports the multitask view on the home screen to create a multitask view layout.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/LpT7GQzJT5eAJgyeXOmZpQ/en-us_image_0000002800269510.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB9122437CB378FDE3A3F68CBE34505EA8E104004EC5C8FB9A47B84AD1294AC4)
  When an application is running in split-screen mode, users can tap the top bar of the application, select **Add**, and tap another application icon or widget that supports the multitask view on the home screen to create a Multitask view layout.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/XCVULaBVSlmUyxhmmDRA7w/en-us_image_0000002800109574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE927BB99AA9D4EC91D20345E9173E1687D322FE54948B58245CE91250436F9D)
- Triggered by dragging the split screen: When an application is running in split-screen mode, users can adjust the split-screen ratio to the corresponding hot zone to create a multitask view layout.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/pjCSazgxSO2rZ9vw7BcJXQ/en-us_image_0000002828549467.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BCB1717FBD34D024AC19A5EA05C52F8BF255C2BCFC7915ECD25604873C6AB73)

#### Precautions

- The sliding-side window in the multitask view is invisible. You can listen for on('windowVisibilityChange') to check whether the application is the sliding-side state.
- In multi-window mode, the window dimensions are determined by the system and are not restricted by WindowLimits.
- On tablets, the Multitask view does not support the emulator.

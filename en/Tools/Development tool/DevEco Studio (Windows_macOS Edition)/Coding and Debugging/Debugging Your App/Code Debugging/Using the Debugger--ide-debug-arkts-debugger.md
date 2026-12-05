---
title: "Using the Debugger"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-arkts-debugger
fileName: ide-debug-arkts-debugger
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging"
updated: "2026-12-03 06:51:24"
---
# Using the Debugger

There are three tab pages on the **Debug** page: **entry**, **entry(PandaDebugger)**, and **entry(Native)**.

The **entry** tab page displays the HAP push and installation process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/R3serskmTa2nz4LnToymHQ/en-us_image_0000002821743897.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E0031D68B691C60DFDE891399502E8D4230AC62EBC48BD2F4E9A8B63055B394)

The second tab **entry(PandaDebugger)** and the third tab **entry(Native)** are debuggers. The **entry(Native)** is started only when native debugging is involved. The debugger contains two pages, **[Debugger](#section1437520119316)** and **[Console](#section327153017314)**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/qt_hdCa1QPWXjBTWgxmXdw/en-us_image_0000002821823905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C1808656E530D0280CFB888637E5A0A82BD7477DE178E33EDB2881E763DF71B)

#### Debugger Page

The **Debugger** page provides two panes:

- Left Frames pane: displays the location of the code referenced by the current code when a breakpoint is hit during app debugging.
- Right Variables pane: displays the current variables.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/iAiFCbAnQRC1ZXYlENcwMw/en-us_image_0000002821823889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F821471210AC0D984A2966C529FEE8AB53FB05CCBB39BA87E584C6074DBE9DF4)

The following describes the buttons on the

Debugger

page.

| Button | Name | Shortcut Keys | Description |
| --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/BKAwO53cQbKIGSQhAzgGJQ/en-us_image_0000002821743903.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=05E4F945A68B39358BADE465BC833EBB725CD566FCDF846C97D8A275DDFB47FC) | Resume Program | **F9** (**Option+Command+R** for macOS) | Resumes execution. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/HLxOmWVlSSabmAxA8vbIiw/en-us_image_0000002821823899.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9129827492EDB899D10A328BFCCC8915A7CAAA06C2DE4A5A561106044F7FC87) | Step Over | **F8** | Proceeds to the next line of code without entering any function on that line. If the line contains a function, the debugger will execute the entire function as a step. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/9YNlWO5vQomZIr6ZzPicXQ/en-us_image_0000002792863988.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=639FDF67A9F5CBB4B46B933143199D0208B7CE29D18E375DF5EB869CFF9EA17E) | Step Into | **F7** | Executes code one line at a time. If the current line contains a function, the debugger will enter that function and continue single-stepping within it. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/DTCLXtmbT9adoETtf8psHA/en-us_image_0000002793023944.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8B4F9472EA2E8D375743C12CF0211DAC1BD062D2AE0084A916E048DF1601913) | Smart Step Into | **Shift+F7** (**Shift+F7** for macOS) | When multiple functions are nested or invoked in a single line of code, you can use the Smart Step Into feature to step into the desired function. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/RYs5AdQwRtKXUUJAn0a3eQ/en-us_image_0000002821823893.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8780736736F81F64C8C35D3AF081E23E1A520E47B8EEB7DF960CF376A93F0955) | Step Out | **Shift+F8** | Executes the rest of the current function and then returns to the calling function. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/UseFxyDOT7i8kNdo0Yff8w/en-us_image_0000002792863984.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2134199690BB9FE275F5B44B0A067F8B7B1331515D2239EB670A1BCB5D7B3CC6) | Stop | **Ctrl+F2** (**Command+F2** for macOS) | Stops debugging. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/OOFJmsriQOGpNeZaSXUweQ/en-us_image_0000002821743885.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BAD4B651E385F838A835D86861573EF76CCB4C3FD43A7EBB4CCBBA8B3834276) | Run To Cursor | **Alt+F9** (**Option+F9** for macOS) | Continues the execution until it reaches the location of the cursor. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/dZdnj2ZzR7WockaZCehz8A/en-us_image_0000002792863996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=247F6FDBDB1DC21BED56C576EB603D44EBFEE8A90EC5DFC9D458450B9F7E4393) | JSVM Debug Port | None | Forwards JSVM debugging requests. After the forwarding, you can perform [JSVM-API Debugging](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot) in DevTools via the browser. NOTE: This button is available only in the Native debugger. |

#### Resume Program

To resume execution of the app, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/9nHX46OTT92lBT62i9TyJQ/en-us_image_0000002821823901.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=71E3811687FEE46BCB960A20BE9134FA10B2922CBBD54C62973D191FD20F3DAB) **Resume Program**. If the next breakpoint is hit, the corresponding **Frames** and **Variables** are displayed. If no breakpoints exist, the app runs normally on the device and **Frames** and **Variables** disappear.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/VLHzM4JLTjCvbH_1NuQ5JA/en-us_image_0000002792863982.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=75D7614B71C729572A052FE940FD18224E5244AEE7DBE6C2E2FD08137A34F392)

#### Pause Program

To pause execution of the app, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/xXQbEYkbS4ON3JA0r4mC2g/en-us_image_0000002792863990.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CF355C16179C47F7C5358377606667D1908507C1D0BEEE2AAE1E0FA015BAA69) **Pause Program**. If the corresponding source code exists, the app is paused.

#### Step Over

To go to the next line of code, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/2oxJrXVFSpOzMy-SsSSkcQ/en-us_image_0000002793023952.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A85379A4BB91EAC066EA356C62ABD96B0A775E7285AD5F34F111D8803FE216D) **Step Over**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/NAG2VR8dT_e8JJRSCkfh0g/en-us_image_0000002793023954.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8194BF1A5089275DD08B1FF6AE7648F6C1D497809914C9D3B019B3098779BD84)

#### Step Into

To step into a function from the current code, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/wH-yrnNKT1SUK30YKpW-Bw/en-us_image_0000002821823907.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A922337760C9EE8872D14430AA1CBD57C37CA01EDFB62342ED0C23DF6A74F063) **Step Into**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/CwDBTWeoTW-PcVdeT_yzyQ/en-us_image_0000002821743887.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1B6A73A07F206AD21A19D34C71738412DDD2175AA451457BC7DABFFF6B36722)

For example, step into **add()**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/mZ0icbV9Q26wxWTI-uVBPg/en-us_image_0000002821823895.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D18B9067051F1ED2981FB7871717C7D15D374E5359BE49E8A3E776FFDE347D00)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/JRsH2SIJRUK0Z1r-a9Rk5g/en-us_image_0000002821823891.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F41AD91EC996792525B3326DC77472C8847399C037AB1B399CE7CC483B95335)

#### Step Out

To step out of the current function to the calling function, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/GOg4yoPQR9K4NiL07ApTtg/en-us_image_0000002793023946.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=96717848D7D5B84202BFEADBF983A99C6939508D8AEC86FE202C7F144DA5EFC4) **Step Out**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/jAxhnNYzRYWauMYMGeKiTQ/en-us_image_0000002821743891.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=14F345CFC74924E9D1E2F41FB07E3140664532979B16F56E166F4715279CFD28)

#### Run to Cursor

To stop execution at the cursor, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/eOLkoINFTOWTKcCStf8zaA/en-us_image_0000002793023948.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=803BA30B45E4519726F30713AB6D5E075A89EB6457D345649AB5BFCFB1F683FA) **Run to Cursor**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/IN6mbtIhQhaQBjBC3toBXw/en-us_image_0000002792863986.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A45D43E6BE44DDCCD52713762D9855E0DF12C250554B28D4F4B78495619F6C5C)

#### JSVM Debug Port

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/JSuZ00yXR9Ox_vvkiPji4A/en-us_image_0000002793023960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A65C0AF025313E47A0FBB894863E33C765BB239DB7020F741FBB09907BDD73E4) **JSVM Debug Port**. The page for entering the forwarding port is displayed. Enter the port number and click **OK**. After the forwarding is successful, a dialog box is displayed. Debug the JS code as prompted. For details about the debugging method, see [JSVM-API Debugging](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot).

This feature is supported since DevEco Studio 5.1.0 Release.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/ZTfyoeE1QFW9WBf8DsP4bA/en-us_image_0000002792863998.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8834D1E67C58F27565B86CB7DE0E0436DEFC5ECA24CF7AB828A8D8432A7E43F)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/oepDo34BSYmDtbWC1vv75w/en-us_image_0000002821743893.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=86C6476EF2EBE64BC2A103115DB2EE10422A879AEFDDA8C7BB9F2E9696D3934F)

#### Console Pane

The **Console** pane displays loaded .ets, .js, or .so files.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/LVWEtnluRVSpNN2P6qi3Uw/en-us_image_0000002821743889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=280ABEDEC9912EBB9479DBAC3D7D78AA897C8F3A1B174276CF839563EDB72560)

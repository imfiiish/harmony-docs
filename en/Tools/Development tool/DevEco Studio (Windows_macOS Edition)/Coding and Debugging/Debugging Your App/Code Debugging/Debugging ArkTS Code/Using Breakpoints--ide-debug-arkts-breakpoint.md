---
title: "Using Breakpoints"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-arkts-breakpoint
fileName: ide-debug-arkts-breakpoint
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Debugging ArkTS Code"
updated: "2026-12-03 06:51:46"
---
# Using Breakpoints

DevEco Studio supports multiple breakpoint types such as line breakpoints and log breakpoints for ArkTS code debugging, each triggering distinct operations.

#### Setting a Line Breakpoint

A line breakpoint is the most common type. It pauses app execution at a specified code line. During the pause, you can check variables, evaluate expressions, and execute the code line by line to identify the cause of runtime errors.

To add a line breakpoint, perform the following steps:

1. Locate the line of code that you want to pause the execution.
2. Click the left sideline of the code line, or move the cursor to the line and press **Ctrl**+**F8** (**Command**+**F8** for macOS).
  After a breakpoint is set, a red dot is displayed next to the code line, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/MheI-9ntTRGXLDnjNuWrcA/en-us_image_0000002793023456.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE2CF0BB5908D665AF2FD9BE9A261E3D7AE004CC9DB7D83D30550BA5B50CA943)
  Right-click the red dot and set conditional breakpoints in the **Condition** field. These breakpoints suspend the app only when specified conditions are met.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/ibud0HaQRPennYb5TYrxmg/en-us_image_0000002793023462.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=534751AD4BC38F7F6328C4E95A951A7B53CB71F15735DBFEFDFF083CBC52B891)
3. Start debugging. You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/YC-8x0vaS1aMgA8CniaGaA/en-us_image_0000002821823399.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEAE9EC6394E6B644F6BFE7277BEA53C5E2C9C4D999B5D2F5CE84DC6002DB49A) **Debug** to debug an app that has not started or click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/Y423CZifSCSSH0FLXA-2FA/en-us_image_0000002793023452.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EBF8F276619926CEF6C046E3CB92FC22A74633742EDCE920AC57B9808D8B5D0) **Attach Debugger to Process** to debug an app that is already running.
  When the app hits a breakpoint, execution pauses at the breakpoint, which is highlighted.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/eM3iQQMKSmG40klE4FGfXA/en-us_image_0000002793023458.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=57CD33A20C36E61B66F1D53F98521F7643E39CFE8049AAB21B7865B8D3808379)

#### Setting a Log Breakpoint

To print log information in **Console** when a breakpoint is hit, configure the following for the breakpoint on the [Breakpoints](#section168791742202819) page:

- Select "Breakpoint hit" message to print "Breakpoint reached" when the breakpoint is hit.
- Select Stack trace to print the stack of the thread when the breakpoint is hit.
- Select Evaluate and log and add an expression to print the value of the expression when the breakpoint is hit.

If **Enabled** is not selected, log information will not be printed for that breakpoint. If **Enabled** is selected and **Suspend execution** is not selected, log information will be printed. If **Enabled** is selected and **Condition** is set, log information will not be printed if the specified condition is not met.

#### Setting a Temporary Breakpoint

To set a one-time breakpoint, select **Remove once hit** for the breakpoint on the [Breakpoints](#section168791742202819) page. Then, the breakpoint will be removed after it is hit.

#### Setting a Function Breakpoint

Since DevEco Studio 6.0.0 Beta2, function breakpoints can be set in ArkTS code.

A function breakpoint, also called a method breakpoint or a symbolic breakpoint, pauses the execution when a function is called. A function name is set as the condition for hitting the breakpoint.

On the [Breakpoints](#section168791742202819) page, click **+** and select **ArkTS Symbolic Breakpoints**. In the dialog box displayed, enter the function name, and click **OK** to set a function breakpoint.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/F4MWlHKYRFeGtmqVHI4CDQ/en-us_image_0000002821743387.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=98572648CACD018ED1781357B4B32B7D76EBB00D1BEBACEFDD90E25E8C8F96B7)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/dxvTCPqXRV6orHwM_YPNdA/en-us_image_0000002821743383.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DD9364B297F2A391AD37E9E32D53E78685593C7E05D145AD63EF334C505CE06)

For DevEco Studio 6.0.1 Release or earlier, if a C++ breakpoint is hit during debugging, ArkTS function breakpoints cannot be added or removed. For DevEco Studio 6.0.2 Beta1 or later, ArkTS function breakpoints can be added and removed.

#### Setting an Exception Breakpoint

An exception breakpoint pauses the execution of an app when an exception is thrown.

On the [BreakPoints](#section168791742202819) page, select **ArkTS/JS Exception Breakpoints** to enable exception breakpoints.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/AeSmWFjTSA-lO_lkfe2IPQ/en-us_image_0000002821823395.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E9A1B718975F8B0386E73C10C0A019A1A91017AC84CD07E4AC96841E4274475)

When an exception is thrown during the debugging process, the exception is highlighted and ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/3vTIM2ZqTGOfjfwAcd4Tcg/en-us_image_0000002821823407.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FE34AD98E99395B4CCFE80D2896600EAE5A187A5363001EDB961BDC4A562C00) is displayed on the left of the code. You can see the current frames, variables, and error information on the page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/psc9CMMsRfywxRV3UVn8EA/en-us_image_0000002821823389.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DFC597745490C97B4410A79E0E1E45553D2B56AE397E20AE8EDECB0D7EE8E84)

#### Managing Breakpoints

Right-click the red dot of a breakpoint and choose **More**, or press **Ctrl+Shift+F8** (**Shift+Command+F8** for macOS) to manage breakpoints.

Alternatively, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/Kcpf4hb5TBWCXHnXEde9gA/en-us_image_0000002793023444.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=364C2D015A2CB563578E9A74DDDCE174E99254E30103DA2A568A62F7CFF412C3) **View Breakpoints** in the **Debug** window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/Te24esHbRl2UFMlT8nLv6g/en-us_image_0000002821743399.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B5EA29F4F41425D3B4809FAB0A91D294B0984E5F6794CA994C9A9D167842DD3)

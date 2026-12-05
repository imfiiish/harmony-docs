---
title: "Using Breakpoints"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-native-breakpoint
fileName: ide-debug-native-breakpoint
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:41"
---
# Using Breakpoints

To view or modify breakpoints, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/XeVMP04-SxyXHpt--MyuAg/en-us_image_0000002821742715.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=17737EF9854CC76D69526BF30CDD8DC17B2F603519E43C3D4A37363017ED446D) **View Breakpoints**. On the page displayed, you can:

- Check Enabled to enable the breakpoint.
- Check Suspend execution to pause the app execution at the breakpoint.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/cj2LOTRETW6FCvjQ2SmhNA/en-us_image_0000002792862800.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B01E8699C09668A52023A1EEDC9B8603C484FF3960374272AB0A4F17D715E085)

#### Setting a Conditional Breakpoint

To set a conditional breakpoint, select **Condition** and set an expression as the condition. The process pauses only when the app hits the breakpoint and the configured condition is met.

#### Setting a Log Breakpoint

To print log information in **Console** when a breakpoint is hit:

- Select "Breakpoint hit" message to print "Breakpoint reached " when the breakpoint is hit.
- Select Stack trace to print the stack of the thread when the breakpoint is hit.
- Select Evaluate and log and add an expression to print the value of the expression when the breakpoint is hit.

If **Enabled** is not selected, log information will not be printed for that breakpoint. If **Enabled** is selected and **Suspend execution** is not selected, log information will be printed. If **Enabled** is selected and **Condition** is set, log information will not be printed if the specified condition is not met.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/A-sulQtkSpScOefYg6LAaw/en-us_image_0000002792862810.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8590108221A6D58426096812DECD920ACADB5907D647860AE92EBB774DC51176)

#### Setting a Temporary Breakpoint

To set a one-time breakpoint, select **Remove once hit** for the breakpoint. Then, the breakpoint will be removed after it is hit.

#### Setting a Function breakpoint

A function breakpoint, also called a method breakpoint or a symbolic breakpoint, pauses execution when a function is called. A function name is set as the condition for hitting the breakpoint.

To set a function breakpoint, click **+** and select **Cpp Symbolic Breakpoints**. In the dialog box displayed, enter the function name and module name (the module name is optional), and click **OK**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/rS90NxxSS5ahzw9MnQgQDA/en-us_image_0000002821822715.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3A7351DADEA24121F5FF22D7A13D153B3515602C14F1D9FAE9E95270675ADE3)

#### Setting an Exception Breakpoint

An exception breakpoint pauses the execution at the code when an exception is thrown or captured.

Other system exceptions, such as SIGSEGV, will be captured by default and the process is terminated.

To set an exception breakpoint, select **Any exception** under **Cpp Exception Breakpoints**, and check **Enabled** for the breakpoint.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/6c42XhQ7SuGLcM0lb6yKtg/en-us_image_0000002792862802.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A8567C06FD8316A4B6BCE287FA09F05A36AC0CF5149408C4DD320CFC0C8BD1C)

#### Setting a Data breakpoint

Three types of data breakpoints are supported: break on read, break on write, or break on read/write.

To set a data breakpoint, right-click a variable in **Variables** and choose **Break on Read Access**, **Break on Write Access**, or **Break on Any Access** from the shortcut menu.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/DjdmcHMrREuPO1Yx3G8kTw/en-us_image_0000002792862806.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F497AACC7D809026396192A1DA0A89774246D96B4B499181EEA8C9CE5E9993F)

You can view and modify breakpoints on the **Breakpoints** page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/tVt8qD3rRk-z5OMH8IFKDQ/en-us_image_0000002821742707.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC6DD22FA239C4296254F886A5D5ABA0ECE23FD8464A34445B2878C5B27FDF8B)

1. The specific types of data breakpoints that can be set vary depending on the hardware in use. The size of the variable is also restricted by the hardware.
2. Due to hardware limits, a maximum of two data breakpoints can be set.
3. Data breakpoints set for local variables must be manually deleted when they get out of scope. Otherwise, the process will be interrupted when the variable address is reused.

---
title: "Checking Variables"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-native-variables
fileName: ide-debug-native-variables
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:45"
---
# Checking Variables

During debugging, you can view global/static variables, register variables, and local variables in **Variables**.

#### Displaying Global/Static Variables

To display global/static variables in the **Variables** pane during the debugging process, choose **Edit Configurations** and check **Show static/global variables in the Variables Pane**.

#### Simplify STL

On the menu bar, choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Build, Execution, Deployment** > **Debugger** > **C++ Debugger**. Select **Display STL variables as visualization in the Variables Pane** to display simplified STL variable values. To display variables in their original structure, leave **Display STL variables as visualization in the Variables Pane** unselected.

#### Observing a Variable

Enter an expression in the **Watches** list and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/sYm5EKmTTWqp_B1EeMpYwQ/en-us_image_0000002821823885.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5AB8A4EE73A2C28A5DC4FEEA4C4E9DD6869B174BC04F287714B679F330CD32F) **Add to Watches**, or right-click a variable and choose **Add to Watches** from the shortcut menu and add an expression. Then, the value of the expression will be calculated each time the app is paused.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/RSfSDlN5SOa7YLaPBSZsgw/en-us_image_0000002793023940.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFD613A67346A08F811DA1D0AB99B6DAD8B4CD1E77612FFABC33AE0C10F93E21)

#### Evaluating an Expression

Click the **Evaluate Expression** button or enter an expression in **Expression** on the **Evaluate** dialog box.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/S5f5dFtRQsmfaAoPACErMA/en-us_image_0000002821743879.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB262F10DB2711B4D462148F433127FDCD0ABDD5C1E7D21E3C2D3826EE5C01FD)

#### Viewing the Hexadecimal View

On the **Variables** tab, right-click anywhere and choose **Show As Hex Values** from the shortcut menu. The integer variables on the page will be displayed in hexadecimal format.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/nPCs-1xVTYqCca2OyRGY1Q/en-us_image_0000002792863978.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=84D24079F0BC946768506400785D62CF66BC90BAE92F87E90485BB4ABFAF0D0A)

#### Viewing Function Return Values

After you use **Step Out** to step out of a function, the **ReturnValues** section in the variable list displays the return value of the stepped-out function.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/tUJFvEbQTWKrWOlH1oFMpQ/en-us_image_0000002793023936.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=41E88A13FE574CD50B6B2ECC9A8AA0BCA23ED735886B5178AEE9B615C3700E87)

- Data structures longer than 64 bits cannot be viewed.
- Return values of the reference type cannot be viewed.
- When a breakpoint exists at the location where the Step Out feature returns, the function return value cannot be viewed.

#### More Information

For variables of the specific type, there is also support for features such as bitmap preview and viewing long strings.

- View Bitmap: Click to preview bitmaps during debugging.

- View: Click to expand a long string to view it in full.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/KcEMtu5DTTCk4GXfGyJAIQ/en-us_image_0000002821743881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E55ED4CA2E7EF30838AD32D2D0CFBFD511088C61F23346F3519385EC1B86D249)

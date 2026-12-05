---
title: "Capturing Screenshots"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-screenshot
fileName: ide-screenshot
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App"
updated: "2026-12-03 06:51:12"
---
# Capturing Screenshots

During the debugging process, you can capture screenshots in various ways.

#### Using DevEco Studio

1. Connect to a real device or start an emulator.
2. On DevEco Studio, open the **Log** tab page.
3. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/SUljBgiZSBeDchz4MsjwCw/en-us_image_0000002793023534.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=708FEE0F22281CC0A4994399F431AC59A1EC67589E225EED5AC69AF2D00F0D34) on the toolbar on the left to capture a screenshot.
  The screenshot is displayed in DevEco Studio.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/_gfB3jooTKa_HOWm5PhA0g/en-us_image_0000002821823475.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D761E6F7B132FDAE5DB0C1D63BEA230246C7A86C1C5BFB5EED46752EA04957FF)
4. (Optional) Right-click the image display area and choose **Copy Path/Reference** from the shortcut menu to view the local path of the screenshot or display the local path below the menu bar.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/t_Wf-NliTlqjAEQpaGJYDA/en-us_image_0000002792863566.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1147AE0CF1E86628011287036DAEEBB4990854BABA7B41F17DBBC49F38B980C)

#### Using Commands

hdc is a command line tool used for debugging. You can use this tool to capture screenshots. For details about hdc, see [hdc](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc).

```
hdc shell snapshot_display -f /data/local/tmp/0.jpeg  // -f specifies the directory for saving the image on the device. If this parameter is not specified, the default directory is displayed after the command is executed.
hdc file recv /data/local/tmp/0.jpeg  // Send the image from the device to a local directory. In this example, the image is sent to the directory where the hdc command is executed.
```

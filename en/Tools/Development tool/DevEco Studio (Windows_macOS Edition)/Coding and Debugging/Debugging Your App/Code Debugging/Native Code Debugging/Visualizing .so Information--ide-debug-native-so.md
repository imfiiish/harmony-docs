---
title: "Visualizing .so Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-native-so
fileName: ide-debug-native-so
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:48"
---
# Visualizing .so Information

In the native code debugging window, click **Layout Settings** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/QWuXlTgTRoG01u_8mzd5OA/en-us_image_0000002792863554.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1798066885654A7702EF6A78AB5F258D51D83E4DE1535821EB9E8797B50D2174) and select **Modules** to open the **Modules** pane.

During native code debugging, the **Modules** window lists and displays information about the .so files used by the app. You can click the properties to sort them in ascending or descending order, with string matching search supported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/uSrEbJpNSYGzp3l1Or7-OQ/en-us_image_0000002821823469.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D13B268E5011123082B1C3F06F5D79A67A619DBA67745B7D7CC204DF1FA3DD2E)

- Loading symbol table files
  If symbols are not loaded, right-click the module and select **Load Module** to load a local .so file containing symbol information. After successful loading, the **Symbol Status** column displays **Symbols Loaded**.
  To restore the symbols to their initial states, right-click the module and choose **Reset Modules**.
- Mapping source code paths
  The loaded symbol table file uses its compile-time path by default. If the path does not match your local source file path, associate the source files. Specifically, right-click the module, choose **Set Source Mapping**, and select the local source file path. After successful mapping, the **Source Root Path** column displays the mapped path.
  To revert to the default path, right-click the module and select **Reset Source Mappings**.

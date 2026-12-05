---
title: "Data Area"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-data
fileName: ide-profiler-data
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Introduction to DevEco Profiler"
updated: "2026-12-03 06:50:57"
---
# Data Area

#### Introduction

DevEco Profiler visualizes performance data in the data area. The visualization capabilities vary with the template you use. This topic describes the common capabilities available for all templates.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/w-C_QdGtQX2SmXEkl_5nwA/en-us_image_0000002792863392.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF4F1D69A469B7C3059C5A752D23D25343B8333BD1E5B5DCEA7A9E8AD04E7B96)

The data area can be divided into five parts.

① Toolbar: manages features such as marking, favoriting, offline symbol import, lane filtering, and lane startup configuration, as well as control over session status and the timeline.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/XTcf53MmQKO6BWZyMjFHxA/en-us_image_0000002792863394.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3A126C52232D27A59EE42F137DAA54637B80F339D94CE3CBEEDD76D38521D21): Click this button to view all markers that have been placed. You can view or redirect to the marker description and time, and change the marker color.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/etJvoOUkSPO0vvb3ppRyEQ/en-us_image_0000002821743313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E1116D9E264DD5DA4296F34AEBBA39B36A08026A7E8BC3C8AE69BE16EE3AB68): Click this button to hide or collapse favorite lanes. The active state hides or collapses favorite lanes; the inactive state displays them.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/dn_o2sZ5QvuEIvyOEPDrZQ/en-us_image_0000002821743301.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE4C4F7ACEAFB14F02CBA7D1ED57A2F007B76216168CB421E03BA149EEBE5F5A): Click this button to import a native library with debugging symbols. The corresponding native function stack symbols will be restored.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/WwNfcW0hTCie8bL_ExlyVQ/en-us_image_0000002821823315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AECE059B64728808FDD780B8AC5F2C0A37994CAF439E04BA0667A6B268C9615): Click this button to filter lanes. Filtering out the lanes excluded from recording reduces the overhead of data collection, but also reduces data analysis dimensions.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/uO4yiMDoSn6eqYEkAAHaBg/en-us_image_0000002821743307.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F9F4AA2E0F07DB61BCCB4568D5212553E791F021736D358FD0408C1B64422D1): Click this button to view and manage the plugin startup settings for different lanes. You can save these settings to a configuration file, and they will automatically be applied when you use this template type in the future.

② Timeline: provides a horizontal timeline to display the timestamps of data.

③ Marker bar: places markers to mark critical time points or periods.

④ Lane panel: displays lanes. A series of lanes is preset for each scenario-specific template. For example, **Frame** shown in the figure is a lane. A lane is the minimum unit of data to be analyzed in a specific dimension in DevEco Profiler. A lane presents performance data of a dimension. You can view data changes over time to identify anomalies. Drag to select a time range and view the corresponding details in the details panel.

- Lanes in each scenario-specific template follow the top-down analysis principle. Lanes at the bottom correspond to performance metrics closer to the underlying layer of the system. It is recommended that you analyze in top-down order.
- The panel in a lane displays performance changes over time, helping you locate the problematic time period. You can then view detailed data for each dimension during that period in the details panel and analyze specific parameters or attributes affecting performance.

⑤ Details panel: displays data details. After you select data in a lane, detailed data in the selected period is displayed in different graphs. The **More** panel provides supplementary description for the selected data on the details panel on the left.

#### Basic Operations

#### Session Control

In the data area, you can start or stop a session by clicking the first button on the toolbar. The following figure shows the state transition of the first button with the data collecting status. If the first button is dimmed, data collecting is complete. The buttons provide the same effect as data collecting in the session area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/h0qmM_tvRYmV-B289xAE_Q/en-us_image_0000002821823283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFE01B2068B679B62E96DAF85EFFED193DDF8AEB4DB638267E1B00A2823F1B48)

#### Timeline Control

DevEco Profiler provides various timeline operations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/XHI_2jUCQlSXDs5wJya_3w/en-us_image_0000002821823287.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=336CA11DC25F1B5F680DC5D26AD3D387A436C95FC9B4394F8860CC2C850D20CC)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/_P1LJp25QCCuPpKqimtk_w/en-us_image_0000002821823307.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1443EDEE86DBC593985CC05665ABA15AB60F4D36887D7330F836C78E32A0F8CB): displays all the data. After you click this button, the timeline is automatically adjusted and data within the session duration is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/B6vMoU3pSxq64vOyyaKG9A/en-us_image_0000002793023354.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=21CC85D67C46DFAAF2DB603DA5BF92E78EEADDCD7712B7F1565084AF97CEE776) (shortcut key: **W** or **Ctrl**+mouse wheel): zooms in to the timeline. After you click this button, the total duration displayed on the timeline decreases and more data details are displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/foPPEZzKQs6evuUdMKLKiw/en-us_image_0000002821823279.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=91C89A96E262E0CBCCD51FDC46327503DEDF65576DC1C70E17E856E646E094BB) (shortcut key: **S** or **Ctrl**+mouse wheel): zooms out of the timeline. After you click this button, the total duration displayed on the timeline increases, so you can better view the overall data trend.

You can drag the slider under the lane panel (shortcut keys: **A**, **D**, or **Shift**+mouse wheel) to adjust the time range shown in the timeline. You can drag the slider on the right of the lanes (or scroll the mouse wheel) to scroll the lanes up and down. For details about how to use the shortcut keys, see [Shortcut Keys](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-shortcut-key).

Shortcut keys are available only in the active lane area, which is indicated by a bright blue selection border.

#### Viewing the Details Panel

If you find suspicious data on the lane panel, you can use rectangle selection or click selection to select the data to be displayed on the details panel. You can click data in a lane to trigger click selection, or click, hold, and drag the mouse on the lane panel to trigger rectangle selection. You can hold down **Alt** during rectangle selection. In this case, the lane in the selected time period fills the entire lane panel when you finish selection.

Different lanes display data in different dimensions. Therefore, the data displayed on the details panel corresponds to the lane selected on the lane panel. The selected lane is displayed in blue. If you select a lane without performing rectangle selection or click selection, the details panel displays the complete and detailed data of the lane, as if you used rectangle selection to select the entire lane.

#### Adding or Editing Markers

DevEco Profiler provides two types of markers to help you mark key time points or periods.

- Method 1: single-point marker. Click a time point and mark it (shortcut key: M). The icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/33ISa0zBQzehGi9fei887Q/en-us_image_0000002821823313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD225D27AA5FC05BB9D7C28C5DAD1B860B6069898F4DD9C9AFAC20891CA324E7) (the color is customizable) is displayed.
- Method 2: time period marker. Drag to select a time period and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/gXkLzzoXRp-U7wwu85UdYw/en-us_image_0000002821823285.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=637DFAECFA9F7671DAF2146AC09061C884A38131943B06B83735605B7DA3124C) in the upper-right corner to add the start marker (shortcut key: Shift+M), as shown in the following figure. The marker color is customizable.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/qXAZedj9Q-2N55pINRUOwA/en-us_image_0000002793023346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=30D6D233CAD0D4526A82D7D7B3FE3AD717E7246BA6A15FCB2A1FE0AC08810AE2)

After placing a marker, you can press **Ctrl+,** to select a single-point marker forward; press **Ctrl+.** to select a single-point marker backward; press **Ctrl+[** to select a time period marker forward; press **Ctrl+]** to select a time period marker backward. You can also right-click the marker to modify its description and color in the displayed dialog box, or delete the marker.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/2fMNzg5DTRWlfG0lBMRTrw/en-us_image_0000002821743303.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0142EFF0E57050ABD01A1BA02B6D9D25D232EA148F7053513E6DB3246FE9DDA)

In addition, DevEco Profiler shows the time difference between markers. Select a marker, then hover over another marker to see the time difference between the hovered and selected markers in the lower-right corner ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/ZTyrlzO-R6Cbbs1xZ2LT7g/en-us_image_0000002792863382.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D6904457AD153732DEDF3E9739BB01FA81421B9EF9C1F32BE54E5536B333C44) of the panel. This feature is especially useful for analyzing time-sensitive performance problems.

#### Favoriting Lanes

If there are too many lanes, your concerned lanes may be far away from each other, leading to low analysis efficiency. To address this issue, DevEco Profiler enables you to favorite lanes. Specifically, hover over a lane, and click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/mtbK2iETTEScxvEFxjgjVQ/en-us_image_0000002821743291.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=99DD541E765E08D1CD170BFB59B563433DDCFC3BB1EEB205AE3601E7916B9B5B) icon displayed to add the lane to favorites. Click the icon again to remove the lane from favorites.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/yJoo9DVzT9iU_jExhAoeYw/en-us_image_0000002793023352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1DA74D7515640E23C6DE2C11A94625FB9BBE72F74C588DDCBF412544D4782F1)

DevEco Profiler also supports lane collapse. You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/LKuoisX8Rpy5oW-ZFLAqjg/en-us_image_0000002793023340.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BCE1155BFD59DF85D34DD6E68AC63319E78B63A166EB4A7BC8E13B78BE115FC) to fold the favorite lanes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/bzEBeIabRVmjQCagldNOkQ/en-us_image_0000002793023342.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=EABDE8E45A00997C82471F68202FB77C70D7DFD8F03124BA88824748B8F6F54C)

For a favorited parent lane whose title is not fully displayed, hovering over the title area of the parent lane will show its title information.

For a favorited sub-lane, hovering over the title area of the sub-lane will show the title information of its parent lane and itself.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/bTyNWy13Tk-XxVvNghOh9A/en-us_image_0000002792863396.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F988CA59CC54E52421C4194531AFBA2ECBAD84C55B7D1ECDE31CBC4F1EAC1627)

#### Expanding or Collapsing Sub-lanes

Use either of the following methods to expand or collapse sub-lanes:

1. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/W4j-RI6YQYWLQy6yFqAExw/en-us_image_0000002821823311.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C336E00E679C202DAF9972E2D865CB4BA79E518C98B19A1D25A2DC037C868567) on the left of the parent lane.

2. Double-click the header area of the parent lane.

#### Global Search

To help you quickly search for concerned performance data, DevEco Profiler provides global search.

1. Specify the search type in the search box. Select **Search Units** if you are looking to find specific lanes or **Search Unit Data** to search lane data. By default, the system searches lane data.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/eAjwrxypQBuu7a1bvIbWwA/en-us_image_0000002793023338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=124BE6B683D62653300D171C7F90F36D0307348B3D879D8D7C21FD8DF821C4A6)
2. Search for lane data. You can specify whether to search across the entire time range or within a selected time range both before you enter the search keywords and after the search results are displayed. In addition, you can select a particular lane to search within.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/tRD1ewbqS7KT8nKAQPk9BA/en-us_image_0000002821823295.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D62D417F675AB0470797497034D2449ED68EAF88DC40D3F966DDDCED29B67739)
3. Click the **Cc** button to toggle case sensitivity for keywords. Case-insensitive search is enabled by default. Clicking the button automatically re-triggers the search, and the result count is displayed on the right side of the search bar. Keywords that yield matches are logged in the search history. You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/nOmhYNTwRsOFUmwjHi-Wpg/en-us_image_0000002793023358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF15E0AD41C735DD20F9EF39DC32CFF267D7391C2C3A79B02690195E22804BF6) or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/nqR0Wf4RTxmaAXevwauP3g/en-us_image_0000002792863406.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=49017B08FEC84190067FC672353AE5E88D25D4BC4212D23D6636ACDAFBF4EEF0) to navigate through the results. As you click through the results, the lane panel automatically jumps to the corresponding location, highlighting the selected result, and the details panel automatically refreshes to display the detailed data.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/zS3Qh03aRaGsK1IZ_EQGDQ/en-us_image_0000002792863380.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4749D69EF8138FF3EB7872CB613B2EA3CB5818BD37A6266C8F548D15074DC09)

#### Offline Symbol Parsing

To help you analyze native function hotspots, DevEco Profiler supports symbol import. You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/pvwOs9APRh-RdDEcbRHK3w/en-us_image_0000002793023348.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C804034D0887A2E2393F4E3EEDEB0A60D9D9649908D230097E72B2B4CBCE9C70) on the toolbar and select the .so library with debugging information to import. The tool uses the information to convert the collected function offset information into source code symbols (including system .so libraries, user-compiled .so libraries, and third-party libraries).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/F6g9zEWeSgy1IE5CRm8rJA/en-us_image_0000002821823281.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F85D63E226ABDCC5B43812C62B35AC48A64EB24BF78E0AEBECEDFCB60C622681)

- For offline import of .so libraries with symbol information, their optimization levels (such as -O1, -O2, and -O3) must strictly match those of release .so libraries. You can view or configure the compilation optimization level in CMakeLists.txt.
- To prevent start address mismatches from affecting resolution accuracy, ensure the offline-imported .so library with symbol table information uses the same compiler flags as the release .so library.

#### Code Navigation

Finding the source code of the problem is the most important part in profiling. For the function stack frame information displayed on the details panel (as shown in the figure below), you can double-click a stack frame node. The tool opens the related source code file in the editor and locates the code line. The prerequisite for using this feature is that the app being debugged is compiled in the current project of DevEco Studio and the source file is not moved.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/CkAAyIXRRj2jx8VUdKhcgQ/en-us_image_0000002821823299.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=42F18F31D8388A10326F0C64A5266A1F9FAE19EC1C67D75EC65FB38159E4BEEA)

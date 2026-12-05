---
title: "ArkUI Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-analysis
fileName: ide-arkui-analysis
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Janky Frames Analysis"
updated: "2026-12-03 06:50:52"
---
# ArkUI Analysis

#### Function Description

The ArkUI analysis template is intended to identify frame freezing and frame loss issues caused by prolonged component execution, inefficient page layout, and state variable updates. Common scenarios include: performance issues caused by excessive layout nesting; inefficient data structure design where the app uses a large object and updates only certain properties, yet unchanged properties are also updated, causing redundant refreshes; child components redundantly binding to the same state variable in a parent component for updates; and incorrect decorator usage, such as using @Prop to pass a large object for deep copy.

The ArkUI analysis template supports the following lanes: APP Frame, ArkUI Component, ArkUI State, ArkTS Callstack, Callstack, CPU Core, and Process. This section describes the ArkUI Component and ArkUI State lanes. For details about other lanes, see the corresponding template.

- For details about the APP Frame lane, see Frame Analysis.
- For details about the ArkTS Callstack and Callstack lanes, see Basic Time Analysis: Time.
- For details about the CPU Core and Process lanes, see CPU Activity Analysis.

Before analysis, create an ArkUI analysis task and capture related data. For details, see [In-depth Capture for Problem Locating](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording). Alternatively, click **Open File** in the [session area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-session) and import historical data.

#### Checking the Component Drawing Duration

You can obtain statistics such as the component drawing frequency and duration from the ArkUI Component lane.

1. Drag the mouse on the timeline to select a time period.
2. The **Summary** tab displays the drawing statistics of custom components and system components during the recording, including draw count, total duration, minimum duration, average duration, maximum duration, and duration standard deviation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/h6qk3XlPQO-X0S9ohUTtjw/en-us_image_0000002821742519.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=776E1F35BD6D4C3D795F9DBD58AD0A65394CA811CA817A6A4E340A20CE690CAD)
3. On the **Details** tab, you can view component details by timeline. In addition, the **More** pane displays information about the component tree where the component is used as the root node.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/CYgJQpBkSIq1g3ywEPTK3A/en-us_image_0000002792862602.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=47D512A1841D31CF2C661AD176F6DFBDB4727D40BE0795856F2FEC7332541BE9)
4. Click a bar in the ArkUI Component lane to display the **Slice Detail** pane. You can click **Name** in the panel to redirect to the corresponding Process sub-lane, with the trace information selected. In addition, the **More** pane displays information about the component tree where the component is used as the root node.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/alqZdJa9RaaS0XeEFfsGpA/en-us_image_0000002792862604.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5B934F6E0F27475150D0CC71651AF3D80F22FD248BAB68D7B70A8E570DE9C1E)
  Due to privacy and security policies, the ArkUI Component lane is not available for apps that have been released on AppGallery.

#### Checking Status Variable Changes

1. Click the ArkUI State lane. Inspect changes in state variables that occurred during the recording in the data area below the lane.
  - The Summary tab displays the names, the number of changes, types, owning components, and owning classes of state variables.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/hdHJ3INjSnKZa-fqd-gciw/en-us_image_0000002793022574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA5229EC6F8DE45D30715674DBD8C38B7AB938708BD4E50DBD1A0D46FCEB0F01)
  - The Current Value tab displays the changes in state variables in chronological order. The Current Values column shows the value after the change. Select a data record in the Current Value tab. The time position of the data record is displayed in dotted lines in the lane area. The More pane on the right displays the component associations affected by the state variable. Turn on the Delivery Chain switch at the bottom of the page to view a diagram of the components affected by the state variable.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/HohtupnAQrm0gu6-IGKNQw/en-us_image_0000002793022580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=24A23726436E0E483D46959925059EB7D9FF4223B1FE106A257B022FCA9CA836)
2. Locate the time point of state variable change that may cause jank, select the corresponding time range, and choose the ArkUI Component lane to view the update time of the corresponding component.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/2VeXyPeASb6bYNj8YLmsCg/en-us_image_0000002821822515.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE1DF1DCA75A2B280A1752397BDAE6566BD403CE2D763F1D92584132874D5043)

- Due to privacy and security policies, the ArkUI State lane is not available for apps that have been released on AppGallery.

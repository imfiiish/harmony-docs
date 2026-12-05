---
title: "Frame Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-frame
fileName: ide-insight-session-frame
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Janky Frames Analysis"
updated: "2026-12-03 06:50:38"
---
# Frame Analysis

#### Function Description

During app/atomic service development, if jank occurs, such as unsmooth form sliding, slow page interaction, and choppy animations, you can use the Frame template provided by DevEco Profiler to capture key data throughout the jank occurrence and pinpoint root causes for frame drops and stuttering.

The Frame template supports the following lanes: Anomaly, User Events, Frame, ArkUI Component, ArkUI State, User Trace, ArkTS Callstack, Callstack, Network Traffic, Network Request, Energy, CPU Core, and Process. This section describes the Anomaly, User Events, and Frame lanes. For details about other lanes, see the corresponding template.

- For details about the ArkUI Component and ArkUI State lanes, see ArkUI Analysis.
- For details about the User Trace, ArkTS Callstack, and Callstack lanes, see Basic Time Analysis: Time.
- For details about the Network Traffic and Network Request lanes, see Network Diagnosis: Network.
- For details about the Energy lane, see Energy Consumption Diagnosis: Energy.
- For details about the CPU Core and Process lanes, see CPU Activity Analysis.

Before analysis, create a Frame analysis task and capture related data. For details, see [In-depth Capture for Problem Locating](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording). Alternatively, click **Open File** in the [session area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-session) and import historical data.

#### Checking GPU Usage

Expand the Frame lane, which displays the GPU usage of the current device. The sub-lane displays the frame data on the app and Render Service.

In the sub-lanes labeled **RS Frame** or **App Frame**, frames that are rendered normally are displayed in green; janky frames are displayed in red.

- During frame rendering, the app submits a rendering request to Render Service, which submits the request to the hardware for compositing and rendering. This means that frames on the app are associated with those on Render Service. However, they are not always in a one-to-one association, since frames from multiple apps or multiple frames from the same app may be submitted to the same frame on Render Service.
- The expected duration required for frame rendering is related to the frame rate. Generally, the frame rate is 60, and the corresponding Vsync period is 16.6 ms. That is, the frame rendering duration on the app or Render Service must be within 16.6 ms. If the actual end time of frame rendering is later than the expected end time, the frame is considered frozen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/rnolBZjeQ8GjCX3AzzfPOw/en-us_image_0000002821822911.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F120E865DDA825B4F6F0B38592D70183D211FD5FFE2929459886A492F0D7862)

#### Checking Frame Data Statistics of All Processes

1. Drag the mouse on the timeline to select a time period.
2. Select the Frame lane. On the **Statistics** tab, frame information in the selected period is displayed by process. The information includes the jank rate, number of jank times, maximum number of consecutive jank times, maximum jank duration, average jank duration, and average normal duration.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/fa49EzkvQEygjnfCNLufpw/en-us_image_0000002821742915.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=00DEC60EF2953088C6366ADC316CD633CF58C55BD4317B23C79C814C48257777)
3. Click the redirection button of any process in the **Statistics** list to go to the **Frame List**. This area displays the start time, total duration, GPU duration, and jank type of each frame of that process.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/eRIr94a4Qn-IF-4urzmOAg/en-us_image_0000002821822901.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AFC301A9A406F2DD5A0FBCC3D8B325FEEC2AB067DF74CCCB079F2439CA3F43B)
4. Click any frame in the **Frame List**. More key information about the frame is displayed in the **More** area on the right. You can learn about the expected start time and expected duration of the frame. You can also click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/I3nJOjHSTIe_TrqCWukcZg/en-us_image_0000002793022960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D75E0D4FDBD162DF5D1AE01250B7F50A969157F9E5869FA17817B33EE6C6D1C0) to navigate to the associated slice.

#### Checking Frame Data Statistics of a Process

1. Drag the mouse on the timeline to select a time period.
2. Expand the **Frame** lane and select a sub-lane with the **App Frame** or **RS Frame** label.
  The **Details** panel in the lower part displays the RS frame statistics in the selected period, including the start time, total duration, GPU duration, and jank type of each frame.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/KRwzHqhyRaSmsD6frGem1w/en-us_image_0000002821742909.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F26ED6EFE8443308074FA080B69BCEA172617CD54684EED7A42DEF161831B85)
3. Click any frame in the list. More key information about the frame is displayed in the **More** area on the right. You can learn about the expected start time and expected duration of the frame. You can also click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/FpXqaN74Tu22xD-5HMD02g/en-us_image_0000002792862976.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C9F54A97E071552AC07E546B775632CAA038010424EFA368D752B773CE86FE8) to navigate to the associated slice.

#### Checking Frame Information

Expand the **Frame** lane and select a sub-lane labeled **App Frame** or **RS Frame**. The upper part of the selected [lane's chart area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-data) shows the non-UI functions with the longest duration, while the lower part shows the UI main thread lane. If you hover over a frame, a tooltip is displayed, showing the jank information of the frame.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/b3CZGn8cQzSiOU6hLwN5-w/en-us_image_0000002792862986.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=25E09BF358BB4DAFFF164F44B98F96B59B05EF3D789F1506C0528DD476078F81)

The key information for the selected frame appears in the

Frame

pane at the bottom of the window, such as the VSync ID, start time, app duration, app logic execution time, render service duration, GPU duration, total duration, jank type, and potential root causes for jank. In sub-lanes labeled

App Frame

, the

Non UI

area lists top time-consuming non-UI functions, showing details including the start time, end time, duration, and function name.

- After an object is selected, DevEco Profiler automatically associates the slices related to the object with arrows.
- If the frame exceeds the expected end time, two lines are displayed, corresponding to the expected start time and expected end time. The two lines are used for association analysis of traces or function sampling.
- The following jank types are available: No Jank (no frame freezing), AppDeadlineMissed (frame freezing on the app), and RenderDeadlineMissed (frame freezing on Render Service).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/kOugxnK9RdWJD_m5jZOsvg/en-us_image_0000002793022952.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE2CA007F1BFC58402BC9622FF44543B0388D1B10C4B68457D31AF3FC880C585)

#### Viewing the Page Layout of a Specified Frame

Since DevEco Studio 5.1.0 Release, you can view the layout information of a specified frame in the latest recording session.

Since DevEco Studio 6.1.0 Beta1, a **Frame Layout** toggle has been added to the settings menu accessible via ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/8QopCesLQOyB9Cv0Xjnfjg/en-us_image_0000002821742879.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=994103F88FBF833D904A4C4839EEEA73B429981D9C3BA1A523C47845E5E21CE2). When the toggle is disabled, viewing the layout information of a specified frame in the latest session is not supported. This toggle is disabled by default.

Currently, this feature is not supported on wearables.

1. Expand the **Frame** lane and click any frame in a sub-lane labeled **App Frame** or **RS Frame**. The **Details** area displays the detailed information about the frame. Click **Open Layout** to open the corresponding .arkli file in ArkUI Inspector. Click **Download Layout** to download the .arkli file to a specified directory. Then, you can manually import the file to [ArkUI Inspector](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-inspector) to view the page layout information.
  Before clicking **Download Layout** or **Open Layout**, ensure that the app is running in the foreground so that full rendering data can be replayed and the .arkli file obtained.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/hfi_d1QsTNaBZoyBk4szQA/en-us_image_0000002821822925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B76066990216F5B4F8443FA7EF35804F32D368060CED015C03957295BD6BF6C6)
2. You can view the component tree and component property information in ArkUI Inspector. Currently, the following components are supported:
  - BackgroundFilter: background filter.
  - nodeGroup: node group type. The value 0 indicates a node that is not part of any node group, 1 indicates a node group marked by an animation, 2 indicates a node group marked by UI, 4 indicates a node group marked by the user, and 8 indicates a node group marked by a foreground filter.
  - nodeGroupReuseCache: cache usage. The value 0 indicates that the cache is being generated or no cache is needed, and 1 indicates that the cache is being reused.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/6g6RvTtUQRGgXJQhTrk6YQ/en-us_image_0000002821742891.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=139048E787760AFFA70844B8037474AC13517F9F412E5C061E52A3D00B5FEC19)

#### Viewing Frame Rate Statistics

1. Expand the Frame lane and drag to select a segment of data.
2. Sub-lanes labeled **App Frame** or **RS Frame** display an FPS marker, which shows the frame rate statistics for the selected range.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/bE6jjxGMRa2s4Urx4NFB_w/en-us_image_0000002793022946.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2780C958C6AC980357211DFC837EF9FCF291FA11C0C54957C5D8927D1B4894B)
3. In sub-lanes labeled **RS Frame**, enable **Only ArkWeb data** to filter data that includes ArkWeb frames.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/c_YBfpRUQS25IXSbaPYTRQ/en-us_image_0000002821822903.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=96BCE4F5FAF1AAA17F13F4E42D86FB4DDB899D5264A6B4EEF105E8E9F65D74A2)

#### Viewing Animation Details

Animation smoothness is crucial for a positive user experience in apps. To help you optimize animations for a smoother experience, DevEco Profiler provides profiling for animations.

Expand the Frame lane and view the Animation sub-lane. Hover over an animation to display its detailed information, including the response latency, animation duration, completion latency, expected frame rate, and FPS.

- Response latency: displayed in green if the latency is less than or equal to 85 ms; displayed in light green if the latency is greater than 85 and less than or equal to 150 ms; displayed in light red if the latency is greater than 150 and less than or equal to 250 ms; displayed in dark red if the latency is greater than 250 ms.
- Animation duration: displayed in green if the FPS is greater than the target frame rate; displayed in dark red if the FPS is less than the target frame rate. In smart refresh rate mode, where the frame rate is variable, the color is gray. The target frame rate is related to the expected frame rate. Typically, the expected frame rate is 60 Hz, and the target frame rate is calculated as 60 Hz x 91.7%.
- Completion latency: displayed in dark red if either the response latency or the animation duration is displayed in dark red.
- Expected frame rate: highest frame rate at which the system operates smoothly, such as 60 Hz, 90 Hz, or 120 Hz. In smart refresh rate mode, the expected frame rate is not displayed.

In the [Launch template](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-launch), click the Frame lane. The details about the startup animation are displayed in the **Details** area, and the animation data list is displayed in the **More** area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/m8X1fsHGQKWFnL_PrRR0sw/en-us_image_0000002821742881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=04B798B6D2ED593EB8C0853592D0153A16DC776003578648ADA806AAC77BCC7F)

#### Checking the Component Animation Information

Since DevEco Studio 6.0.0.828, the Component Animation sub-lane is added to the Frame lane to display various animation types in the app from the perspective of components, including attribute animation (**animation**), explicit animation (**animateTo**), and keyframe animation (**keyframeAnimateTo**) and page transition (**pageTransition**).

In the **Details** area, you can view detailed information for each animation, including start/end time, frame rate, animation curve type, and the component properties affected by the animation. Click an animation in the list. The **More** area on the right displays the property change process of the component affected by the animation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/Ptyt_CvRSZ-jz-7qaEGabA/en-us_image_0000002792863002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=344AC03700485591546CE557DAA89167F3C9AABC996DB00B6FC131FD1208E625)

#### Inspecting Frame Loss and Stuttering in Dynamic Frame Rate Scenarios

The Lost Frames and Hitch Time sub-lanes are added under the Frame lane to identify and optimize stuttering and frame loss issues.

- Lost Frames: displays the number of frames lost in the current time period. The Lost Frames result is rounded to the nearest integer using a custom rounding rule (round down below 6, round up at 7 and above) for statistical purposes.
- Hitch Time: displays the duration of stuttering in the current time period. It is calculated by subtracting the expected time for a single frame from the interval between two consecutive frames. If the result exceeds 70% of the expected time for a single frame, it is considered stuttering.

1. Create a Frame analysis task, and capture related data. If there is any frame loss or stuttering, rectangular graphs are displayed at the corresponding timestamps in the Lost Frames and Hitch Time sub-lanes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/vC1mf3nKQn-vjeKnC1bYxA/en-us_image_0000002821742899.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B96F200F3F3F6A30D5ECF55F3F527841A62B7DA5FD835F4F2088025BB401D71)
2. Hover over a specific time point in the lane chart. The tooltip displays the number of lost frames and the stuttering time for that period.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/RmYv9C6JRiSLfYcDOklnbA/en-us_image_0000002821742877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D78FC7FB474ADD08D5EF27FFD8E37D97588A81F95ADA2BF3C598BD2308B81AD2)

#### Checking the Frame Rate of a Component

You can use the Display Vsync and DisplaySync_cb(tid) sub-lanes in the Frame lane to detect the variable frame rate.

- Display Vsync: displays the screen refresh rate in the selected time period. The distribution statistics of VSync signals in the period are collected by the following categories: ≤ 30 Hz, 30–60 Hz, 60–90 Hz, and > 90 Hz. The statistical items include the distribution ratio, minimum/maximum/average duration, and average Hz of each category in the selected period. When the underlying system adjusts the frame rate, the information is updated automatically. This helps you know whether the VSync changes meet your expectations. This lane supports data collection only on devices equipped with a hardware screen.
- DisplaySync_cb(tid): displays the frame rate of a component, for example, DisplaySync or XComponent. The frame rate is variable in different scenarios during debugging. Therefore, you need to check whether the actual system performance meets the expectation. This is especially true for rendering of DisplaySync, which is executed in the UI main thread. Simultaneous rendering requests will be queued in the UI main thread, and any delay affects the rendering of other components, causing UI frame freezing.
  As shown in the following figure, in vsync2 and vsync4, the component rendering in the VSync period takes a long time, squeezing the rendering time of the next Vsync period and causing frame loss.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/ifeaxoXzQoS7dGJrFXEWfg/en-us_image_0000002792862978.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D19108F9118CCB30AE971729CB57DA5E9DA303F29A15E59DF5AECC3D8C05EEB7)

1. Select the Display Vsync sub-lane and drag the mouse on the timeline to select a time period.
2. On the details panel, view the screen refresh rate, maximum duration, minimum duration, average duration, and average number of frames in the selected period.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/ZIee2U5rSjyl_ulx5FaSIA/en-us_image_0000002793022974.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=6439944FF53762C81F91F837785627BAB1907A227AB50C0A5C1A220F932DA8DC)
3. Select the Display Vsync sub-lane to view the duration and frame rate of the current frame.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/9noLMgxfRtKT52KW0T9tcg/en-us_image_0000002792863014.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=14DC565ADA846E01F63BAC77577906553C719E62B77B1EF0BFC5FDBAC1C01C80)
4. Select the DisplaySync_cb(tid) sub-lane to view the frame rate and rendering time of the component on the app side.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/N6ZiqQfjTJiQ2lxQ0j50yg/en-us_image_0000002821742913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E5F26D4D584F9DB35991239B48F8136CB70C6883EC273FE0738ED2C0C5FC572)
5. If frame loss occurs in the component, the DisplaySync_cb sub-lane displays the frame loss information in red.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/k-bZWJjGTqCBENdFEwAtXA/en-us_image_0000002821742885.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=80BB342C37506E05EF25A209BFDA8552F06C7B60C03D79DE13DC306580886746)

#### Identifying Prolonged Decoding and Threshold-Exceeding Serialization or Deserialization Operations

If there are images in the project and jank occurs during decoding or rendering, you can use the Anomaly lane to check whether an alarm indicating slow decoding is generated during decoding in the main thread. If yes, determine the time period when the alarm is generated.

If worker threads of TaskPool or Worker are used in an app, cross-thread object transfer is typically triggered, along with serialization and deserialization operations. For serialization and deserialization operations exceeding the duration threshold, the Anomaly lane provides corresponding duration alerts, showing the start time and duration of the operation.

1. Drag the mouse on the timeline to select a time period. When the duration exceeds 50% of the VSync period, a red alert "Image decoding has exceeded 50% of the VSync time" is displayed in the Anomaly lane.
2. On the details panel, view the statistics on excessive decoding time, including the type, resource name, count, total duration, minimum duration, average duration, maximum duration, standard duration deviation, source size, and target size.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/hkOeNSh4SYGBzc1n4imfnA/en-us_image_0000002792862994.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=18AA3F229F0E9DDA8AEDEB0899F9CF994A957F39E0CEB2282B9ABA38EE0D0875)
3. Check the Anomaly lane for warnings on serialization and deserialization operations that exceed the threshold in terms of time consumption. You can click the lane start configuration button on the toolbar to configure the detection threshold, with the default threshold set to 8 ms.
4. On the details panel, view the statistics on time consumption of serialization and deserialization during the recording period, including the type, count, total duration, minimum duration, average duration, maximum duration, and standard duration deviation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/P83EfLhzS22qt_HleQr-XA/en-us_image_0000002792862974.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBA1C42D54809A4A83AA443C10D83E95A81BB01C4DBF130B973DE35C30BE9120)
  Due to privacy and security policies, the Anomaly lane is not available for apps that have been released on AppGallery.

#### Checking Duration Statistics of User Events

In jank and frame drop scenarios, view user events in the User Events lane to check information such as the event start time, app processing start time, and app processing duration.

1. Select the User Events lane and drag the mouse on the timeline to select a time period.
2. The details panel displays details about user events in the selected period, including the user event ID, event start time (**Input Time**), app processing start time (**Processing Start**), app processing duration (**Duration**), and event type (**User Event Type**).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/hRaDaqkLQu-sKc-ebz_aUQ/en-us_image_0000002792862982.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D0E6E99DD343200A6C0430F3CA344B62CF0E16321DCAA792564D8AFB884071B)
3. Click a bar in the User Events lane. Details about the event are displayed in the **Slice Detail** area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/XWDT7U63R9eumZOOZK8CVQ/en-us_image_0000002821742923.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F8AE45A6EAB3FBAFFA384EC4B900058367EA13CA5EFCD494738DAE767C86E01)

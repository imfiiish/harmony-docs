---
title: "Analysis of Invisible Foreground Animation Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-frontend-invisible-animation-analysis
fileName: bpta-frontend-invisible-animation-analysis
lang: en
section: "Best practices > Application Quality > Power Consumption  > Analysis of Applications' Power Consumption"
updated: "2026-11-23 13:53:17"
---
# Analysis of Invisible Foreground Animation Issues

If invisible animations are detected during basic power consumption quality tests or application release review, you can analyze the issue using the following steps.

#### Confirming Exceptions

When an app is submitted to AppGallery for release review, the system checks whether there are any empty refreshes when the animations are invisible. You can use a USB connection to enable the debug log function for graphics by running the following command on the device:

```
hdc shell hilog -b D -D 0xD001406
```

Then, run the following command to monitor the log output:

```
hdc shell "hilog | grep 'Node skip'"
```

Run the app to reproduce the scenario and observe the log output. Each line of "Node skip" indicates that a frame of the unified composite layer is empty. If the log appears more than five times per second, it may indicate that the current page contains animations that are invisible in the foreground.

#### Analysis

The invisible foreground animation issue is caused by improper lifecycle management and start/stop control of components. For example, an animated image component may continue rendering frames even when invisible if it lacks a callback mechanism to detect visibility changes or fails to stop rendering after such callbacks. This can lead to significant power consumption and overheating across all application scenarios. The invisible foreground animation detection can identify and prevent the component from continuing to perform unnecessary rendering and drawing operations in an invisible state, thereby avoiding additional CPU and GPU resource consumption. To analyze invisible foreground animation issues, the app must have sufficient event listening capabilities to detect event changes in a timely manner and stop the refresh behavior. Typical events include switching the app to the background, component being blocked, switching to a new page, and scrolling out of the screen.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Category | Sub-category | Cause | Impact Severity | Whether to Trigger Idle Layer Rendering |
| Redundant animation | Redundant animation | 1. An app uses the **Animate** method, but the lifecycle management of the bound component is defective. 2. The frame rate is not as expected due to improper setting of **repeat**, **duration**, or activation of the frame interpolation feature. | Moderate. After the animation is delivered, the UI side has no load, but the **DisplayNode** composition of RS is affected. | Absolute |
| Redundant drawing instructions delivered by the app process | The ArkUI component has drawing and rendering tasks | 1. The component is still being drawn and refreshed after leaving the screen. 2. Unnecessary node property changes cause layout and other refresh tasks. | Moderate. The UI and RS processes are affected. In certain scenarios, the system may provide fallback handling, but residual effects are limited to RS performance. | Possible |
| Custom component update | The attribute or status of the custom component is updated, but the **render_service** determines that the screen does not need to be actually redrawn. | Moderate. The UI and RS processes are affected. | Possible |  |
| UI animation | The frame of the animation step implemented in the UI thread is determined to be empty in the dirty area on the **render_service** side. | Moderate. The UI and RS processes are affected. | Possible |  |
| Vsync methods are used to execute drawing tasks or heavy service logic. | The **DisplaySync** method provided by the system is incorrectly used to execute drawing tasks. | Moderate. There are continuous **DisplayVsync** tasks in the UI process. | Possible |  |
| **NativeVsync** is incorrectly used. As a result, a heavy load task is continuously executed. | Large. Idle rendering caused by Vsync is highly dependent on third-party control and is difficult for the system to detect. | Possible |  |  |
| Redundant self-drawing buffer class | An app applies for unnecessary self-drawing content. | There is continuous buffer production. At the last ring of the rotation, the buffer is released in RSUni because it does not need to be displayed. | Large. The independent buffer rotation load affects RS, and the buffer producer load is often heavy. | Absolute |

#### Analysis Procedure

#### Analysis Using Profiler (Recommended)

In [DevEco Studio](https://cbg.huawei.com/#/group/ipd/DevEcoToolsList)6.0.0 (the phone version must be HarmonyOS 6.0.0 or later), the automatic fault detection and analysis capability has been added to address invisible foreground animations. You can perform the following steps to locate the fault:

1. Capture trace information.
  Click the Profiler, select the app process to be analyzed, create an Energy session, and perform operations on the app according to the reproduction path. Observe the **Energy Anomaly** lane. If an anomaly is marked in red, an idle rendering anomaly is identified.
2. Analyze trace information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/TIn_tlWUSiOV0Oh_bLmdDQ/en-us_image_0000002795405128.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2B128DEB60D70CEF4ABA00FB206782C11C964D7694AAF6557E0D3B5D20A77DB)
  1. Click the red area of the Energy Anomaly lane to view details about the reported anomaly, as shown in the preceding figure. Some key information is marked with numbers.
    ①: reported anomaly information
    ②: **Anomaly Type**: anomaly type
    ③: **Anomaly Information**: abnormal component information
    ④: **Anomaly Reason**: anomaly reason
    ⑤: **More**: specific frame information about the anomaly
  2. Click an anomaly column in Details to display more information.
  3. Select a frame and click the jump arrow to view details about the current idle frame.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/azRdTMdeQVWdOXjN8xvYnQ/en-us_image_0000002824005113.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=02522F297403B197559BB98E317A3FD1C6AD9F2D20B06E7BBC8ADB7E32BC5A85)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/fFff_T6GRYq0wQVr3Nxuxg/en-us_image_0000002824005115.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=48DDD85DB26A2EF0C0AB3171F564B2FE118CB9B115FD95C5CD41C4F087C5BF81)
  4. On the idle frame page, click Open Layout under Details to display the layout information.
  5. Expand the layout components in Component Tree. The components with the exclamation mark (!) icon on the left are the components of the current idle frame.

#### Trace Analysis

You can also directly analyze the trace to locate the problem.

1. Use DevEco Profiler to create an Energy session and record the process of reproducing the preceding scenario.

2. Analyze the trace to check whether the problem is reproduced. After capturing the trace, expand the **render_service**process and pay attention to the child threads **render_service** (responsible for unifying UI drawing instructions and executing animations), **RSUniRenderThre** (responsible for layer drawing and multi-layer effect synthesis), and **CompThread** (responsible for screen display). As shown in the following figure, if the **RSUniRenderThre** thread contains "H:DisplayNode skip" (corresponding to the **ScreenNode** layer), it indicates that the unified drawing layer **ScreenNode** has been generated for the current frame. In this case, screen display is not required (usually because the screen content does not change). In this case, you need to check whether the UI component has the issue of unnecessary refresh. If the **ScreenNode** layer is successfully displayed, you can find "H:ReleaseBuffer name: ScreenNode" in **CompThread**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/4XsLu2TvSnKtEs5sMnSHOQ/en-us_image_0000002824005111.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DBDEF993867343F3D12CC2884AF0C64B50A7B98D609E61557BD05618C2E4FC1)

3. **ScreenNode** is the unified drawing layer provided by HarmonyOS. When the UI-issued drawing instructions do not result in an actual page refresh after the drawing is complete, the system triggers a ScreenNode skip to prevent redundant screen refreshes and reduce hardware power consumption. Therefore, to resolve the ScreenNode skip issue, you need to analyze trace data in combination with the component refresh logic in the code, assess its rationality and necessity, and identify the problematic component.

#### Common Root Causes

#### Redundant Drawing Instructions Delivered by the App Process

1. Tool analysis (recommended)

The Energy template of DevEco Profiler can be used to analyze the abnormal components and anomaly types, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/wFa9gSsTSW232ujb59mLUA/en-us_image_0000002823965131.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F19032332C2FFCC6026750161A53A577D0F2B95E7A48DB7DA96290646466CE8)

In the **Energy Anomaly** lane, click the red time point of the anomaly. In the **Details** area, if RS empty run is displayed and **Anomaly Reason** is "The app delivers a drawing instruction", it indicates that the Render Service process is running empty due to redundant drawing instructions delivered by the app process. The component information displayed in **Anomaly Information** (in the figure, the component is **Canvas** and the ArkUI ID of the component is **152**) and the specific empty animation frame is displayed in the **More** area.

2. Trace analysis

Find the faulty frame through DisplayNode skip. In the trace of the **render_service** thread, find the trace point that receives and processes the drawing command request delivered by the app. Search for the keyword **RSMainThread::ProcessCommandUni**. As shown in the following figure, the drawing command from process **40912** is being processed, and the command with the serial number **1532** is being executed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/PuJr9OXdQfiBPvEArA61qg/en-us_image_0000002795565066.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEA1A2276CA69ACB25E542B9CBC1A03797CD023AEC87A61D1764574C16585274)

You can search for **[40912,1532]** based on the information and find the trace point information **H:MarshRSTransactionData cmdCount: 2, transactionFlag:[40912,1532]**. This trace point indicates that two (**cmdCount**) drawing instructions are delivered by the app to RS in this frame. You can continue to use the keyword **H:FlushRenderTask** or **H:CustomNodeUpdate** to view the specific ArkUI node information.

For optimization suggestions for this fault type, see [Low-Power Suggestions for Invisible Components](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/low-power-consumption-suggestions).

#### Redundant Animation

1. Tool analysis (recommended)

The Energy template of DevEco Profiler can be used to analyze the abnormal components and anomaly types, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/93ymmwt-QySXzc4U1KFVZg/en-us_image_0000002795405136.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB03ABD76F0B594923B3ECC318B40E232AC3D6103DBF593D23D73E6FF04C3DB5)

In the **Energy Anomaly** lane, click the red time point. In the **Details** area, RS empty run is displayed and **Anomaly Reason** is "Redundant animation", indicating that the Render Service process is running empty due to invisible animations. The **More** area displays the specific animation empty frames. The **Anomaly Information** area displays the component information (the component in the figure is **Text**, and the ArkUI ID of the component is **131**). The **More** area displays the specific animation empty frames.

2. Trace analysis

In the app instruction drawing delivery mode, **ProcessCommandUni** meets the requirements for instant component refreshing. In addition, the app can refresh **DisplayNode** in Animate mode. After the app sets parameters such as the animation duration (**dur**), number of execution times (**repeat**), and animation API (**animateType**), the first frame delivers the animation drawing instruction (**ProcessCommandUni**) through the app UI thread, as shown in the following figure. The detailed animation execution process can be viewed in the **Frame** lane. Subsequent animation frames can request **Vsync** in the **render_service** thread.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/sxRelNk-RcaCWeuyC-0joA/en-us_image_0000002795565080.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DE14BB9AD2F724CE35ADD449F5BAC43DE2F587B47D0E9BDA50C7E14D804C83F)

As shown in the figure below, you can locate the animation delivery thread (marked as ①, from process **40980**) and the animation execution details (marked as ②) within the **H:Animate** trace point. The animation node is printed in marker ②, and its node ID can be found in the ArkUI tree. Due to the presence of **duration** and **repeat** properties in the **Animate** class, animations may continuously request **Vsync** signals from the **render_service** over a certain period. If the animation node is hidden or destroyed during this time, it may result in idle rendering in **H:Animate**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/fW6niy-fRSWENBEJ-0fUWg/en-us_image_0000002795405144.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=8972FDB24644CE5CF46CACDECE0D52655910DE06B34BE7A7B0C4B81D4796A3CD)

You can find the ArkUI ID of the corresponding component in the ArkUI tree (.txt) based on the ID of the rendering node. The following is an example of exporting the ArkUI tree:

```
hdc shell "hidumper -s WindowManagerService -a '-a'"
@set /p windowId=input WindowId :
hdc shell "hidumper -s WindowManagerService -a '-w %windowId% -default -c'" > arkui.dump
```

Save the preceding code as a .bat file and run it. Enter the ID of the **Focus window:** ( ID of this window) in the input box to generate a .txt file of the ArkUI tree. (Note: Due to security restrictions, this command can be executed only for apps with debug signatures.) You can search for the animation node in the ArkUI tree file to obtain the ArkUI component ID of the node.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/OhDW7fawSTG-ue9jzleO2A/en-us_image_0000002824005105.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CCBE22D8B9A6341FFF839ECD693993EBA3E8CC695DE6BAE409998D9070F69A7)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/h4Fyti2xRGqsdnXuDFL0uA/en-us_image_0000002824005107.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E4C6A07B64D4A330EDB2B97A53DF3D25C3CBAC81E7B87D2660A36A8C79806A8)

3. Optimization suggestions

- Frame rate: The frame rate of the animation directly determines the execution frequency of the RS core rendering service. Considering the actual display effect, it is recommended that the overall animation frame rate be less than or equal to 60 fps.
- You need to set the duration and iteration with caution to prevent idle rendering caused by component hiding and destructor during transition.
- For a component that needs to execute an animation, ensure that the animation stops when the component enters the invisible state or is destructed. You can deliver an animation with a duration of 0 to overwrite the animation that has not been completed.
- For animations such as AnimateTo and keyframeAnimateTo, the UI behavior of the animations is H:JSAnimateTo. During development, it is recommended that AnimateTo animations be created using UIContext. By obtaining the component context, you can avoid the generation of most empty animations. A single component can create different AnimateTo animations under different conditions. It is recommended that you use this.getUIContext()?. to create animations.

#### Redundant Self-drawing Buffer

1. Tool analysis (recommended)

The Energy template of DevEco Profiler can be used to analyze the abnormal components and anomaly types, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/whKvXQ6HTAyFxjpSfcO_Aw/en-us_image_0000002795405142.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=32B02FF84BE77744D9CA35670F73E2F30ADA98066C348206660332E03B17CECA)

In the **Energy Anomaly** lane, click the red time point of the anomaly. In the **Details** area, if RS empty run is displayed and **Anomaly Reason** is "Redundant self-drawing buffer", it indicates that the Render Service process is running empty due to redundant self-drawing buffers. The component information displayed in **Anomaly Information** (the component in the figure is **Web**, and the ArkUI ID of the component is **193**) and the specific empty animation frames are displayed in the **More** area.

2. Trace analysis

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/KP8Wy2dKT-WAyftLCYe71Q/en-us_image_0000002795565082.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8DC01F72A523B841AEFDAB2F0BCE8A50151EE8F64139C7AD05811A44BEE5EC8)

In the preceding trace, search for **H:ReleaseBuffer name:** in **RSHardware** and **RSUni**. If the buffer content is successfully displayed on the screen, **Release** is displayed at the end of the **RSHardware** process, indicating that the buffer is released after being used and returned to the buffer queue.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/3RHa83Q6QdWabU1PugQO7w/en-us_image_0000002823965121.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFAD0C743A4205674F42D9D59257343D1067461F070F7FAEE4FBD35AB2E96708)

If the buffer is not actually displayed, **ReleaseBuffer** is executed in **RSUni**, indicating that the system has triggered a fallback mechanism and the buffer does not need to be rendered by **RSHardware**. The resource load incurred during buffer production and transmission is not reflected in the final display, resulting in redundant load. From the printed information **H:ReleaseBuffer name: xxx queueId: 6631429506443 seq: 97784892**, you can identify that the buffer released during idle rendering has the sequence ID **97784892**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/UoVPk9aaTgaH8hS-qkDl9w/en-us_image_0000002823965115.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5A86359AD2AB303501FE43C1C89277078C9113B0DF9708FB39E321FD15CF786)

To further locate the issue, search for **seq = [Buffer ID during idle rendering]** in render_service. When a buffer queue involved in idle rendering is identified in **RSUniRenderThre**, you can trace the corresponding buffer ID (e.g., 100151309) in render_service. The trace search result reveals the node ID of the RS tree where the buffer resides, as well as the node ID of its parent component, after the buffer has been allocated. You can search for the ArkUI component corresponding to the buffer in the ArkUI tree by referring to the method in scenario 2.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/c-Rq8AEbSrWWxAWEv3DFsw/en-us_image_0000002823965129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=16D51E6B1E450980012E3FE424D90F9C8D8D56999AD72EB31BF2826BBC0407A3)

3. Optimization suggestions

For optimization suggestions for this fault type, see [Buffer Low-Power Optimization](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-buffer-power-optimization).

#### Root Cause Locating

After obtaining the ArkUI component ID, you can use the ArkUI Inspector tool provided by DevEco Studio to [analyze the layout](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-inspector) and locate more component information. Based on the code logic, compare the component status with that when the problem is reproduced. Pay attention to the following information:

1. Component location: If a component is positioned off-screen but remains active, check whether its visibility status is properly monitored in the code. This ensures that the component stops refreshing once it is no longer visible.
2. Component structure: Check whether the component is potentially obscured, whether it has a parent-child or sibling relationship with the currently displayed node, and whether it is part of a drop-down or pop-up animation. If it is created before being triggered, it may cause idle rendering.
3. Attribute variables of parent and child components: The right search box displays the status of each variable during component encapsulation. You can check whether the custom variables related to playback control meet the expectation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/Ji0m18DlRTidKTm6MMtWwQ/en-us_image_0000002795565078.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C861C2FD99F92C69F630931E50EFA2552F28878B931A43A3039B2321DEE65AC)

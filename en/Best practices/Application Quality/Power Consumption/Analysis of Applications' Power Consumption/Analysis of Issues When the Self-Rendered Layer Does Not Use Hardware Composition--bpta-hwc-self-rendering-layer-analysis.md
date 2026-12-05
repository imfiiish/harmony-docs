---
title: "Analysis of Issues When the Self-Rendered Layer Does Not Use Hardware Composition"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-hwc-self-rendering-layer-analysis
fileName: bpta-hwc-self-rendering-layer-analysis
lang: en
section: "Best practices > Application Quality > Power Consumption  > Analysis of Applications' Power Consumption"
updated: "2026-11-23 13:53:21"
---
# Analysis of Issues When the Self-Rendered Layer Does Not Use Hardware Composition

#### Introduction to Hardware Composition for Self-Rendered Layers

Self-rendering is typically used to achieve complex visual effects, high-performance graphics processing, or specific interaction requirements that cannot be fully met by standard controls or components. The self-rendered content of an app can include content drawn by developers, such as video frames, web pages, and complex animation effects. Self-rendered layers are usually used together with other standard components or layers to form a multi-layer overlay UI.

In addition to the general-purpose computing unit GPU, HarmonyOS provides the dedicated hardware composition unit [Hardware Composer](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-utilize-hwc-efficiently#li10223152812152) (HWC) for multi-layer overlay rendering and display in HarmonyOS app development. Compared with GPU, HWC has higher processing efficiency and lower power consumption in multi-layer overlay scenarios. Note that HWC cannot be used in all overlay scenarios that contain self-rendered layers. It can fully utilize its hardware capabilities and reduce the CPU/GPU overhead, heat, and frame freezing only when certain conditions are met.

#### Issue Locating Process

In scenarios where HWC can be used for multi-layer overlay rendering and display, if the conditions for using HWC are not met, GPU composition will be used instead. In this case, the power consumption cannot be optimized, which may affect user experience. During HarmonyOS app development, you can use [DevEco Profiler](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-low-power-design-in-dark-mode#section239515015451) to analyze the multi-layer overlay rendering and display mode. The following uses the video playback scenario as an example to describe how to use Profiler to analyze the self-rendering layer overlay mode:

#### Capturing Traces Using Profiler (Recommended)

1. Connect the device to the PC using a USB cable.

2. Select an app: Start video playback and select the app process **com.example.powerdemon** in Profiler, as shown by ① in the following figure.

3. Select Energy: Click ② to select Energy.

4. Create a session: Click ③ to create a session.

5. Start and stop recording: Click ④ to start or stop recording.

6. After the parsing is complete, click ⑤ to expand **Energy Anomaly**.

7. In the **Anomaly Reason** area of the **Details** column, you can view the reasons that affect power consumption. For example, if the transparency attribute of the self-rendered layer has 120 frames, these frames will be composited using the GPU.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/Lnkh8WOZSHquaJWLDUcVdw/en-us_image_0000002795405160.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=E317685AAC68EE696F8F024E0029D218F5B3A5C08448356A0E4EB655BE97F561)

#### Trace-based Analysis

1. Connect the device to the PC using a USB cable.

2. Select an app: Start video playback and select the app process **com.example.powerdemon** in Profiler, as shown by ① in the following figure.

3. Select Energy: Click ② to select Energy.

4. Create a session: Click ③ to create a session.

5. Start and stop recording: Click ④ to start or stop recording.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/Gc3BkVePTpGPQy8xFVc54Q/en-us_image_0000002823965149.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=120DFD9172E40F4093EB34B49AD413DF5A50EFE5863F4A234843D493ECDDB0A6)

6. After the parsing is complete, click to expand the **render_service** process.

7. Search for **DrawImage(GPU)** in the search box and press Enter. If the number of search results is 0 and there is no DrawImage(GPU) logging in the **RSUniRenderThre** thread of the expanded **render_service** process, HWC hardware composition is used in this scenario. Otherwise, if the number of search results is not 0 and there is DrawImage(GPU) logging in the **RSUniRenderThre** thread of the expanded **render_service** process, GPU composition is used in this scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/fm1MTfxITxG7OFxLLChOEA/en-us_image_0000002824005133.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CA8D7A86706F4BE70D80F361F9303FE327C221AC1BF9EAE20F1CD44A4CA016F)

#### Root Causes of Common Issues

Common issues in multi-layer overlay scenarios that include self-rendering layers and prevent the use of HWC overlay include setting the opacity of the self-rendering layer and overlaying ArkUI components with blur effects above the self-rendering layer.

#### Self-rendering Layer with Opacity

When a transparent self-rendering layer exists, the self-rendering node does not know whether its transparent area can be filled by the underlying opaque UI node during RS node traversal. Therefore, GPU overlay must be used to avoid display issues. As shown in the following figure, the red area indicates the self-rendered layer, and the blue area indicates the UI layer.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/WDlidGd7R3ylOQ1Ws2dSSg/en-us_image_0000002795565100.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4E51F643251C59C249ADCD32BB60C8835239B30B356A95B1DA51D9CFFAF0952)

If the opacity is set for the self-rendering layer and GPU composition is used, you are advised to remove the opacity of the self-rendering layer unless necessary to achieve better performance and power consumption. Example: [Scenario 3: Avoid Setting the Opacity of the Self-rendering Layer Above UI Components](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-utilize-hwc-efficiently#section1547428193417).

#### ArkUI Component Blur Overlapping with the Self-Rendering Layer

As shown in the following figure, an ArkUI component with advanced visual effects like blurring overlaps a self-rendering layer. When the RS draws this component, it must read the content of the self-rendering layer to render it correctly. Compared with the scenario without advanced visual effects, in this case, the content needs to be read and the GPU is directly used to load the self-rendered layer for rendering. Such operations incur significant CPU, GPU, and DDR overhead, leading to increased power consumption and deteriorated performance.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/cA42PZGjR_S6YO6nVVS_9w/en-us_image_0000002795405166.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=C36726057818CC2F3038346AC26C7491A63B0D08E68F818C07C7F867767D1D84)

Therefore, it is recommended that you properly evaluate the necessity of UI visual effects, and avoid the overlap between non-essential advanced visual effect components and self-rendering layers by removing advanced visual effects such as blurring or adjusting the component positions. In this example, HWC is enabled by removing the blur effect from the UI component to optimize the power consumption. Example: [Scenario 1: Properly Using the Blur Component Above the Video Layer](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-utilize-hwc-efficiently#section137998513411).

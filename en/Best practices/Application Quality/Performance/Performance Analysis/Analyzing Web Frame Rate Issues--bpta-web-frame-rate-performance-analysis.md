---
title: "Analyzing Web Frame Rate Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-web-frame-rate-performance-analysis
fileName: bpta-web-frame-rate-performance-analysis
lang: en
section: "Best practices > Application Quality > Performance  > Performance Analysis"
updated: "2026-11-23 13:52:52"
---
# Analyzing Web Frame Rate Issues

#### Overview

In the digital era, the scrolling performance of a page directly affects the smoothness of apps and user experience. Smooth user experience can improve user satisfaction.

In web apps, the scrolling frame rate is a key indicator for measuring user experience smoothness. Frames Per Second (FPS) refers to the number of times the screen is updated per second. A higher frame rate can provide a smoother visual experience. However, in actual applications, due to factors such as limited computing resources and web page or app implementation issues, the rendering content may not be completely drawn within a single frame period during scrolling. As a result, frame loss may occur, affecting user experience. This topic analyzes the common causes of frame loss during scrolling in third-party apps and provides corresponding solutions.

#### Web Scrolling Rendering Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/IidWtU1rS2KdvNRjN-Hfhg/en-us_image_0000002823964927.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=5745DC2CEFD99406ADCE247DC3043B8FE2157EA022B010BC40629ADF5CE06761)

The ArkWeb sub-lane aggregates the trace information of web-related threads. By analyzing the trace points of key functions in the web rendering process, you can analyze the execution process of each frame. The following figure shows the rendering process of ArkWeb scrolling in [asynchronous rendering mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-render-mode#asynchronous-rendering-mode-default). The aggregated web thread information is as follows:

- H:RosenWeb: records the amount of data to be submitted to the Render Service for unified rendering.
- Compositor: handles CPU instruction synthesis for layers and manages dynamic effects as the composition thread.
- CompositorGpuThread: retrieves rendering results from the GPU and sends synthesized buffers to the graphics subsystem for rendering execution.
- Chrome_InProcGpu: performs rasterization.
- VSyncGenerator: generates VSync signals at regular intervals on the graphics side and notifies rendering or animation threads to prepare for next-frame rendering.
- VSync-Webview: receives VSync signals from the graphics side and triggers WebView page rendering or redrawing based on these signals.
- VizCompositorThread: listens for drawing signals, requests the web next-frame VSync signal from the graphics, and triggers system web-related drawing or execution.
- Web app render threads: have names ending with Render and handle graphical rendering tasks, including HTML/CSS parsing, layered layout and drawing, and input event processing.

Because web rendering is an asynchronous pipeline, only the key functions marked with the same color in the figure need to be completed within one frame, and each VSync period (**VSyncGenerator** thread) must complete the functions once. These key functions may be blocked by various factors. You need to analyze the actual situation and cause based on the CPU wakeup relationship.

#### Frame Loss Analysis During Web Scrolling

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/zsjXFhhnRxmNxOUbjoMAfg/en-us_image_0000002824004919.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAC1EB808D66401B8539E4F81D71FE70A751B9F8B25F9D2C975C18B9D0987DA8)

1. Check whether frame loss occurs. Use DevEco Profiler or the screen recording tool to analyze whether frame loss occurs in the Web component. If a delay occurs, continue to analyze the logic.
2. Identify key performance bottlenecks: Find the trace points that take a long time.
3. Select a proper optimization policy based on the issue.
4. Check the optimization effect: After the optimization, capture the trace again to check whether frame loss still occurs.

#### Frame Loss Analysis Tool During Web Scrolling

DevEco Profiler is a scenario-based optimization tool provided by DevEco Studio. You can use this tool to determine the number of frame losses during web scrolling. For details about how to use DevEco Profiler, see [Introduction to DevEco Profiler](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler).

#### Using DevEco Profiler for Trace Capture and Determining the Start and End Points of Web Animations

Page scrolling consists of two phases: dragging and flinging. Dragging refers to the scrolling when you touch the screen. Flinging (inertial scrolling) refers to the scrolling that continues at a certain speed after your finger leaves the screen.

The following trace points are available in the main thread of the app, which can be used to determine the start point of the entire scrolling.

**InputRouterImpl::FilterAndSendWebInputEvent | type=GestureScrollBegin** indicates the start point of the scrolling event.

**InputRouterImpl::FilterAndSendWebInputEvent | type=GestureScrollEnd** indicates the end point.

**RenderWidgetHostInputEventRouter::DispatchTouchscreenGestureEvent | type=GestureFlingStart** indicates the start point of the fling.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/t_cbl0Q4Q-6NLl5PzRsl5g/en-us_image_0000002824004917.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EB66AB9DCD2402A2CB65763E6E9751E9B91013431F60511F73837C86524AA94)

#### Determining the Frame Loss Time Based on the Final Result

The web page is in self-rendering mode. Frame loss determination is based on the buffer status of **RosenWeb**. When **VSyncGenerator** generates RS signals, if the number of buffers identified by the **RosenWeb** lane is 0, frame loss occurs. If there is a buffer, frame loss is not considered.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/S_MET4kaTYGK5oBeip4vmg/en-us_image_0000002823964931.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BC1FB764AA3A3C8DF0544A1B5A7E4870DD904C7026C10F70828E175712A901F)

#### Determining the Frame Loss Cause

After locating the frame loss point, deduce several VSync periods to determine the specific cause. Web scrolling frame loss is generally classified into two types: execution timeout or rendering interruption due to lack of necessary rendering conditions.

For app developers, the problem often stems from poor web page performance or abnormal time-consuming service logic in the app. Developers need to follow up on frame loss issues caused by abnormal execution time of related threads. Based on the web scrolling rendering flowchart, check whether the time consumption of threads such as the main thread of the app, **VizCompositorThread**, and **CompositorGpuThread** is abnormal.

#### Web Scrolling Freeze Optimization Practice Cases

This topic summarizes the causes and solutions of frame loss during scrolling caused by common third-party app implementations.

#### Normal Delivery of Web Gestures Blocked by Service Logic

Gesture event delivery is the starting point of animation. During page scrolling, the web kernel needs to draw the page based on the offset generated by the gesture event. Therefore, each frame should have a gesture event delivered. If the main thread of the app blocks the logic for a long time, no gesture event will be delivered for this frame. Check whether the main thread of the app has service blocking logic. If the logic is blocked for a long time, use [DevEco Profiler](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler) to capture the trace and determine the source of the running segment.

1. Using offline Web components blocks the main thread of the app
  **Symptom**
  Frame loss and frame freezing occasionally occur when a user swipes on a web page of the app for the first time.
  **Issue trace**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/Ix0cV91nS-q_DSuA9X3CXw/en-us_image_0000002795404942.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=E30BEEE086307640295F9B05629A8F6FABFBD755D3EBCB660DA436DC4EC1561E)
  **Cause analysis**
  1. When the app jumps to a web page, an empty offline **Web** component is created to speed up the loading of other pages.
  2. After the page is loaded, the user scrolls the page, which triggers the creation of the offline **Web** component.
  3. The creation of the offline **Web** component blocks the main thread of the app. When the VSync signal arrives, the web gesture cannot be delivered normally. In this VSync period, ArkWeb cannot complete the drawing and no buffer is generated.
  4. When the next VSync signal is delivered, **RosenWeb** is **0**. As a result, the graphics side cannot obtain the buffer for display, causing frame loss.
  **Solution**
  You are advised to create offline **Web** components when the system is idle.
2. A large number of JavaScript Bridge (JSB) tasks block the main thread of the app. (JSB is the communication bridge between the JS and native layers in HarmonyOS.)
  **Symptom**
  Frame loss and frame freezing occur each time a user scrolls on a page of an app.
  **Issue trace**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/usIHz1iMSmCHEcW-qCQxiw/en-us_image_0000002795564882.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=59A3D6940526351E883507B53F28E81EEB0E85B477A2BF36C5D0C038F3D07CAE)
  **Cause analysis**
  1. In a **Web** component, the app uses the [javaScriptProxy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#javascriptproxy) or [registerJavaScriptProxy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#registerjavascriptproxy) API to register the app-side code with the frontend page. After the registration is complete, the frontend page can call the app-side method using the registered object name.
  2. When a user scrolls on the page, the web page interacts with the native app, triggering a JSB task.
  3. The JSB communication task blocks the main thread of the app. When the VSync signal arrives, the web gesture cannot be delivered properly. As a result, ArkWeb cannot complete drawing within the VSync period, and no buffer is generated.
  4. When the next VSync signal is delivered, **RosenWeb** is **0**. As a result, the graphics side cannot obtain the buffer for display, causing frame loss.
  **Suggestion**
  1. If the JSB is triggered by a scrolling event (such as **onscroll**), control the calling frequency on the JS side.
  2. By default, the JSB callback is executed on the main thread of the app. If the callback involves complex calculations, file I/O, or database operations, throw the task to the task pool ([taskpool.execute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#taskpoolexecute)) for execution and quickly return the result.
3. JSView: ExecuteRerender (a function for re-rendering components in ArkUI, which runs on the main thread of the app) blocks the main thread of the app for a long time.
  **Symptom**
  Frame loss occasionally occurs each time a user scrolls on a page of an app.
  **Issue trace**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/v1SwVM4jTSuzmAFiVeQBrQ/en-us_image_0000002795564876.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC6E83DE9680668180EB2C089AC7FE4BCF72DF28D68DD0DB602CB4BF1DC36DC2)
  **Cause analysis**
  1. On a page that contains both ArkUI and **Web** components, some state variables (variables decorated by decorators such as **@State**, **@Prop**, **@Link**, and **@StorageLink**. For details, see [ArkUI State Management](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V5/arkts-state-management-overview-V5#decorator-overview)) are defined, and some properties of ArkUI components are associated with these state variables.
  2. When the user scrolls on the web page, the values of these state variables change. The parent component or sibling component of the **Web** component has a state change, triggering the **build()** function (the core function used to build pages in the ArkUI framework) of the entire view tree to be executed again.
  3. During the component update, the service may bind some time-consuming service logic. As a result, the execution of **JSView: ExecuteRerender** takes a long time.
  4. The execution of **JSView: ExecuteRerender** takes a long time, blocking the main thread of the app. When the VSync signal arrives, the web gesture cannot be delivered properly. As a result, ArkWeb cannot complete drawing within the VSync period, and no buffer is generated.
  5. When the next VSync signal is delivered, **RosenWeb** is **0**. As a result, the graphics side cannot obtain the buffer for display, causing frame loss.
  **Suggestion**
  1. Check whether state variables decorated by decorators such as **@State** or **@Link** are frequently modified during scrolling listening. Reduce the update of such variables during scrolling to lower the redraw frequency.
  2. Reduce the scope of state variables to avoid global refresh.
4. ExecuteJs (a function for executing JS callbacks in ArkUI, which runs on the main thread of the app) blocks the main thread of the app for a long time.
  **Symptom**
  On a page of an app, frame freezing and frame loss occasionally occur during scrolling.
  **Issue trace**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/Emt_sy9sQ8q5rwEPKzW64A/en-us_image_0000002823964929.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD798BC29E42649C10A58F37A2442977C408FD79F869D7E229C6AF2F6E6E8629)
  **Cause analysis**
  1. When the user scrolls the page, some time-consuming service logic of the app is executed in functions such as **onScroll()**, which corresponds to **ExecuteJs** in the trace.
  2. The ExecuteJs communication task blocks the main thread of the app. When the VSync signal arrives, the web gesture cannot be delivered properly. As a result, ArkWeb cannot complete drawing within the VSync period, and no buffer is generated.
  3. When the next VSync signal is delivered, **RosenWeb** is **0**. As a result, the graphics side cannot obtain the buffer for display, causing frame loss.
  **Suggestion**
  1. Check whether the app frequently triggers its own JS time-consuming logic during the scrolling process. Optimize the time-consuming logic or reduce the frequency of calls.
  2. Try to process time-consuming logic in asynchronous mode.
5. Unknown logic of the app blocks the main thread for a long time
  **Symptom**
  On a page of an app, frame freezing and frame loss occasionally occur during scrolling.
  **Issue trace**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/Ml1Hpj0YTYuVHmT1Y7ydFQ/en-us_image_0000002795404944.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A3CBE0B31367428C6F586CF6461F9E16F2C1EB288ED88FF5652263D479FA636)
  **Cause analysis**
  1. During page scrolling, the app's service logic is executed for a long time, blocking the main thread of the app. For example, some time-consuming service logic is periodically executed in the functions related to the **Web** component.
  2. When the VSync signal arrives, the web gesture cannot be delivered properly. As a result, ArkWeb cannot complete drawing within the VSync period, and no buffer is generated.
  3. When the next VSync signal is delivered, **RosenWeb** is **0**. As a result, the graphics side cannot obtain the buffer for display, causing frame loss.
  **Suggestion**
  1. Check whether the app has improper service blocking logic. It is recommended that you manually call [hiTraceMeter.startTrace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hitracemeter#hitracemeterstarttrace) and **finishTrace** at the service entry and exit of the app code to add trace points and locate the time-consuming area.

#### Complex Animations

1. The page directly depends on the GPU hardware capability
  **Symptom**
  A web page uses ultra-high-precision 3D rendering. Each time the page scrolls through the animation area, frame freezing occurs.
  **Figure 1** 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/8DFvMxPgQYeaOpDxS20aaA/en-us_image_0000002824004913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5CD2D2689583EFB0A24560266656C2C8751430472D8C10DB1E8582119020A5F)
  **Issue trace**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/vu9PMF9HRbi69PRO9h4vbQ/en-us_image_0000002823964925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A53DFD2EEAE5767F4A3930068C08FCFED47D134F3D9B21D7DAF768DC6D7EEAB9)
  **Cause analysis**
  1. The page in the issue scenario uses a high-definition and exquisite 3D rendering animation. This animation directly calls the GPU through WebGL for complex calculations, which occupies the GPU computing unit for a long time.
  2. When the page scrolls through the HD animation, the animation starts to be drawn, and the GPU works at full load. The **CompositorGpuThread** in the page scrolling rendering pipeline needs to submit the drawing instruction to the GPU queue. In this case, the GPU is fully loaded and has been waited for a long time. As a result, the buffer is generated late.
  3. During the waiting for the GPU, the VSync signal is delivered for multiple times, and **RosenWeb** is **0**. As a result, the graphics side cannot obtain the buffer for consumption and display, causing multiple frame losses.
  **Suggestion**
  1. Downgrade the animation.
  2. The swipe up or down interaction is not recommended for pages with complex 3D rendering effects.
2. A large number of Gaussian blur effects exist
  **Symptom**
  A page that uses heavy Gaussian blur effects experiences frame freezing during scrolling.
  **Issue trace**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/VJDocCDYTAGL4wid0z0wLw/en-us_image_0000002824004915.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B21A07D7B340568C5A686F108004A0C4E1E54AB67150F0DC9EF4236352D9F03)
  **Cause analysis**
  1. The web page uses heavy Gaussian blur effects. Gaussian blur is not simply pixel shading. The kernel performs multiple rounds of convolution sampling operations on the target area. When a large number of **backdrop-filter** or **filter** attributes are used to implement Gaussian blur effects, if the blur radius is too large or there are too many blurred areas, a large number of computing resources will be consumed.
  2. When the page is scrolled, the Gaussian blur effect is triggered. The time consumed by the two trace points, **DirectRenderer::DrawFrame** and **SkiaOutputSurfaceImplOnGpu::FinishPaintCurrentFrame**, in the rendering process increases significantly. As a result, the web page cannot generate a buffer within the time of a single frame.
  - **DirectRenderer::DrawFrame**: locates in the **VizCompositorThread** thread and manages and schedules the rendering layer. Each Gaussian blur region requires an independent render pass and has complex texture dependencies. As a result, the compositor must spend a significant amount of time analyzing layers and scheduling rendering instructions, slowing down the process of constructing the composited frame.
  - **SkiaOutputSurfaceImplOnGpu::FinishPaintCurrentFrame**: indicates the time required for the GPU to execute the drawing instruction. The convolution kernel of Gaussian blur increases with the radius, resulting in a sharp increase in the number of sampling times. As a result, the pixel fill rate of the GPU reaches its limit, causing a significant increase in the time required for executing the blur shader and writing back the texture in this phase.
  3. During the drawing process, the VSync signal is delivered on the graphics side, and **RosenWeb** is **0**. As a result, the graphics side cannot obtain the buffer for consumption and display, leading to multiple frame losses.
  **Suggestion**
  Reduce the blur radius and the number of Gaussian blur effects used on a single page.

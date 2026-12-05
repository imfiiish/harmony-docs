---
title: "Analyzing Touch Response Latency of Web Pages"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-web-click-response-delay-analysis
fileName: bpta-web-click-response-delay-analysis
lang: en
section: "Best practices > Application Quality > Performance  > Performance Analysis"
updated: "2026-11-23 13:52:49"
---
# Analyzing Touch Response Latency of Web Pages

The following figure shows the effect of loading a web page using the

Web

component on ArkTS. Upon touching a text block, the user may notice a considerable lag before the animation effect commences. To measure the touch response latency, the performance metric commences at the moment the user touches an app element and concludes when the app UI starts to alter. To ensure a prompt response and uphold a seamless user experience, this alteration should occur within 100 ms. You can use DevEco Profiler to quantify the touch response latency and determine whether optimization is required.

**Figure 1**Scene-specific animation 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/B-30vEAkShOByYEF_pRBIw/en-us_image_0000002824004777.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=679D8881C7AED78D7E35191B31407EF4835F3EAB08866CC192DFBA0DFD40D773)

#### Issue Locating Process

#### Web Page Loading Process and Key Trace Points

**Figure 2**Lane graph of loading an overall web page

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/Pt6qJLqiRTmhdISte842qg/en-us_image_0000002795564744.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=22E6C93FC5687F878CD5A2DE4A8283A8AD4DEF864B72326BB37C06F5C905AF10)

| Web Page Loading Process | Key Trace |
| --- | --- |
| Tap event | From the last **DispatchTouchEvent** to the component initialization. |
| Web component initialization | From **NWebImpl\|CreateNWeb** to the time before navigation process |
| Navigation process | From **NavigationControllorImpl::LoadURLWithParams** to the end of **NavigationBodyLoader::OnStartLoadingResponseBody**. |
| DOM and CSS parsing | **CSSParserImpl::parseStyleSheet** and **ParseHTML**, excluding **HTMLDocumentParser::RunScriptsForPausedTreeBuilder**. |
| JS compilation and execution | **EvaluateScript** and **v8.callFunction**. |
| Waiting for downloading network resources | Before **ThrottlingURLLoader::OnReceiveResponse** of the main render thread. |
| End of a touch event response | **NotifyFrameSwapped**, **UnloadOldFrame** or the first **SkiaOutputSurfaceImplOnGpu::SwapBuffers**. |
| Rendering | **ThreadProxy::BeginMainFrame**, excluding **v8.callFunction**. |
| Rasterization and synthesis | From the start of **ProxyImpl::NotifyReadyToCommitOnImpl** to the end of **SwapBuffers**. |
| End of a completion latency | The last **SkiaOutputSurfaceImplOnGpu::SwapBuffers**. |

#### Capturing Traces Using DevEco Profiler

For details about how to use DevEco Profiler to analyze frame freezing and frame loss, see [Frame Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-frame). For response latency issues, determine the response start and end points, pinpoint the area in question, and understand the specific operations involved.

1. Confirm the start point. If the event is triggered by a touch, find the DispatchTouchEvent item on the app, as shown by the dotted line in the following figure.
  **Figure 3**Trace start point
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/v8S0U7exRi23gq5LzClqqQ/en-us_image_0000002795564752.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD9BD335A495C1DEB79BB4C95A057C3F762EDD125C0EF0E144F5BAE9EC26CC67)
2. Confirm the end point. Select the first frame of stable Vsync signals rather than unstable Vsync signals as the end point, because unstable Vsync signals may not trigger rendering on the UI. This section analyzes the touch response latency from when an app element is touched until the app UI starts to change. Therefore, the first frame of stable Vsync signals is selected as the end point.
  **Figure 4**Trace end point
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/vSVDIqSUTzSiFEuy7N1-5w/en-us_image_0000002795564758.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD7F0882EE523EE8DE99A6304BB386D58227082B3DF224E596FACD4DDF7CA7E7)
  As shown in the figure, the subsequent animation has reached the maximum frame rate, indicating that the unresponsive period occurs within the area in the figure.
3. Based on the analysis of the H:ReceiveVsync signal, you can find that several frames occur in the unresponsive phase, but the time consumed by each frame is short. This is also true on the app side, indicating that no heavy load exists in the UI drawing process.
  **Figure 5**Analyzing the trace frame rate
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/k3Lm0EwtSeC9J9vvqhBBxQ/en-us_image_0000002823964791.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFFA9A026722A90C225251C89F697F8487BA4B46381DE6F767C22784C47BA569)
4. In this process, the app occupies the CPU for a long time possibly due to extensive computations.
  **Figure 6**Possible causes for time-consuming operations
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/Ad3Y9h3nRY-xioF7jxECTA/en-us_image_0000002823964805.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=296396B51B54B798B7CA5CC56F2729D1D557E4738CE96E07F9D4EA2C64B2F95B)

According to the preceding analysis, excessive computations may be generated on the web side. You need to use DevTools for further analysis.

#### Analyzing Abnormal Areas Using DevTools

Click [here](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-debugging-with-devtools) to debug frontend pages by using DevTools.

The following figure shows the captured DevTools lane graph. This section analyzes the possible abnormal areas.

**Figure 7**Area division in the DevTools lane graph 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/xuMnDcZ8RNSynCx0eU2faA/en-us_image_0000002824004791.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B814A8DF65C8B34698DBCF68C47D04072125FF5F6D3BECE4AC159CBDC69C62D)

- Area ①: an area which contains the start point. Enter Event to search for touch events.
- Area ②: an area for loading components. It is responsible for JavaScript (JS) execution.
- Area ③: an area which contains the end point of the response. The first frame of the frame lane is displayed.
- Area ④: an area for animation. It is responsible for executing animation.
- Area ⑤: a blank area. It is generally caused by delay functions such as setTimeout.

This page does not involve network interactions. Therefore, some areas such as the network area are not marked. Examples will be provided later.

#### Example for Analyzing Common Issues

When you touch to switch on the HTML5 page, the **Web** component has been initialized, and the touch event is processed by the **Web** component. This process mainly occurs in areas ①, ②, ③, and ④ in the following figure.

**Figure 8**Area division in the DevTools lane graph 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/Ky_rXDV4Td6FypWmvkIDZw/en-us_image_0000002795404808.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D8AC5BB03DD85E2C61B4C1AB8D44224F3FA1083689BCA89D1E2BB30669B8628)

The following process is executed after a touch:

1. The web navigation waits for the first non-blank frame to be rendered on the home page.
2. The main resource of the main page is downloaded, parsed, and rendered. Then, the sub-resources are downloaded, parsed, and rendered alternately.
3. If the main resource is rendered and is not a blank frame, the navigation animation is invoked and the page responds.
4. If the main resource is rendered and is a blank frame, the web page discards the frame. The first non-blank frame rendered by the subsequent sub-resources invokes the navigation animation and the page responds.

The response is slow due to the following reasons:

1. The structure of the main resource rendering component is complex and time-consuming.
2. The main resource is empty, the sub-resources are dynamically loaded, and therefore the first frame display is delayed.

This following describes the component loading exception, network exception, animation exception, and blank area exception.

#### Analyzing Exceptions in the Component Loading Area

This matches area ② in the following figure. You can record the time consumed for loading the content.

**Figure 9**Area division in the DevTools lane graph 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/h6VYdj6aRb-a219o1aY9cg/en-us_image_0000002824004797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6253C5BE06CA511C718A5FC8ADF3A7629FF8A6F378356ECCBA05F72D6CC4075)

Exceptions:

1. The time consumption of an area is long, for example, about 290 ms in area ②, which can be optimized.
2. Multiple areas involve loading and rendering components, which might be dynamically loaded, thereby causing a long latency. In this case, you can observe a large number of myFun1 calls. Tap the lower left corner to go to the source code.

**Figure 10**Area division in the DevTools lane graph 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/0RCtiUBKQzmwWVuyCPer8A/en-us_image_0000002824004775.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=45E4A35D66C968BD7B14817B7342EC1BBB093B0BCC9968C1411DB5BEDCE4EAB7)

The following figure shows the time consumed by the source code.

**Figure 11**Time consumed by the source code

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/YhuPTTu7SU6kYjIk0o3tpA/en-us_image_0000002795564756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=78D999BA0F00CABB650EA3BC257127FD5CACD854DB32F7FA3421558D8CA5D9FA)

It can be seen that the source code shows the time consumed by a specific method. The **myFun1** method uses recursion, which greatly increases the CPU computing time and causes response latency. The recursive method **myFun1** is optimized to the loop method **myFun2**. The time complexity is reduced from O(2^n) to O(n), which significantly reduces the time consumption in this scenario. According to the test, the actual time consumed by **myFun2** is measured in microseconds, which cannot be collected by DevTools. You are advised to use other methods to collect and analyze the function time consumption.

#### Analyzing Exceptions in the Network Area

The high ratio of time consumed on a network usually occurs in the response phase. After a request on a network is complete, the JS or task execution thread is blocked. As a result, the overall time consumption increases significantly. For details, see area ② in the following figure.

**Figure 12**Area division in the DevTools lane graph 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/60MeOnB0R2KFx4h8YU30Pw/en-us_image_0000002795564750.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=C68FB4365D5C26A34635A044259B772132D5E62E343722F931BB6F9DE6F9C12F)

#### Analyzing Exceptions in the Animation Area

If there is a large difference between the trace start point and end point of the response time tested in area ④, an exception may occur in the animation area. Typically, the background color of the page in the animation is transparent, and the animation curve is slow and then fast. As a result, when the animation starts, the transparent background does not change visually.

**Figure 13**Area division in the DevTools lane graph 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/0MNK0DSWT9azAtAwbVkYcA/en-us_image_0000002823964811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=250D6F107135E4A6C3EB84A86B9E012BE8449F992689E498088E23E33D0C0E97)

#### Analyzing Exceptions in the Blank Area

This matches area ⑤ in the following figure.

**Figure 14**Area division in the DevTools lane graph 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/XXE3bwysSmSuBB_1qjFcww/en-us_image_0000002824004781.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=717A30BAFE79164C5159A6558CB98DB7A64955C3063A11EF9879E21E72EC0898)

Exceptions:

1. The network request takes a long time. As a result, page elements cannot be rendered and displayed in a timely manner.
2. After the timer waits, the timer-related function execution can be found in the blank area.

If the timer delay function **await delayFun(500)** exists in the code, remove the redundant latency function for optimization.

After the optimization measures are taken as mentioned in the preceding analysis, you can call DevTools again for analysis.

**Figure 15**Lane graph after optimization 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/cN7bwDsXR4ibpyYgV1fHXw/en-us_image_0000002795564746.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=52CE18096712F5B72D962020CA96F4E255B8B58B040F955A0874A95CE7EC845A)

The consumed time is significantly reduced and changes to the normal value.

#### Summary

By using the screen recording, trace tool, and DevTools through the preceding procedures, you can effectively locate and solve the touch response latency issues on the web page.

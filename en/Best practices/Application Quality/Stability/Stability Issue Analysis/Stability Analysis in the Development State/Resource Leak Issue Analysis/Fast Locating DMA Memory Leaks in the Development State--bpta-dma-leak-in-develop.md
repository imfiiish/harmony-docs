---
title: "Fast Locating DMA Memory Leaks in the Development State"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-dma-leak-in-develop
fileName: bpta-dma-leak-in-develop
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > Resource Leak Issue Analysis"
updated: "2026-11-23 13:53:53"
---
# Fast Locating DMA Memory Leaks in the Development State

#### Introduction

In HarmonyOS, DMA memory refers to the RAM memory allocated by the DMA driver and shared among multiple processes and hardware devices. (Note that DMA memory and ION memory are the same concept.) In HarmonyOS, applications typically use DMA memory indirectly through the ArkUI, graphics, and media APIs provided by the system. For example, the **XComponent**, **Image**, and **Web** components in ArkUI, the ImageNative and NativeBuffer components related to graphics, the AvCodec for encoding and decoding, and the PixelMap API for images. When the DMA memory occupied by an application exceeds the threshold, a DMA memory leak occurs in the application.

This document describes common DMA memory leak scenarios and DMA memory leak analysis cases to help you quickly locate DMA memory leak issues in your apps.

#### Common Leak Scenarios

Applications typically use DMA memory indirectly through the ArkUI, graphics, and media APIs provided by the system. Common scenarios include:

- Memory leak caused by Image component leakage or excessive cache
  The Image component in the application does not correctly release the DMA memory, causing DMA memory leaks. As a result, the system image service becomes abnormal or the application crashes.
- Memory leak caused by ArkWeb component leakage
  The ArkWeb component in the application does not correctly manage the lifecycle or cache policy of the ArkWeb component, causing DMA memory leaks. As a result, the system becomes abnormal or the application crashes.
- Memory leak caused by failure to release the memory allocated by the NDK API of Surface
  In the application, the DMA memory allocated by the NDK API of Surface is not released, causing DMA memory leaks. As a result, the system becomes abnormal or the application crashes.
- Memory leak caused by XComponent component leakage or excessive cache
  The **XComponent** component in the application does not correctly release the DMA memory, or the component cache increases infinitely, causing DMA memory leaks. As a result, the system becomes abnormal or the app crashes.
- Memory leak caused by improper use of the video software/hardware codec APIs
  The video software/hardware codec APIs in the application are not used properly. As a result, the DMA memory allocated during video decoding/encoding is not released, causing DMA memory leaks. As a result, the system becomes abnormal or the app crashes.

#### Criterion-based Troubleshooting Process

1. Reproduction and log obtaining: Use the Allocation template of DevEco Profiler to enable the statistics mode and record the memory leak scenario. Repeat the suspected memory leak scenario for three to five times to reproduce the problem.

2. Identifying the leak point: Click the **VM:ION** sublane in **All Anonymous VM**. On the **Call Tree** tab page in the lower part, select **Created&Existing** to view the call stacks with high memory usage.

3. Analyzing the call stack: Search for the symbol names that have high memory usage and are closely related to the service code in the call stack information. These symbol names are highlighted in the category. Analyze the related code based on the call stack (double-click to jump to the source code) and locate the cause of the memory not being released.

4. Code review: Based on the call stack, review the memory holding logic in the related code and locate the root cause of the leak.

- If no exception is found in the service logic: View the DMA memory information in the process and analyze the information.
- If the service logic is abnormal: Modify the related code.

5. Rectification and verification: After the code is modified, repeat step 1 to ensure that the memory curve is stable.

The following figure shows the overall criterion-based troubleshooting process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/Vx0cXhIiQ9aAMxJtaPIC1w/en-us_image_0000002795404004.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BD69C3D2EA4469F531DE82D5012E7C4C819E8485751FC462581CCCACA50592C)

#### DMA Memory Leak Analysis Case

#### Case Background

**Symptom**: In this case, the problem scenario is reproduced through repeated operations. It is found that the app graph memory usage keeps increasing in a stepwise manner.

**Preliminary judgment**: Use the Allocation profiling mode to record the memory usage increase process and observe the graph curve in the memory lane. The curve shows a typical stepwise increase, indicating that DMA memory leakage occurs.

- Graph sublane: DMA memory used by the app.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/K9YYjWjqTOyYWzmKVzHHKg/en-us_image_0000002795404002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E36209F7BF2096845DC2C7D9E8B52BA6C55206EE94BFB3C1EA375313453B13A)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/Z5kfwvZ2QQm5jtockSESBQ/en-us_image_0000002795563950.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE8365D99168DA8B8D060A2361ED9B927CE96B56AE47F6901CE965C507A601FD)

#### Analysis Process

1. **Record leak scenarios using Allocation.**
  1. Use the Allocation template of DevEco Studio Profiler to analyze the information about heap memory allocation and release, as well as call stacks. The information includes deallocated memory and memory that has not been deallocated. The procedure is as follows: Start the app process, select the **Profiler** tool, select the device and app process, select the Allocation template, create a session, and configure recording options.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/P6Hk5077TQSQBPPrTWuFhQ/en-us_image_0000002795404010.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=C68C68705FA07BE2492ACE098BF84203B6E39E061B1CB0CDFD7B3FC31E43BDED)
  2. Enable the statistics mode and turn on the JS stack recording and asynchronous stack recording switches. The allocation frequency of DMA memory is lower than that of NativeHeap Malloc. Therefore, you can disable Malloc collection to reduce the impact on DMA memory analysis.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/esycl6VQRsCJUhxKBIYZ3w/en-us_image_0000002823963989.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E221B90555C3A0B2EE69CB30BD1DF173CED0200B52D65EB33B9C99D959E5942)
  3. Click the button to start recording and reproduce the problem scenario.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/B2qG9fvrSIWV_LBLnujeHg/en-us_image_0000002824003981.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=32D6BEC8FF8837D6162B4600C09858FE056400A67EFC78881A11A7DFB75DA472)
2. **View the DMA memory call stack.**
  1. Select the **VM:ION** sublane in **All Anonymous VM**.
  - **VM:ION** sublane: displays DMA memory allocation data.
  2. On the **Statistics** tab page in the details area, select **Created & Existing**.
  - All Allocations: indicates all memory allocation information within the selected time range.
  - Created & Existing: indicates the memory data that is allocated after the start point of the selected range and is not released before the end point of the selected range. This option is selected by default.
  - Created & Released: indicates the memory that is allocated after the start of the selected range and released before the end of the selected range.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/AZkVbyX0TfKV6xlvQ1GfGA/en-us_image_0000002823963995.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B4383BD5A65769ECA8A5E72F3A54E37CE50FE96E3BCB27B94B4560866ADAD40)
  3. Switch to the **Call Trees** tab page. This tab page displays detailed information about the memory allocation stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/e8kmXPUASEuyjXPyFiTOxQ/en-us_image_0000002823963993.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=1545CBD7A97B6BB37B4B90408352873EA24FF0DE605E477A0A138BE4CC669430)
3. **Analyze the DMA memory call stack**
  Search for the symbol names that have high memory usage and are closely related to the service code in the memory allocation stack information. These symbol names are highlighted in the category. Analyze the related code based on the call stack (double-click to jump to the source code) and locate the cause of the memory not being released. It can be seen that the PixelMap is cached in the service code, but the **release()** method is not called to deallocate memory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/rQe_zdjFSdKnJud31Dxx9w/en-us_image_0000002795563952.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=D93090421250C3B5B6D364C6228EC53E4F34DF1A867F58E8709183D50EAEA3E8)

#### Optimization and Rectification

1. The code is modified to add the release() method of image.PixelMap to deallocate memory.
2. Run the app again and use Allocation to record the memory allocation stack.
3. Repeat steps 3 to 5 to reproduce the memory leak scenario.
4. Verification result:
  - Each time the page exits, the memory curve falls back to the baseline.
  - The memory leak issue has been resolved.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/jLevo2kbQuCkzLuax3sYmw/en-us_image_0000002795404008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=84AA2191F41782F0008A06E69F535217EDEF07E044BF718C7FA0810484587A0E)

#### Appendix: Viewing DMA Memory Information in a Process

1. Search for the process PID. Start the app process and select the device and app process in the Profiler tool to view the process PID.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/QEQc1sgESsOk9AJdth7q2A/en-us_image_0000002824003975.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0839E3E5708C234214D19077BE3D4B964CD48674EB14BDC870F3D82418257AC)

2. After obtaining the PID, run the **hdc shell** command in the terminal, and then run the **hidumper --mem pid --show-dmabuf** command ([Querying Process Memory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper#querying-process-memory)) to compare the DMA memory data before and after the DMA leak occurs. Check related components based on buf_name and leak_type.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/jAD2SFJLQFCpxZXruQsKIA/en-us_image_0000002795403998.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFB0FFA8850DC75BF2C2512E46A59001EEFBB8A6664C91F2CE7C0D2BA055E270)

Obtains the detailed DMA memory information of a specified PID. You can locate the suspicious component that causes the leak based on the buf_name and leak_type columns in the DMA memory information.

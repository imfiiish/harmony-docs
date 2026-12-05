---
title: "Fast Locating ArkTS Memory Leaks in the Development State"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkts-leak-in-develop
fileName: bpta-arkts-leak-in-develop
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > Resource Leak Issue Analysis"
updated: "2026-11-23 13:53:46"
---
# Fast Locating ArkTS Memory Leaks in the Development State

#### Introduction

In ArkTS, you do not need to manually manage memory. However, if there are improper references in the code, the memory cannot be correctly reclaimed, causing memory leaks. This document describes common memory leak scenarios and ArkTS memory leak analysis cases to help you quickly locate memory leak issues in your apps.

#### Root Causes of ArkTS Memory Leaks

ArkTS uses high performance partial garbage collection ([HPP GC](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/gc-introduction#hpp-gc)) during running to divide objects into young and old generations based on their lifecycles. The mark-and-sweep algorithm is used to reclaim memory. All reachable objects are marked as alive, and unreachable objects are reclaimed. GC traverses from the root node each time. Therefore, the root node is called [GC root](#table17319174010236). The following figure shows the snapshot of the tree.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/ODA11b8qTSmArhJmHkjIRQ/en-us_image_0000002795566006.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4E408E735D04AC01F45FE575429AAD95DD9567A602D219B64F46E4EF7D3A182)

The core of understanding the GC mechanism lies in grasping a fundamental principle: GC only reclaims objects that are unreachable from the GC root. In other words, as long as an object is still on the path of the reference tree, even if it has been forgotten by the program logic and is no longer needed, GC cannot reclaim it. The essence of a memory leak is not GC failure, but the fact that developers leave reference chains that should not be left. Therefore, the key to locating a memory leak is to find the reference path that starts from the GC root and keeps unnecessary objects alive, and then cut it off at the appropriate position.

#### Common Leak Scenarios

#### Memory Leak Occurs When a JS Object Is Held by VMRoot

Common sources of [VMRoot](#table17319174010236) references include:

- Exported module object: The export object is held by the underlying SourceTextModule system object, and the module itself is not unloaded within the app lifecycle.
- Global object attribute: For an object mounted through globalThis.xxx =..., globalThis is the root object throughout the app.
- Built-in prototype chain extension: Modifying the prototypes of built-in objects such as Array.prototype and Object.prototype leads to unexpected global ownership.

Once a service object is mounted to the root node, the object is still strongly referenced by VMRoot even if the page is destroyed or the component is uninstalled. As a result, the object cannot be reclaimed by GC.

#### Memory Leak Occurs When a JS Object Is Referenced by a Local Handle or Global Handle

In HarmonyOS JS-Native interaction, a JS object can be accessed or held by NAPI native code. To reference these JS objects, native code uses two main handle types: **napi_value** and **napi_ref**. **napi_ref** is a reference-counted handle used to maintain a reference to a JS object, preventing it from being reclaimed by the garbage collector while the native code holds a reference to it.

- Local handle (napi_value): a reference created during native code execution that has a limited scope. When the native code execution environment changes, these local handles are usually automatically deleted. Local handles are managed by handle scopes. In most scenarios (such as synchronous calls and asynchronous calls using the NAPI framework), the system automatically adds a handle scope for each created local handle. However, in some scenarios (such as asynchronous calls using libuv), the system does not automatically add a handle scope. In these cases, the app needs to add a handle scope itself. Otherwise, the JS object cannot be reclaimed.
- Global handle (napi_ref): a reference that spans the entire app lifecycle. Once created, it retains a reference to the JS object unless explicitly deleted. It is typically used for JS objects that need to be accessed across modules, contexts, or even JS threads. Due to its persistence, it can easily become the root cause of JS object leaks if not handled carefully.

When native code holds a JS object (either as a local or global handle), it actually establishes a strong reference relationship. In the GC mechanism of the JS engine, if all reachable references (including internal references in JS code and the DOM tree) of a JS object are deleted, the object can be reclaimed. However, if there is a native handle pointing to it, this handle forms a blocking root, making the JS object "reachable" from the perspective of the garbage collector while the native code holds the handle. This prevents the JS object from being reclaimed, which may lead to memory leaks.

#### Memory Leak Occurs When a JS Object Is Held by FrameRoot

In normal cases, after a function is executed and the stack is popped, the stack frame is destroyed, these temporary references automatically become invalid, and the memory is released.

However, if the function is not popped from the stack for a long time, the objects referenced by the local variables/parameters will continue to be anchored by [FrameRoot](#table17319174010236). Even if the service logic no longer needs them, the GC cannot reclaim them. Common causes of stack frame retention include:

- An infinite loop or infinite recursion occurs, and the function never returns.
- A long-running synchronous blocking operation (such as synchronous network request or synchronous read/write of large files) is started within the function.
- A closure is created within the function and is held externally for a long time, and the closure captures variables in the function's stack frame (causing the entire stack frame to be unable to be released).
- A generator or async/await is used but not correctly consumed, causing the coroutine to be suspended and the stack frame to be retained.

#### Criterion-based Troubleshooting Process

1. Reproduction and observation: Use Realtime Monitor (Memory lane) of DevEco Profiler to repeatedly enter and exit the target page and observe whether the memory curve increases in a stepwise manner.
2. Identifying the leak point: Collect a heap snapshot before and after the operation. Use the snapshot comparison function to follow the number of new objects and shallow size to identify the leak point.
3. Viewing the object reference chain: Find the abnormally alive object (for example, a Component instance that should have been destroyed) in the object reference chain of the snapshot, and analyze the reference chain using Shortest Paths.
4. Whether the object is held by VMRoot: If the top of the reference chain is VMRoot/SourceTextModule, the singleton or global variable exported by the module is not deleted.
5. Whether the object is held by a local/global handle: If the value of Distance of the leaked object is 1, the object is most likely held by the native side and not released. There are two scenarios:
  - Local handle: napi_value is not used with napi_open_handle_scope or is not used in pairs (that is, napi_open_handle_scope is used but napi_close_handle_scope is not used to release the handle).
  - Global handle: napi_ref is not released by calling napi_delete_reference or is not used in pairs (that is, napi_create_reference is used but napi_delete_reference is not used to release the handle). In these two cases, analysis cannot be performed based on the reference chain. You need to use the Allocation template and enable the local handle and global handle recording options for further analysis.
6. Whether the object is held by FrameRoot: If the object is not held by VMRoot or a local handle/global handle, the function is not popped from the stack or the closure capture object is held by external systems.
7. Code review: Locate the holding relationship in the code based on the key nodes (such as EventHub, Timer, global variable, napi_ref, and closure context) in the reference chain.
8. Fixing and verification: After modifying the code, repeat steps 1 and 2 to ensure that the memory curve becomes stable.

The following figure shows the overall criterion-based troubleshooting process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/p5-tkw-8R1mwoSk2J9UGSQ/en-us_image_0000002824006033.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=1385A4B5489DAA436EB0D3DB7BA2A8BD6AFB626487423B9D384A2D036A85AD4C)

#### ArkTS Memory Leak Analysis Case

#### Case Background

**Symptom**: In this case, the repeated entry and exit operations from the home page to the message page are reproduced. It is found that the app memory usage keeps increasing in a stepwise manner. After the operations are repeated for 10 times, the app freezes significantly.

**Preliminary judgment**: Typical "memory growth in a stepwise manner" is observed, which is highly suspected to be a memory leak.

#### Analysis Process

1. **Confirm the leak for the Memory lane.**
  1. Open DevEco Studio, connect to a real device, and click Realtime Monitor in Profiler. (You can also use the Memory recording of the snapshot template for observation. The following uses Realtime Monitor for observation.)
  2. Start the app and select the device and app process.
  3. Click the recording button and repeat the following operations on the device: Go to the message page → Stay for 2 seconds → Return to the home page. Repeat the operations for multiple times.
  4. Observe the memory curve:
    - Expected result: Each time the app exits, the memory usage falls back to the baseline, and the overall curve is sawtooth-shaped.
    - Actual result: The curve increases in a stepwise manner. After multiple operations, the memory usage increases to 314.1 MB and does not fall back significantly, indicating a memory leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/Zo9RTBsSQzi0Xl47qPbgFg/en-us_image_0000002795406064.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=37D4577724621904E88ED83CB265FC84A409F3F43A704285D10D022EF8882A71)
2. **Compare heap snapshots to locate abnormal objects.**
  Switch to the **Snapshot** template in Profiler. For details, see [Basic Operations with Memory Snapshot Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-snapshot-basic-operations): Click **Profiler** → Select the device and app process → Click the **Snapshot** template → Create a session → Start recording.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/Jcgy35d9RI6lUGzK_WcLfQ/en-us_image_0000002795406062.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B93B0A473EE229911A02D2A4BD9FD3FE383DEC23B6519603ED61CD541A012169)
  Take snapshot 1: Before entering the message page for the first time, click **Take Heap Snapshot**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/RK1jN3PWTISHycigFTAjHw/en-us_image_0000002823966035.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD10B61509A84485BB2A2461A2F58CC4FEF7BCED8DBE55454BC59A54F3660A34)
  Take snapshot 2: After entering and exiting the message page for seven times, return to the home page, click **Take Heap Snapshot**, take the second snapshot, and stop recording.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/CGxLopJTR06_9gPO8wFOHw/en-us_image_0000002795565998.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B13FA863139559DE21261E1E2382BFD6C024CA94F54D58D143271B0F8EB4554)
  In the snapshot comparison view, click **CompareTo Snapshot1**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/IIgdT_ojQ-yDm3BL32q3DQ/en-us_image_0000002823966043.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACCF0D0BD0A3F0A30EC4BC9911DFC6F0D3A6794A25A8DEE473CB46CD1CDAF502)
  View the new destruction of objects. Preferentially follow:
  Integer times of the number of operations or integer times of the number of operations plus 1 (the exported object also has a reference chain).
  Service object, that is, the structure of the constructor is *package name/module name/file path#leak object*.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/OA5TPdfDRPeTU4sBliZWXA/en-us_image_0000002823966039.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3507EA8F058E63CE99662B0C3F6828AD6227124C499A24CCC3B0943DB68C94F)
  Key findings:
  - In the comparison result, the number of Test object instances increases from 0 to 8, indicating that Test object instances are leaked.
  - In normal cases, after the page is exited, the component instance should be reclaimed, and only one Test object (held by export) should exist in snapshot 2.
3. **Trace the reference chain.**
  In the snapshot comparison view, expand and select a **Test** object instance. Preferentially select an instance with a larger value of **Distance**. In this example, select the instance whose value of **Distance** is **6**. Then, open the details panel on the right.
  Note: Select an object instance with a larger value of **Distance** because these instances are frequently created and not released in a timely manner. This indicates a potential memory leak issue, which requires further investigation to identify the specific source of the leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/KrpfDXrTRAKRpBUI9Mny9A/en-us_image_0000002795406058.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=4438C9C55D509AFDFC6FF2D1E2481F1C9D7351C99E8B993909762B98D5452857)
  Click **Shortest Paths** to obtain the shortest reference chain of the following **Test** object instance.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/8fibldxhQOSkgjCwwAi0Hw/en-us_image_0000002823966033.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE27C545744CFFE8D4A2B2262F38E4C6246A41C37CF0502E79549A261C6A5AF9)
4. **Analyze the leak caused by VMRoot holding.**
  1. According to the shortest reference chain of the **Test** object instance obtained in step 3, the GC root of the reference chain is **SourceTextModule**, which is held by the object exported by the **export** module. This is a [VMRoot](#table17319174010236) leak scenario.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/QeRnW4vlSrmJKmWlIjLnfQ/en-us_image_0000002795406054.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=485ED5B43B09440C08FCEEFAC9C315EC01C005F900807962FC76FAF9A8CD1E52)
  2. Check the reference chain from the GC root upwards to find the first service object. The **cache** attribute of the **CacheTest** object in the **CacheTest.ts** file holds the **Test** object, which is not released. Click the redirection icon to open the detailed panel of the **CacheTest** object instance.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/h0DqHCMBSWCrl7xKq9egKA/en-us_image_0000002795566004.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BEEB1FF6C60C539AC186FE9BB15D22250B6130329FFE6CE16527FBDF46254EC)
  3. On the **CacheTest** object instance panel, click the redirection button next to the object name to go to the corresponding code line.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/pCtRya99Qa2EYGl1satkLg/en-us_image_0000002823966037.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=14D7A5EF4263B78D2ED85F7D018998AD5C823F277A9D53C7F495DA49E0183F6D)
  4. After the redirection, it is found that the **CacheTest** object has a static attribute **cache**, which stores the **Test** object.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/M-k3QQd1Qoe5jFqBzYkG6A/en-us_image_0000002823966041.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1DC361AF9FA8BA40D49BE5BEAE4FC58FE5CE3480CE118B5B66F698AB580E184)
  5. According to the service code analysis, when the **MessageCenterPage** component is created, a **Test** object is saved to **CacheTest**. However, when the component is destroyed, the cache is not cleared, causing a memory leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/TINa4XNaRHKzn_XhRW-LHw/en-us_image_0000002824006035.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CF92C83E5CDAF69D8C3395274768222A37D5794C429629F491F9D2AA7349530)
  6. Modify the code to clear the cache when the page is destroyed. After the modification, reproduce the problem for **seven times** and take snapshots for verification. The number of created **Test** objects is normal. However, it is found that the number of **Proxy** objects is abnormal. 70 **Proxy** objects are created but not destroyed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/ANuITPRGRRa4twghois4fQ/en-us_image_0000002795406060.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=03812013539D6AFC4704E7F56A7B418441403243F2265F0400C47EF68FC477EB)
  7. Find the shortest reference chain by referring to "Step 3: Trace the reference chain". It is found that the value of **Distance** of the **Proxy** object is **1**. This indicates that the object directly held by the GC root is directly held by the native side without being released. That is, the JS object is referenced by a local handle or global handle, causing a memory leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/z6dAMDLrSk2FRvK3oXsaGA/en-us_image_0000002795565996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA45EC1F9C025B07D75B3AF4CB0C89D842A545BF9C13AF599CFC7882FE165E57)
  8. Based on the references whose value of **Distance** of the **Proxy** object is **1**, it is confirmed that the memory leak is caused by the JS object being referenced by a global handle.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/7tiqMhKqQO27jPz1uPK4-Q/en-us_image_0000002824006039.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CF0FD22F0CDF85515778028653750A2051E6BD232BC9F725A653A96C3ECEAD8)
5. Analyze the leak caused by local handle/global handle holding.
  Based on the analysis in step 4, the **Proxy** object instance may be referenced by a [local handle](#table17319174010236)/[global Handle](#table17319174010236), causing a memory leak. You can perform the following steps to further analyze and locate the problem:
  **1. Configure the Allocation recording template and capture data.**
  - Open DevEco Studio: Ensure that your project has been loaded and the target device or emulator has been connected.
  - Access the Profiler module: On the menu bar at the bottom of the main window, find and click the Profiler tab.
  - Select an app process: Run the app and select the target device and app process in area 2.
  - Create an Allocation recording template: Click Allocation and then click Create Session.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/CTtOSsXHTvWpIp-fn6JhJQ/en-us_image_0000002795566002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=20568669FCBB002B8B597DC8989E202E285DB3AD50687B134E84E450DE5EB3FD)
  - Configure recording parameters.
    - Configure the mode: Select the details mode (that is, disable Statistics Mode). Currently, only the details mode supports correlation analysis between ArkTS and native.
    - Configure the switch: Select Local Handle and Global Handle. This is a key configuration. This enables Allocation to specifically capture memory allocation events related to JS-NAPI handles. If the underlying image does not support this function, a message is displayed indicating that the current image version is not supported and you need to upgrade the image.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/te7ZKQPkToaoLXPTFEtrSg/en-us_image_0000002795406066.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=14B15DFD13F9A1146452EEF88710B0CB08223B194587956FE309F8D6FFF5E52A)
    - Configure the lane range: Select ArkTS Snapshot. This enables Allocation to automatically capture a snapshot at the end of the recording for correlation analysis.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/jOM5ABIVQt-gH-pRspL5zA/en-us_image_0000002824006031.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BD9D5AB763492DCE1394C03311CCC3CDD0FAFEE76C5B7F4A3CDEABCAF9FD934)
  - Start recording: After you select the Local Handle option, if this is the first time you record local handle data within the app lifecycle, a dialog box is displayed, prompting you to restart the app to record the corresponding information. In this case, click OK to allow the restart.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/tslibJuCT4KfCkIYSHD0SQ/en-us_image_0000002795566010.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=C97E065C77F8B09C851EC95BC95672AD2DB68EA57B0AEEC86121B5D9C54BCE54)
  - Run the app: Run the target app and perform the suspected memory leak operations for a period of time to increase memory pressure and capture more data.
  - Stop recording: This automatically triggers the capture of a snapshot for correlation analysis. Click the snapshot to find the suspected leaked Proxy object.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/V-t2xyqaQ0uJgN2ijBce_A/en-us_image_0000002795406056.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC8F60872F58ABE93F216741CD0CE295CD3CC96ED9ECCCCF2EFC8CF7F5C5DB2E)
  **2. Configure the Allocation recording template and capture data.**
  - Locate the suspected ArkTS object: Select a suspected leaked ArkTS object instance (or object type) and view the extension tab page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/2CsYBz7nQMyTlZ_6LqkTIw/en-us_image_0000002824006043.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DDC4D03BAC728DDC51DEDB401608ADA62FE6EDEFB1D188038ABE7384839CB40)
  - View Native List: If the value of Distance of an ArkTS object is 1, you can view all native handle references associated with the JS object on the Native List tab page of the extension tab page to determine whether the JS object is referenced by a local handle or a global handle.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/gZNWhgPUScyA1LsqCzK5Mw/en-us_image_0000002824006041.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=61D2F3C543347150AB43573D216790CBEE615420379D13D69FD0A9ACCF5B29D0)
  - Key information:
    1. Handle type: The symbol ArkGlobalHandle or ArkLocalHandle at the bottom of the call stack is used to determine the leak type.
    2. Call stack: The call stack can be used to locate the place where napi_ref is created in the native code (which may be the ArkUI framework code or your own code) of the app.
    3. Note:
      - If the JS object node is not an object referenced by a local handle or global handle, the message "No Detail" is displayed.
      - If the JS object is actually an object referenced by a local handle or global handle, but the corresponding native memory allocation event has already allocated memory before this recording, the recording result cannot display the corresponding memory allocation call stack. In this case, you need to perform the recording again. During the recording, adjust the service logic execution scope to an earlier time.
  **3. Analyze the memory allocation call stack.**
  - Check the call stack on the Native List tab page and find the corresponding service code.
  - Key check points:
    1. Check whether the corresponding handle release API, such as napi_delete_reference, is called at the appropriate time.
    2. Review the reasonableness of the ArkTS object referenced by the native code, and identify whether the reference lifecycle is too long and whether it should be released when a certain condition is met.
    3. For napi_ref, the reference count is critical. Ensure that napi_delete_reference is correctly called when the reference is no longer needed. Note that the reference count may unexpectedly increase or decrease due to creation or deletion operations in other code paths.
    4. Check whether the handle scope is correctly added in scenarios such as libuv asynchronous calls.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/7BpG8s8FQPmLJwjlu3N0Qg/en-us_image_0000002823966045.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=531EC5A310CC5039E4BA9A7280C7A33AE4C84E99B36EB34FFCB4C38F66A958B6)

#### Optimization and Rectification

1. Run the app again and use the Memory Lane to monitor it.
2. Repeat the operations of entering and exiting the message center page for multiple times.
3. Verification result:
  - The memory curve restores to a sawtooth shape, and falls back to the baseline each time the app exits.
  - Capture snapshots again for comparison. After multiple operations, the number of service object instances does not increase significantly.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/Cub2PEAiSc6Hihl0uhtI-A/en-us_image_0000002795566000.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=580608FD8177CA4E67C3DCF107B2CC1AEE33C90ECC55920906F00FC8E395D0AD)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/bDBJvaU6SVGSrIWuDOP8bA/en-us_image_0000002795566008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC1F4E63CA5528C4180F714A5022E38131F297DD45E1D06F5383474A03C01717)

#### Terms

| Term | Description |
| --- | --- |
| **GC Root** | Garbage collection root (GC root) is the starting point for the garbage collector to perform reachability analysis. Node objects that can be accessed from the GC root are "alive" and will not be reclaimed. Otherwise, they will be reclaimed. |
| **Reference chain** | In ArkTS, a reference chain is a path that starts from a GC root (such as VMRoot or FrameRoot), passes through a series of object references, and finally reaches the target object. If this path exists, the object is "alive" and will not be reclaimed by GC. If no reference chain to the object can be found from any GC root, the object is "unreachable" and will be marked as a garbage object and reclaimed. |
| **VMRoot** | VMRoot is a root reference set at the ArkTS virtual machine (VM) level and represents the starting point for GC traversal. |
| **FrameRoot** | FrameRoot is the root node of the function call stack frame during GC traversal. When a function is called, its local variables and input parameter objects are referenced by the current stack frame, becoming the "reachable" starting point for GC. |
| **Local Handle** | A local handle is a short-term reference used to hold an object within a local scope (such as a function call stack) to prevent the object from being garbage collected. When the scope ends, these handles are automatically released. |
| **Global Handle** | A global handle, such as **napi_ref**, is used to hold an object reference for an extended period, ensuring that the object is not reclaimed by the garbage collection mechanism during its lifetime. When using such handles, developers need to manually manage their lifecycle, including creation and destruction, to avoid potential memory leaks. |

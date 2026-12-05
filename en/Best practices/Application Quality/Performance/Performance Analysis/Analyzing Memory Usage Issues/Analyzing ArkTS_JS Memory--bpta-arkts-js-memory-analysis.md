---
title: "Analyzing ArkTS/JS Memory"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkts-js-memory-analysis
fileName: bpta-arkts-js-memory-analysis
lang: en
section: "Best practices > Application Quality > Performance  > Performance Analysis > Analyzing Memory Usage Issues"
updated: "2026-11-23 13:53:03"
---
# Analyzing ArkTS/JS Memory

#### ArkTS/JS Memory Layout

#### App Memory Layout

Local objects are isolated between threads in a multi-thread environment. Each thread has its own thread VM memory heap, while the shared heap is shared by all threads. To improve memory management efficiency, the thread VM memory heap and shared heap are divided into different memory spaces (Space), as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/awOALMC2Rm6mEG5OJJhe4w/en-us_image_0000002795565540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C305CCB16CC2DA403E376C83FB526F1E6D73C4888D9B1CE39D076452DFF2990)

| Space Name | Description |
| --- | --- |
| SemiSpace | Stores most newly created objects, which will be promoted to OldSpace if they still survive after two garbage collections (GCs). |
| OldSpace | Stores objects with a long lifecycle, for example, objects promoted after two GCs. |
| NonMovableSpace | Mainly stores internal VM objects such as **hclass** and **constpool**, which are not moved during GC. |
| HugeSpace | Stores objects bigger than 256 KB x 2/3, for example, long **string** and **array**. |
| ReadOnlySpace | Stores objects that permanently survive and do not change the reference relationship and those that are not marked during GC, for example, **hclass** of globalConst. |
| AppSpawnSpace | Stores objects that are preloaded when appspawn is started. |
| HugeMachineCodeSpace | Stores just-in-time (JIT) bytecode, which is used only by JIT. |
| MachineCodeSpace | Stores executable machine codes. |

#### ArkTS Memory Management and GC Timing

The Ark VM uses the mark-and-sweep algorithm to reclaim memory and maintains a tree to manage memory. The root node of the tree is called GC Root (that is, the node whose distance is 1 in the snapshot). An ArkTS object is considered alive as long as it is mounted to this tree. A common misconception in memory management is that objects attached to a GC Root needs to be reclaimed. Actually, the root node is called GC Root because the garbage collector based on the mark-and-sweep algorithm starts traversing from the GC Root in the marking phase. All objects that are reachable to the GC Root are marked as alive. In the clearing phase, the garbage collector scans all objects in the memory. If an object is not marked as alive in the marking phase, the object is considered reclaimable. And then, the garbage collector releases the memory space occupied by these unmarked objects. Each GC starts from the root node. Therefore, the root node is called GC Root. Figure 1 shows the snapshot of the tree.

**Figure 1****Snapshot of the reachability tree**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/nxJnvEdtQEOjnzyPuCxbjA/en-us_image_0000002795565544.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=559A1559B81EC197A4347D6F1A26C7FD3E0B739B2B71A7609D76567FD3C28DDE)

In ArkTS, objects are referenced by and reference each other. The arrows in Figure 1 point to the referenced objects. All live objects are directly or indirectly referenced by GC Root. The path from GC Root to the referenced object forms the reference chain of the object. Therefore, the key to analyzing memory usage is to break the reference chain of the object at an appropriate position based on the service, so that the garbage collector can reclaim the memory nodes that are not mounted to the tree.

#### Obtaining Logs

The Profiler Snapshot template of DevEco Studio supports heap memory snapshot collection and comparison, and triggers GC before each snapshot collection. For details, see [Basic Operations with Memory Snapshot Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-snapshot-basic-operations).

#### Analysis

Memory usage issues occur after an app has performed a series of operations, while a heap memory snapshot captures the memory status at only one moment. Therefore, analyzing the memory usage based on a single memory snapshot is not intuitive, but the snapshot can still be used to analyze issues such as out of memory (OOM). You can compare two heap memory snapshots taken before and after an operation to identify the root cause of memory usage, determine whether new objects should be reclaimed, and find a proper breakpoint based on the object reference chain to solve the problem. Generally, the proper position found and used to disconnect the reference chain is the root cause of memory usage.

Avoid implementing singletons because they occupy a large block of memory. If the app service creates a singleton, the singleton will be used in the subsequent operations and will not be released, which affects the analysis of memory usage. Therefore, during analysis, you are advised to perform operations that need to use memory and then record the first heap memory snapshot.

A reasonable number of problem reproductions helps locate the problem. If the problem is reproduced only once, the cause of memory usage may not be significantly analyzed. You are advised to perform the operations five, seven, or eleven times. An even number of operations may cause interference, and the memory may not be released. For example, after five operations, if two snapshots show that many objects have been created five times but are not released, you can perform seven operations for further confirmation. If there are objects that have been created seven times but are still not released, it can be confirmed that the objects continuously occupy the memory.

**Figure 2**Recording a snapshot template in DevEco Studio

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/icumwZzyQeaNsG_8C9pdag/en-us_image_0000002824005577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=1530CD02EAD6E0AB46D66DCE629DC47BD074FC575A3175E1168EEB4B2FF1C1D6)

The procedure for analyzing the memory usage is as follows:

1. Start the app, enable Profiler in DevEco Studio, select the app process, initiate a snapshot session, and start recording.
2. Take a memory snapshot before performing operations on the app.
3. Perform operations on the app for multiple times (preferably seven or eleven times), return to the initial page, and take another memory snapshot.
  **Figure 3**Capturing objects in specific scenarios during snapshot comparison 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/bpJeQ_n9SzCJ3ZyJYmHazg/en-us_image_0000002823965587.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9238295864671631ECD8954F181A6D64024E1277F7F8F76020CD2F35C3B8F06)
4. Compare the two snapshots to find the objects that should be reclaimed but are not reclaimed. If there are multiple objects that exist in the comparison view, repeat step 3 for several times and compare the objects with those before the operation. In this way, you can check whether the number of objects equals to the number of operations and further narrow down the scope of objects that occupy the memory.
5. Analyze the reference chain, find the root cause object that occupies memory by decreasing the distance by 1, and disconnect the reference chain.
6. Repeat steps 1 to 5 for verification.

Figure 4 shows the recorded snapshot. The reference of an object is a reference chain. You are advised to read [ArkTS Memory Leak Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkts-memory-leak-analysis), which describes types of snapshots and helps subsequent analysis.

**Figure 4****Snapshot comparison overview** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/Urtveuw7SHOAzS-GCGQ1GA/en-us_image_0000002795565542.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=2314943D4717BB133BCED281FCCE51A63DBE9E15B452B54DE47D9F5EBF330B87)

When analyzing the reference chain, you should follow the principle of decreasing the distance by 1 to find the upper-level reference node. If there is only one reference chain, expand the reference chain level by level to find the node whose distance from the root node is 1, and determine the unique reference chain. If the reference chain is complex, the current node is referenced by nodes A, B, C, and D. After references of the current node are expanded, the four nodes are displayed. You can first handle the link with the shortest distance and find the upper-layer reference node by decreasing the distance by 1. Only in this way can you find a complete link. Otherwise, circular reference may occur, resulting in useless work.

During the search for the upper-layer reference node, if the object is declared or passed in the app code, the number of code lines in the compiled TS file is marked. In this case, you can check the code to determine whether the object is the root cause of memory consumption or merely a pass-through point.

#### Analysis Procedure

#### Analyzing Memory Usage of Snapshots in the Develop State

After obtaining the snapshot comparison data, you can perform the following steps:

1. Sorting: Sort the obtained comparison data by Size Delta in descending order. (For a single snapshot, sort the data by retained size in descending order.)
2. Locating suspicious objects: Pay attention to service objects created by the app. If the object name is followed by number x, the number of objects is x. If not, the object is unique and can be ignored. If the number of service objects is the same as the number of operations or is only one more (which is common because one additional object will be declared), the object is likely to be the object that occupies the memory after the app operation.
3. Checking memory usage: Check whether the lifecycle of the object has ended. If the lifecycle has ended but the object is not released, the memory is being occupied.
4. Locating the GC root node: Find the upper-layer reference node through the reference chain of the memory-occupying object by decreasing the distance by 1 to locate the GC root node whose distance is 1. The root node whose distance is 1 is usually held by the native side. If the GC root node is not released, all indirectly referenced objects cannot be released through GC.
5. Comparing GC root nodes: Compare the GC root nodes of the previously occupied objects. If the node IDs following the @ character of the GC root nodes are the same, the GC root node object is unique and will not be created repeatedly. In this case, you can choose not to release the root node. You only need to compare the reference chain, find the reference relationship between the repeatedly created object and the non-repeatedly created object on the reference chain, and try to disconnect the reference. If the node IDs following the @ character of the GC root node are different, the GC root node object is created repeatedly. In this case, you need to release the GC root node object.
6. Code check: Find the location of the object whose distance is 1 in the app code (if the object is a service object, the corresponding TS file name and object name are available. If the object is of the basic type, determine the object based on the fields property and reference relationship of the object). Check whether the lifecycle of the object whose distance is 1 ends. Find the interface that transfers the object whose distance is 1 to the native side and check whether the clear interface is triggered.
7. Determining the root cause: If the app does not call any API to release the object whose distance is 1, add the release operation and try again. If the app has called the API to release the object whose distance is 1, or if no release API is available (indicating that the release time is managed by the native side by default), the memory usage may be caused by the native side that cannot be released. In this case, contact related personnel to locate the fault.

**Figure 5****Snapshot analysis process**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/3Jsd27DORUSsbs3zuUcckg/en-us_image_0000002824005575.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=952FB61C8981D37542F0983699C8EA3F24F5FBC4D3F46CBA4433F0E344EDF5BE)

Summary: The root cause of the memory release failure is that JS objects are directly or indirectly held by the native C++ side. As a result, GC cannot be reclaimed. The solution is to disconnect these holding relationships. If the GC root node directly held by the native C++ side is repeatedly created, release these root node objects. If there is only one root node object (with the same node ID) or the root node object cannot be released, disconnect the reference chain.

Generally, whether to release root node objects is determined by the creator. If the object is created by the app, the app needs to notify the native side to release the object. If an app calls the Node-API to create a basic object, the object is managed by the native side.

#### Analyzing Memory Usage During OOM in the O&M State

To help developers locate faults, the system automatically executes **Heapdump** in the case of ArkTS OOM errors. The VM scans and saves all object information on the current heap and generates a .rawheap file. The path to the generated .rawheap file is: **/data/log/reliability/resource_leak/memory_leak**. The file is saved in binary format. You can obtain the rawheap_translator tool from the **toolchains** directory of the SDK to parse the file and convert it into a .heapsnapshot file, which can be opened in DevEco Studio. For details, see [rawheap-translator tool operation guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/rawheap-translator).

Analyze the snapshot generated during the OOM to determine which objects may cause memory usage. The analysis process is similar to that of the snapshot memory usage analysis in the development phase. OOM is usually caused by multiple objects. To prevent OOM, you need to solve the largest memory usage first.

You can sort objects by Retained Size and check the objects that occupy a large amount of memory. After sorting, if there are obviously oversized basic type objects, you can focus on analyzing these objects. If the leak in the basic type object is not obvious, you can skip the basic type object and directly analyze the app object because app object does not exist independently.

After the suspected leakage objects are determined, determine the specific leakage scenario based on the call relationship. If the scenario can be reproduced, you can manually capture two snapshots for comparison. The subsequent analysis process is the same as above. If the scenario cannot be reproduced, the basic type object or app object with the largest retained size are the suspected object.

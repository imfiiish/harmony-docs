---
title: "Overview of DMA Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview
fileName: bpta-stability-dmaleak-fault-mode-overreview
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > DMA Memory Leak Faults"
updated: "2026-11-23 13:54:07"
---
# Overview of DMA Memory Leak Faults

#### Introduction

The system monitors the DMA memory usage of apps. If the DMA memory usage of an app exceeds the threshold and the system is in low memory state, the system captures basic maintenance and debugging logs of the DMA memory and controls the app. This topic describes the DMA memory leak detection mechanism of the system and provides guidance on how to analyze problems in the development and O&M states. In addition, this topic provides approaches on analyzing and locating DMA memory leaks. It aims to systematically sort out common root causes and analysis methods of memory leaks, and guide you to establish good memory usage habits during coding. The following describes the details:

- DMA memory leak faults: During app development, misuse of components such as Image and ArkWeb may cause continuous increase of DMA memory usage. Once the system determines that a memory leak occurs in the app, it triggers the control mechanism, which may eventually lead to stability issues such as unexpected app crashes. This topic introduces several possible root causes of DMA memory leaks and demonstrates the analysis approach for DMA memory leaks in both development and O&M states based on cases where improper use of components such as Image and ArkWeb leads to DMA memory leaks.

#### Basic Concepts and Fault Detection Mechanism of DMA Memory Leaks

#### Concepts of DMA Memory and Memory Leaks

On HarmonyOS, the DMA memory refers to the RAM memory allocated by the DMA driver and can be shared and accessed by multiple processes and hardware devices. Applications typically use DMA memory indirectly through the ArkUI, graphics, and media APIs provided by the system. Some common components and APIs are as follows:

- ArkUI: XComponent, Image, and ArkWeb.
- Graphics: Image Kit and ArkGraphics 2D.
- Media: AVCodec Kit.

If the driver or app layer does not correctly release the reference count or unmap the memory, the system cannot reclaim or reuse the DMA memory. When the system detects that the DMA memory usage of an app exceeds a certain threshold, it determines that a DMA memory leak has occurred in the app process and reports a DMA memory leak event.

On HarmonyOS, DMA memory and ION memory represent the same type of memory and are not distinguished.

#### Obtaining the DMA Memory Size

You can use the [GraphicsMemorySummary()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug#graphicsmemorysummary21) API to read the DMA memory usage of the current app process and compare it with the expected DMA memory usage to determine whether a DMA memory leak occurs in the app.

#### Principles of DMA Memory Leak Detection

The system monitors the total DMA memory usage of the device in real time through periodic polling and key operations (such as DMA memory allocation).

When the DMA memory usage of the device exceeds the preset system threshold, the system starts the memory leak check process and analyzes all app processes that currently hold DMA memory. If the DMA memory usage of an app exceeds the single-app threshold, the system determines that a memory leak occurs.

For apps with confirmed memory leaks, the system will take proactive control measures. This policy is triggered only when both of the following conditions are met:

1. App-specific leak: The DMA memory usage of the target app exceeds its reasonable upper limit (that is, the single-app threshold).
2. Device-wide resource shortage: The device enters the low-memory state.

The system will only manage and control the problematic app when both of the above conditions are met. This ensures device stability and prevents severe faults such as restarts and screen freezes caused by resource exhaustion.

1. Low-end devices have a smaller total memory capacity and are more likely to enter the low-memory state.

2. There are many factors that affect the overall device pressure. Your app needs to monitor whether its memory usage exceeds the threshold and whether it is within a reasonable range. If the memory usage exceeds or approaches the threshold, you need to optimize the app to improve the app keepalive success rate and ensure a good user experience.

#### Fault Detection

To detect whether a DMA memory leak has occurred in an app, you can subscribe to the following fault events:

- Subscribe to resource leak events. A resource leak event contains memory information such as the size of the DMA memory allocated by the app, as well as basic maintenance and debugging logs of the DMA memory. You can further analyze the improvement direction based on the information and maintenance and debugging logs provided by the fault event.
- Subscribe to app killed events. If a DMA memory leak occurs in an app, the cause of the event is ResourceLeak(IonLeak) or DmaKiller. By subscribing to this event, you can quickly determine the fault type. You can also analyze the proportion of this type of fault to all faults by aggregating it with other app killed events.

#### Subscribing to Resource Leak Events

You can subscribe to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events) to detect DMA memory leaks in your app. If the leak type is **ion_memory**, a DMA memory leak occurs in the app process. You can also obtain the path of the maintenance and debugging logs for DMA memory leaks from the **external_log** field of this event, and analyze the logs based on [Problem Analysis in the O&M State](#section10889164472315).

The following is an example of the resource leak event callback received by the app after a DMA memory leak occurs:

```
HiAppEvent eventInfo={"domain":"OS","name":"RESOURCE_OVERLIMIT","eventType":1,"params":{"app_running_unique_id":"616930575450354120","bundle_name":"com.example.lk","bundle_version":"1.0.0","external_log":["/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1779972816408_31230.log"],"level":"warning","log_over_limit":false,"memory":{"gpu":0,"ion":3913456,"pss":45747,"rss":103992,"sys_avail_mem":3894272,"sys_free_mem":1106888,"sys_total_mem":11892820,"vss":45468472},"page_switch_log":"[\"/data/storage/el2/log/page_switch/snapshot/page_switch-com.example.lk-1-1-20260528205336400.log\",\"/data/storage/el2/log/page_switch/snapshot/page_switch-com.example.lk-1-2-20260528205336400.log\"]","pid":31230,"resource_type":"ion_memory","time":1779972816400,"uid":20020198}}
```

The value of the **resource_type** field is **ion_memory**, indicating that the resource leak is a DMA memory leak. The value of the **external_log** field is **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1779972816408_31230.log**. You can find the DMA memory leak log in this path.

#### Subscribing to App Killed Events

You can subscribe to [app killed events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-killed-events) to monitor the control reasons. If the termination reason is **ResourceLeak(IonLeak)** or **DmaKiller**, a DMA memory leak occurs in the app. You can determine the severity of the memory leak based on the control reason. The following table lists the control reasons and their impacts.

| Reason | Description |
| --- | --- |
| DmaKiller | System control is triggered when the DMA memory allocated by an app exceeds the foreground control threshold of the system and the entire system enters the low-memory state. This usually results in the app exiting unexpectedly in the foreground. |
| ResourceLeak(IonLeak) | System control is triggered when the DMA memory allocated by an app exceeds the periodic detection threshold of the system. This usually results in the app being cold started in the background. |

The following is an example of the app killed event received by the app when the control reason is **ResourceLeak(IonLeak)**:

```
HiAppEvent eventInfo={"domain":"OS","name":"APP_KILLED","eventType":2,"params":{"app_running_unique_id":"616930575450354120","bundle_version":"1.0.1","foreground":false,"reason":"ResourceLeak(IonLeak)","time":1777877700534}}
```

In the preceding information, the value of the **reason** field is **ResourceLeak(IonLeak)**, and the value of the **foreground** field is **false**, indicating that the app is killed because the system periodically detects that the DMA memory usage of the app exceeds the threshold for a single app, triggering the system background control.

If an app triggers multiple faults within the same lifecycle, these fault events will have the same value of the **app_running_unique_id** field. You can use this field to associate multiple faults that occur on the app.

#### Log Specifications and Log Obtaining

After detecting a DMA memory leak in an app, the system sends the captured fault logs to the app sandbox through a [resource leak event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events). You can extract the log path from the **external_log** field of the fault event and analyze the obtained maintenance and debugging logs based on [Problem Analysis in the O&M State](#section10889164472315).

#### Log Specifications

For DMA memory leaks, you can analyze the fault based on the following maintenance and debugging logs:

- Basic maintenance and debugging logs of the DMA memory: record the detailed distribution of the DMA memory allocated by apps. For details, see the DMA memory leak maintenance and debugging information in Log Specifications of ashmem/ION/GPU/GPU_RS Memory Leaks.
- DMA memory stack: records the call stack of the DMA memory allocated by the process during stack capture. For details, see Memory Stack.

#### Obtaining Memory Stack Logs

The maintenance and debugging logs for DMA memory leaks in the O&M state contain only basic DMA memory maintenance and debugging logs. To further locate the code line, you can use DevEco Studio to obtain memory stack logs. You can infer the fault reproduction path based on the user description and page switch information or logs in the resource leak event. For details about how to use the Profiler optimization feature of DevEco Studio to capture related memory stack logs, see [Problem Analysis in the Development State](#section796854014215).

#### Problem Analysis in the O&M State

You can demarcate and locate DMA memory leaks based on fault logs. You are advised to demarcate the fault to a specific component and service by referring to [Analyzing Basic DMA Memory Logs](#section170311436201), obtain memory stack logs by referring to [Obtaining Memory Stack Logs](#section2689241446), and locate the memory leak point by referring to [Analyzing Memory Stack Logs](#section94641340515).

#### Analyzing Basic DMA Memory Logs

When a DMA memory leak occurs, you can obtain the basic maintenance and debugging logs of the DMA memory from the

resource leak event

and search for the logs using

LOGGER_MEMCHECK_PROC_INFO

as the key word. The following maintenance and debugging logs are obtained:

```
LOGGER_MEMCHECK_PROC_INFO
MM_DMABUF_INFO
realtime:	2026/05/23 12:00:37
Process 	pid     	fd      	size_bytes	ino     	exp_pid 	exp_task_comm	buf_name	                                                                exp_name	buf_type	leak_type	ahost-cpid	ahost-iova	ahost-usage	
xample.dfx_test	28812   	67      	130965504	7899    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	69      	130965504	5397    	37152   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-32188836-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	71      	130965504	7900    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	73      	130965504	7901    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	76      	147456  	7902    	28812   	xample.dfx_test	srcImageSize-192x192-pixelMapSize-192x192-streamsize-5386-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	77      	131563520	5398    	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	80      	130965504	8829    	37152   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-32188836-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	82      	130965504	12035   	37152   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-32188836-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	84      	131563520	13450   	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	85      	131563520	14508   	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	87      	130965504	12037   	37152   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-32188836-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	90      	131563520	13452   	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	92      	131563520	14509   	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
xample.dfx_test	28812   	96      	131563520	13453   	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
......
************ endl ************
```

In the DMA memory maintenance and debugging, each line represents a handle of a DMA memory that is allocated for. **ino** is the unique identifier of **dma_buf**. If the values of **ino** in two lines of **dma_buf** are the same, the two DMA handles point to the same **dma_buf**. In this case, deduplication is required when calculating the total memory usage.

You can first check the DMA memory with a large value of **size_bytes** or a large number of duplicate values of **size_bytes** to filter out suspicious memory blocks. The system adds the memory name (**buf_name**) and memory type (**leak_type**) tags to each DMA memory block based on specified rules. You can refer to the following table to determine the mapping between suspicious memory blocks and components. To further shorten the fault locating path, you are advised to use related APIs to customize the memory name or type and associate it with a specific file, page, or display component. In this way, you can quickly trace the corresponding business module when a memory leak occurs in the app.

|  |  |  |  |
| --- | --- | --- | --- |
| **Component/Feature** | **Memory Name (buf_name)** | **Memory Type (leak_type)** | **App-defined Method** |
| [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) | / | xcomponent-type-id Note: **type** is **s** (surface) or **t** (texture); **id** is **xcomponent id**. Examples: xcomponent-s-nodeId_237 xcomponent-t-nodeId_238 | [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#xcomponent10) customization parameter: Example: In **file1**, there is **page1**, where **component1** uses **XComponent**. XComponent(value: {id: 'file1_page1_component1', type: XComponentType.SURFACE, libraryname?: 'libxx.so', controller?: ctrl}) In this case, the value of **leak_type** is **xcomponent-s-file1_page1_component1**. |
| [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#image-1) | Format: widthxheight-URL Covers three image path types: Local: file://data/*xxx*/*xxxxxx*/*xxx*.png Network: https://*xxxx*/*xxxxx*.png Resource: resource://*xxxxxxx*.png Examples: 72x72-resource://xxx.webp 72x72-https://xxx.png | pixelmap | Use**id** of the **Image** component for customization: Example: In **file1**, there is **page1**, where **component1** uses the **Image** component. Image(pixelmapDesc).id('file1_page1_component1') In this case, **buf_name** is displayed as **id:file1_page1_component1**. |
| Web (For details, see [ArkWeb overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-component-overview).) | / | Format: web-type-component ID Note: **type** is **surface** or **texture**, and the component **id** is the internal **nodeid** by default. Examples: web-surface-1 web-texture-2 | Use**id** of the **Web** component for customization: Example: In **file1**, there is **page1**, where **component1** uses **Web**. Web({ src: 'https://xxx/', controller: ctrl }).id('file1_page1_component1') In this case, the value of **buf_name** is **web-surface-file1_page1_component1**. |
| ImageSource (For details, see [Image Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-decoding-arts).) | Format: srcImageSize-widthxheight-pixelMapSize-widthxheight-streamsize-[B]-mimetype-image type Note: **[B]** indicates size in bytes. Examples: srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp The fields are described as follows: **srcImageSize-widthxheight**: resolution of the original image (width × height) **pixelMapSize-widthxheight**: resolution of the decoded image (width × height) **streamSize**-file size: size of the original image file (unit: byte) **mimetype-image type**: type of the original image (such as png, webp, and jpg) | pixelmap | Use the ArkTS API ([setMemoryNameSync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#setmemorynamesync13)) and native API ([OH_PixelmapNative_SetMemoryName()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_setmemoryname)) of the pixel map decoded by **ImageSource**. Examples: In the ArkTS **file1**, there is **page1**, where **component1** uses **ImageSource**. pixelmap.setMemoryNameSync('file1_page1_component1') In the native **file1**, there is **page1**, where **component1** uses **ImageSource**. char* name = "file1_page1_component1"; OH_PixelmapNative_SetMemoryName(pixelmap, name, strlen(name)); In this case, the value of **buf_name** is **file1_page1_component1**. |
| Video codec | Format: widthxheight-protocol type-instance ID Note: **widthxheight** indicates the video resolution; protocol type can be **hevc**, **avc**, or **vvc**; instance ID is generated internally. | hw-video-codec type Note: Hardware codec. The codec type can be **encoder** or **decoder**. sw-video-codec type Note: Software codec. The codec type can be **encoder** (not supported by mobile phones) or **decoder**. | Currently, apps cannot customize tags through APIs. |
| NativeImage (For details, see [NativeImage Development (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-image-guidelines).) | / | external |  |
| NativeBuffer (For details, see [NativeBuffer Development (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-buffer-guidelines)). |  |  |  |
| NativeWindow (For details, see [NativeWindow Development (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-window-guidelines)). |  |  |  |

The following is an example of the DMA memory:

```
Process 	      pid     	fd      	size_bytes	ino     	exp_pid 	exp_task_comm	buf_name	                                                                exp_name	buf_type	leak_type	ahost-cpid	ahost-iova	ahost-usage	
com.example.dfx_test  28812   	67      	130965504	7899    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0
```

You can extract the following tag information:

- buf_name: srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg
- buf_type: pixelmap
- leak_type: pixelmap

After matching the preceding tag with the naming rule, you can confirm that the **com.example.dfx_test** process has allocated a DMA memory block of 130965504 bytes. It can be inferred that the app uses **ImageSource** to decode a JPEG image of 7008 × 4672 pixels into a PixelMap of the same dimensions, which results in the DMA memory allocation.

#### Analyzing Memory Stack Logs

After obtaining the memory stack logs through [Obtaining Memory Stack Logs](#section2689241446), you can import them to DevEco Studio to analyze suspicious memory call stacks and identify potential memory leaks. Perform the following steps:

1. Click the **Open File** button in position 1 in the following figure to import the memory stack logs.
2. Click **VM:ION** lane under **All Anonymous VM** to view the call stack of the DMA memory allocation, as shown in position 2 in the following figure.
3. Click **Call Trees** in position 3 to view the memory allocation call stack.
4. Click **Created & Existing** in position 4 to filter the memory that has been allocated but not released and its call stack.
5. Find the memory that has been allocated abnormally and its call stack, as shown in positions 5 and 6 in the following figure. You are advised to sort the bytes in descending order, check the memory call stack based on the allocation size, and analyze the suspected memory leak points.
6. Analyze the code based on the call stack to find the root cause of the leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/I8d1tzMaQq26GaBGJQ3-2Q/en-us_image_0000002795565090.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCBBF767E28D9163748DF1A138C885CC291D2BCAF552D208F4259306587A288B)

#### Problem Analysis in the Development State

To address DMA memory leaks encountered during development and verification, you can use the Profiler optimization feature of DevEco Studio or tools like hidumper to reproduce the issue locally and capture maintenance and debugging logs for analysis.

#### Fault Analysis Tools

If you encounter DMA memory leaks in the development state, you can use the following tools for analysis:

- hidumper: You can run the "hidumper --mem pid --show-dmabuf" command in Querying Process Memory to query the memory usage of a specified PID and print detailed DMA memory information. The obtained DMA memory details are equivalent to the DMA memory leak logs obtained through subscription in the O&M state. The command output is as follows:
  ```
  -------------------------------[memory]-------------------------------
  
                               Pss         Shared         Shared        Private        Private           Swap        SwapPss           Heap           Heap           Heap
                             Total          Clean          Dirty          Clean          Dirty          Total          Total           Size          Alloc           Free
                            ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )
                   ------------------------------------------------------------------------------------------------------------------------------------------------------
                 GL        1680540              0              0              0        1680540              0              0              0              0              0
              Graph        3534416              0              0              0        3534416              0              0              0              0              0
        ark ts heap           1625           6144              0           1304              0           5992           5992              0              0              0
  arkts-static heap             13            276              0              0              0              0              0              0              0              0
              guard              0              0              0              0              0              0              0              0              0              0
        native heap          34510          37160              0          32652              0          24412          24080          89600          85130           5389
               .hap           1620              0              0           1616              4              0              0              0              0              0
     AnonPage other          97850           5732              8          97640              0          10864          10832              0              0              0
              stack           1256              0              0           1256              0             28             28              0              0              0
                .db            128              0              0            128              0              0              0              0              0              0
                .so          56735          83004          27968          33336           2732           4252            138              0              0              0
                dev             21              0            356             16              0              0              0              0              0              0
               .ttf            379           1496              0              0              0              0              0              0              0              0
     FilePage other          15407           3192           6384          12100           1156              8              0              0              0              0
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------
              Total        5465570         137004          34716         180048        5218848          45556          41070          89600          85130           5389
  
  native heap:
    jemalloc meta:           874            472              0            848              0            520            493              0              0              0
    jemalloc heap:         32372          31492              0          30772              0          23604          23376              0              0              0
         brk heap:          1248           5196              0           1016              0            272            195              0              0              0
        musl heap:            16              0              0             16              0             16             16              0              0              0
  
  Purgeable:
          PurgSum:0 kB
          PurgPin:0 kB
  
  DMA:
              Dma:3534416 kB
  Process                pid          fd         size_bytes        ino         exp_pid        exp_task_comm         buf_name        exp_name               buf_type           leak_type
  xample.dfx_test        23338        72         101122048         762         22851          allocator_host        NULL            mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
  xample.dfx_test        23338        76         101122048         763         22851          allocator_host        23338           mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
  xample.dfx_test        23338        78         101122048         764         22851          allocator_host        NULL            mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
  xample.dfx_test        23338        82         101122048         765         22851          allocator_host        NULL            mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
  xample.dfx_test        23338        96         101122048         766         22851          allocator_host        23338           mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
  xample.dfx_test        23338        98         101122048         767         22851          allocator_host        23338           mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
  xample.dfx_test        23338        108        101122048         768         22851          allocator_host        23338           mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
  xample.dfx_test        23338        290        13418496          821         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-282
  xample.dfx_test        23338        294        13418496          822         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-311
  xample.dfx_test        23338        305        13418496          823         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-302
  xample.dfx_test        23338        308        13418496          824         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-309
  xample.dfx_test        23338        312        13418496          825         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-320
  ......
  
  Ashmem:
  Total Ashmem:3372 kB
  ```
- DevEco Profiler: You can use the Profiler feature of DevEco Studio to analyze the memory allocation trend and call stack of an app process to locate the specific memory leak point. For more information, see Introduction to DevEco Profiler.

The hidumper command line tool is mainly used to observe the memory usage of an app and the DMA memory usage in real time. It cannot help you directly locate the memory leak point and is more suitable for script-based pressure tests. The Profiler optimization feature of DevEco Studio not only graphically displays the memory growth trend of an application, but also captures the memory allocated by the application and the corresponding memory call stack during the recording process. Therefore, it is recommended that you use the Profiler optimization feature of DevEco Studio to analyze DMA memory leaks during development.

#### Fault Analysis Method

If your app crashes or is cold started in the background during debugging, you can find the log component in DevEco Studio, as shown in position 1 in the following figure. Then, click the **AppKilled** button, as shown in position 2. Click 3 to select the app process name and filter out the historical exit causes of the app. If the cause is **"ResourceLeak(IonLeak)"**, as shown in position 4, a DMA memory leak occurs during app debugging.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/jzX9dBX3QD-0PIZ8jGhEAw/en-us_image_0000002824005127.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8924028F8415D8D1BCA66741B4DB91E1000351E66A9BD7479846662DE2B90F2)

If the problem is caused by a DMA memory leak, you are advised to use the Allocation feature of the Profiler tool in DevEco Studio for analysis. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations). The analysis procedure is as follows:

1. Before starting recording, perform the following preparations on the Allocation configuration page: Click the recording setup button in position 1, enable the JS stack recording in position 2, and enable the asynchronous stack recording in position 3. The malloc frequency of NativeHeap is very high. You can deselect the Malloc check box in position 4 to avoid capturing the malloc memory allocation stack of the app, reducing the impact on DMA memory analysis.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/vFz9jXZDTUeJ7fpuNcnfGg/en-us_image_0000002795405152.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFF0D9FE5925AA82DCA35789D3F1172696E2BAF33D853263AE9A26B4118B409F)
2. After the capture starts, you can perform normal user operations to traverse suspicious memory leak scenarios.
3. After the capture is complete, locate the memory leak point by referring to [Analyzing Memory Stack Logs](#section94641340515).

---
title: "Analyzing Other Resource Leaks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-way
fileName: bpta-stability-leak-way
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > Resource Leak Issue Analysis"
updated: "2026-11-23 13:54:00"
---
# Analyzing Other Resource Leaks

#### Overview

Resource leaks occur when a program fails to properly release allocated resources (such as memory and file handles), causing these resources to remain occupied and unavailable for reuse. This section details relevant analysis methods for resource leak issues.

For details about how to obtain resource leak logs and log specifications, see [Resource Leak Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-guidelines).

#### Analyzing Memory Leaks

#### Ashmem Leak

The image shared memory is typically named in the following ways:

```
/dev/ashmem/PixelMap RawData, uniqueId: xxxx_xx
/dev/ashmem/JPEG RawData, uniqueId: xxx_xxx
/dev/ashmem/EXTRawData
```

This memory is allocated by the codec tools provided by the image codec framework. The allocation code is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/dONHUrrQRPWZhZMWMBr2Cg/en-us_image_0000002795405284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFB5CB790A6B5313DF7138B789DF4930D689A91B951F96D14545F9CE69436061)

The decoding framework is normal. Once decoding is complete, ownership of the ashmem memory transfers to the C++ **PixelMap** object. Therefore, if an ashmem leak is detected, it can almost be attributed to a leak of the C++ **PixelMap** object.

Check for the following possibilities:

- The app uses the JS-layer API (setMemoryNameSync()) while creating instances and calling decode() for decoding in the native layer to obtain PixelMap objects. Potential issues include unreleased memory allocations, caching PixelMap objects in app lifecycle containers, or incorrect reference counts.
- If the app does not use Node-API for C++ code, check if it uses the JS-layer PixelMap object. There might be JS object leaks or excessive caching leading to high PixelMap memory consumption. You can capture two snapshots using DevEco Studio and analyze the object delta.
- (Recommended) For ashmem memory used by pixmaps, the app can bind custom unique names to the associated ashmem blocks. When an ashmem leak occurs, quickly identify the problematic image based on the ashmem block name and trace back to the corresponding problematic component.

For details about how to use the provided APIs, see [@ohos.multimedia.image (Image Processing).setMemoryNameSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#setmemorynamesync13) and [OH_PixelmapNative_SetMemoryName()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_setmemoryname).

#### **DMA(ION) Leak**

1. For DMA(ION) leaks, you can search for Total dmaheap size of in the DMA(ION) leak diagnostic log file [memleak-kernel-[module]-0-[timestamp].txt] to view the app processes' DMA(ION) memory consumption.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/5zNln8T4S0KJgoXEwRe9Cg/en-us_image_0000002823965269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=31978E4D38E1BA0E86AC96B553C1DF8D438EA95134D1A7FEA5E8B62545997941)
2. Search the magic column. Identical magic values indicate the same physical buffer. Normally, buffers are shared across multiple processes during their lifecycle, as shown in this typical example:
  ```
  Process name       Process ID           fd             size            magic         buf->pid   buf->task_comm
  process1              965               41          1048576             6507              965       process1
  process5              965               43          1048576             6507              965       process1
  process6              965               44          1048576             6507              965       process1
  ```
3. If a large number of buffers exist within only a single process (as shown below), this indicates a likely leak. It often means that one process has released the buffer while another has not.
  ```
  Process name       Process ID            fd             size            magic         buf->pid   buf->task_comm
  process6             39654               604          45441024             5105              1331       process1
  ```
4. Due to the unified rendering mechanism, most DMA(ION) memory is allocated and used by the Render_service process. If an app's DMA(ION) usage exceeds limits, historical experience suggests a high probability of a C++ PixelMap object leak.
  Check for the following possibilities:
  **Step 1**: The app uses Node-API while creating instances and calling **decode()** for decoding in the native layer to obtain **PixelMap** objects. Potential issues include unreleased memory allocations, caching **PixelMap** objects in app lifecycle containers, or incorrect reference counts.
  **Step 2**: If the app does not use Node-API for C++ code, check if it uses the JS-layer **PixelMap** object. There might be JS object leaks or excessive caching leading to high **PixelMap** memory consumption. You can capture two snapshots using DevEco Studio and analyze the object delta.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/GYoinDpQTvuX1MLXw8deyQ/en-us_image_0000002795405286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=87FB23E5B946AD40AB8AED95460E92B16A18AEBF8CED34FF397FD741205CA817)
  **Step 3**: **(Recommended)** For DMA(ION) memory used by pixmaps, the app can bind custom unique names to the associated memory blocks. When a DMA(ION) leak occurs, quickly identify the problematic image based on the DMA(ION) buffer name and trace back to the corresponding problematic component.
  If neither of the above applies, the leak may originate from within the ArkUI component's internal implementation.
5. Since HarmonyOS 6.0.0, the system automatically tags DMA(ION) memory if the app does not set custom tags. You can check the buf_name and leak_type columns in the process's DMA(ION) memory information within the diagnostic log [memleak-kernel-[module]-0-[timestamp].txt] to identify problematic components.
  |  |  |  |
  | --- | --- | --- |
  | Component/Feature | buf_name | leak_type |
  | Image | Format: widthxheight-URL Covers three image path types: Local: file://data/*xxx*/*xxxxxx*/*xxx*.png Network: https://*xxxx*/*xxxxx*.png Resource: resource://*xxxxxxx*.png Examples: 72x72-resource://*xxx*.webp 72x72-https://*xxx*.png | pixelmap |
  | XComponent | / | xc-type-id Note: **type** is **s** (surface) or **t** (texture); **id** is the XComponent ID. Examples: xc-s-393064299264xc-t-396425487424 |
  | Web feature: rendering/composition | / | web-feature-component ID Note: **feature** is **surface** or **texture**; **component ID** is the internal node ID by default and cannot be set for third-party apps. Examples: web-surface-*component ID* web-texture-*component ID* |
  | Web feature: media | Format: web-widthxheight-feature Note: The width and height are the resolution of the image. Example: web-1920x1280-heif | Format: web-widthxheight-feature Note: The width and height are the resolution of the image. Example: web-1920x1280-heif |
  | Image decoding | Format: srcImageSize-widthxheight-pixelMapSize-widthxheight-streamsize-[B]-mimetype-image type Note: **[B]** indicates size in bytes. Example: srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp The fields are described as follows: **srcImageSize-widthxheight**: resolution of the original image (width × height) **pixelMapSize-widthxheight**: resolution of the decoded image (width × height) **streamsize-[B]**: size of the original image file (unit: byte) **mimetype-image type**: type of the original image (such as png, webp, and jpg) | NULL |
  | Hardware video codec | Format: widthxheight-protocol type-instance ID Note: **widthxheight** indicates the video resolution; **protocol type** can be **hevc**, **avc**, or **vvc**; **instance ID** is generated internally. | hw-video-codec type Note: **codec type** can be **encoder** or **decoder**. |
  | Software video codec | Format: widthxheight-protocol type-instance ID Note: **widthxheight** indicates the video resolution; **protocol type** can be **hevc** or **avc**; **instance ID** is generated internally. | sw-video-codec type Note: **codec type** can be **encoder** (not supported on phones) or **decoder**. |
  | Graphics surface | / | external Note 1: This tag is automatically applied if the app's C/C++ code calls these NDK APIs: (1) **OH_NativeWindow_NativeWindowRequestBuffer** (2) **OH_NativeBuffer_Alloc** Note 2: The following APIs must be used in pairs to prevent memory leaks: (1) **OH_NativeWindow_NativeWindowRequestBuffer** must be paired with **OH_NativeWindow_NativeWindowFlushBuffer**. If **OH_NativeWindow_NativeWindowFlushBuffer** fails to be executed, **OH_NativeWindow_NativeWindowAbortBuffer** can be used to return the requested buffer to the buffer queue in the exception handling process. (2) **OH_NativeBuffer_Alloc** must be paired with **OH_NativeBuffer_Unreference**. |
  If a DMA(ION) memory leak occurs, you can find the relevant process-specific diagnostic information in the leak log file **[memleak-kernel-[module]-0-[timestamp].txt]**, as shown in the following example:
  ```
  *****************************
  LOGGER_MEMCHECK_PROC_INFO
  MM_DMABUF_INFO
  Process     pid     fd	    size_bytes  ino	     exp_pid    exp_task_comm	buf_name                 exp_name	        buf_type	   leak_type
  process1	65141	246	    278528	    432510	 42829	    allocator_host	65141                    mm_heap_helpers	NULL	    NULL
  process1	65141	247	    266240	    434225	 42829	    allocator_host	65141                    mm_heap_helpers	NULL	    NULL
  process1	65141	248	    274432	    430933	 42829	    allocator_host	65141                    mm_heap_helpers	NULL	    NULL
  process1	65141	264	    14036992	432500	 42829	    allocator_host	https://xxxx/xxxxx.png	    mm_heap_helpers	pixelmap	    pixelmap
  process1	65141	266	    14036992    426988	 42829	    allocator_host	https://xxxx/xxxxx.png	    mm_heap_helpers	pixelmap	    pixelmap
  process1	65141	268	    14036992	430936	 42829	    allocator_host	https://xxxx/xxxxx.png	    mm_heap_helpers	pixelmap	    pixelmap
  process1	65141	258	    4493312	    432499	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
  process1	65141	260	    4493312	    426987	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
  process1	65141	262	    4493312	    431689	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
  process1	65141	254	    4493312	    430935	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
  process1	65141	256	    4493312	    431688	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
  process1	65141	250	    4493312	    432498	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
  process1	65141	252	    4493312	    430934	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
  ************ endl ************
  ```
  You can identify the suspicious memory leak blocks by analyzing the value of **size_bytes** and their distribution pattern.
  - If certain memory blocks each occupy a large, fixed size (for example, 14,036,992 bytes), they are prime candidates for memory leaks.
    ```
    process1	65141	264	    14036992	432500	 42829	    allocator_host	https://xxxx/xxxxx.png	    mm_heap_helpers	pixelmap	    pixelmap
    process1	65141	266	    14036992    426988	 42829	    allocator_host	https://xxxx/xxxxx.png	    mm_heap_helpers	pixelmap	    pixelmap
    process1	65141	268	    14036992	430936	 42829	    allocator_host	https://xxxx/xxxxx.png	    mm_heap_helpers	pixelmap	    pixelmap
    ```
  By examining **buf_name** associated with these blocks, you can determine that the memory is used by the **Image** component for image display. The image name can further help infer the specific service scenario, guiding the search for the exact leak location.
  - In some cases, individual buffers may not be large in size, but their repeated allocation pattern is suspicious.
    ```
    process1	65141	258	    4493312	    432499	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
    process1	65141	260	    4493312	    426987	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
    process1	65141	262	    4493312	    431689	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
    process1	65141	254	    4493312	    430935	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
    process1	65141	256	    4493312	    431688	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
    process1	65141	250	    4493312	    432498	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
    process1	65141	252	    4493312	    430934	 42829	    allocator_host	srcImageSize-2160x2880-pixelMapSize-2160x2880-streamsize-761322-mimetype-webp                    mm_heap_helpers	NULL	    NULL
    ```
    Here, **buf_name** indicates that the memory is used by the image decoding component, specifically for processing an image with dimensions of 2160 × 2880. This information pinpoints the service scenario as an image decoding operation, and the details within **buf_name** provide specific clues to trace and identify the leak location.

#### GPU Memory Leak

1. For GPU memory leaks, search for the used summary: field within the diagnostic log file [memleak-kernel-[module]-0-[timestamp].txt].
  ```
  ctx_247       5264       5058 used summary:200704 grow:0 driver:180224 kmd:131072 jit:0 map:0 0 0
  ctx_245       5264       5058 used summary:12288 grow:0 driver:12288 kmd:0 jit:0 map:0 0 0
  ctx_235      63531      61358 used summary:1079209984 grow:131072 driver:5595136 kmd:1695744 jit:0 map:168 0 0
  ctx_234      63531      61358 used summary:12288 grow:0 driver:12288 kmd:0 jit:0 map:0 0 0
  ctx_231      59150      58736 used summary:2289664 grow:0 driver:1732608 kmd:1695744 jit:0 map:11 0 0
  ctx_230      59150      58736 used summary:12288 grow:0 driver:12288 kmd:0 jit:0 map:0 0 0
  ctx_229      58497      58064 used summary:4366336 grow:0 driver:1777664 kmd:1695744 jit:0 map:15 0 0
  ctx_228      58497      58064 used summary:12288 grow:0 driver:12288 kmd:0 jit:0 map:0 0 0
  ctx_227      58133      57801 used summary:1769472 grow:0 driver:1724416 kmd:1695744 jit:0 map:10 0 0
  ctx_226      58133      57801 used summary:12288 grow:0 driver:12288 kmd:0 jit:0 map:0 0 0
  ```
2. Locate the GPU memory information printout for the problematic process (for example, com.huawei.hmos.xxx).
  ```
  ctx_235      63531      61358 used summary:1079209984 grow:131072 driver:5595136 kmd:1695744 jit:0 map:168 0 0
  com.huawei.hmos.xxx
  ```
  **used summary** indicates the total memory allocated by the process. The following line shows the name of the problematic process.
3. Check the distribution of different GPU memory types within the data segment. Look for GPU memory types with abnormal consumption and analyze the allocation patterns across various sizes.
  ```
  C: vulkan image (Total memory: 1027194880)
   13:                   87 / 356352
   15:                   33 / 540672
   17:                   20 / 1409024
   18:                    5 / 868352
   19:                   10 / 3604480
   20:                    1 / 589824
   21:                   10 / 12255232
   22:                    9 / 29097984
   23:                    9 / 65753088
   24:                   23 / 293847040
   25:                    5 / 165888000
   26:                    9 / 452984832
  ```
  Take the vulkan image as an example. Vulkan is primarily used for purposes like texture rendering. The log shows that, for images in the size range of 2^23 to 2^24 bytes, 23 allocations were made, totaling 293,847,040 bytes. You can identify the leak location based on application scenarios and texture allocation sizes.
4. Analyze profiler logs.
  Import the obtained profiler file ([memory stack](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-guidelines#memory-stack-1)) into the DevEco Studio Profiler plugin for analysis. After import, the UI will display details of process memory allocation and the corresponding call stacks. To expand the parsed results, drag to select the lanes suspected of memory leaks based on the preliminary analysis, choose **Created & Existing**, sort allocations by size to identify potential leak sources, and then inspect the call stacks to confirm the exact leak location.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/lCWhVw_wSPustniLP9ZORw/en-us_image_0000002823965271.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=606CB53B16B689BC22B0D8C1D0BA8E7C204473E9D83DA6A1B7FAD0C0663E77D1) Alternatively, you can set up a local [Smartperf](https://gitcode.com/openharmony-sig/smartperf) environment, import your profiler logs, and follow the same analytical workflow: drag to select suspected lanes, apply the **Created & Existing** filter, match against the abnormal size range identified in step 2 to pinpoint potential leak sources, and use call stacks for final verification.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/omWyu9EmTkidnAXOXl79kA/en-us_image_0000002795405282.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=93290202BFD46D7EC930A1C78ACBC46974A292B9ABA87CDFF7919506EFA80EA7)

#### GPU_RS Memory Leak

1. For GPU_RS memory leaks, search for the used summary: field within the diagnostic log file [memleak-kernel-[module]-0-[timestamp].txt] to view the memory usage of the render_service.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/7_gHRhzdRhO6d8LVgXcmEw/en-us_image_0000002795405288.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=674F6B0EA70835CF57FD7388D9A40777A20AD1BF7977B59AC9CD52AC0303C989)
2. Find the GPU memory information printout corresponding to the render_service. GPU_RS memory leaks reported for an app process are often related to the unified rendering performed by the render_service. Therefore, analyzing the GPU memory information of the render_service is key to troubleshooting.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/cEALjWyHQdKZnGL_hANESQ/en-us_image_0000002823965267.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B503CF2D003F893814BC17CDBBD9F32B80E87C081EFE4E2424155891DEF28AD6)
3. A further review of the GPU_RS memory consumption reveals high usage of vulkan image and vulkan buffer. You are advised to prioritize analyzing the highlighted diagnostic information in the two selected sections in the example:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/0s60WLlqSuabqEzye2KGDg/en-us_image_0000002824005253.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED7791EC1FF5C069F6FAC79EC90A6181A1B52CCA1056E0CBC3E81A76FC122FDB)

#### Analyzing Handle Leaks

When the system detects a handle leak in a process, it dumps a handle leak log file **[[pid]_fd_leak.txt]** for issue location. The detailed analysis method is as follows:

1. The leaked fd nums field in the log records the total number of handles used by the process. You can assess the severity of the leak based on this count (the per-process handle limit is over 30,000).
  ```
  leaked fd nums: xxxxxx
  ```
2. The handle leak details categorize and list the top 10 handle types and their counts, clustered by file name and file path.
  ```
  FdCount	FileDescriptor
  
  *****************************
  Leaked fd Top 10:
  1337	ashmem
  259	socket
  119	dmabuf
  48	eventfd
  42	sync_file
  17	eventpoll
  3	/sys/kernel/debug/tracing/trace_marker
  3	/dev/null
  2	/dev/hvgr0
  
  Dir Type Top 10:
  3	/dev/null
  3	/sys/kernel/debug/tracing/trace_marker
  2	/dev/hvgr
  1	/dev/binder
  1	/proc/
  ```
3. Perform a preliminary analysis based on the types of leaked handles. For details about the log format, see Handle Leak Log Specifications.
  **File handle**
  File handle leaks primarily occur when an app's TS code indirectly opens a file via an API, or when C++ code directly calls the **open()** API. The log contains complete file entry (entry) information. By analyzing the file path and name, you can trace back to the specific usage scenario and pinpoint the call site. It is crucial to manage the lifecycle of the corresponding object or file descriptor (FD) and ensure prompt release to prevent FD exhaustion in concurrent scenarios, which can lead to functional failures or system instability.
  For example, the log below shows that the file **/data/storage/el1/bundle/entry.hap** (a HAP file) has 5,663 FDs. Locating where this file is opened reveals that the app is repeatedly calling **open()** on it without properly releasing the handles.
  ```
  Leaked fd Top 10:
  5663	/data/storage/el1/bundle/entry.hap
  125	ashmem
  22	eventpoll
  22	eventfd
  16	pipe
  13	socket
  Top Dir Type 10:
  5711  /data/storage/el...
  4	/dev/urandom
  3	/dev/null
  2	/proc/
  2	/dev/binder
  ```
  **[Ashmem handle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-guidelines#maintenance-and-debugging-information-about-special-handles) or [dmabuf handle leak](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-guidelines#maintenance-and-debugging-information-about-special-handles)**
  If the top handles reported in the leak log are of the ashmem or dmabuf (DMA(ION)) type, analyze them as ashmem or DMA(ION) memory leaks.
  ```
  *****************************
  Leaked fd Top 10:
  5000	dmabuf
  3	/dev/pts/0
  2	socket
  1	/dev/dma_heap/system_heap
  1	/dev/kmsg
  1	eventpoll
  1/log/updater/quickfix/log/...
  ```
  For details about the analysis methods, see [Ashmem Leak](#section2825227501) and [ION Leak](#section5493141412410). Upon identifying a leak of these handle types, the corresponding diagnostic information described in those analysis methods will also be printed.
  **[Socket handle leak](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-guidelines#maintenance-and-debugging-information-about-special-handles)**
  1. Since the printed diagnostic information is for the entire device, first search within the log by the process PID or name to view the socket handles occupied by your app.
  2. Check the index node (inode) and the peer process. Communicating processes hold the same inode, and PeerTid generally indicates the PID of the peer process.
  3. Check whether the app code uses APIs like socket() to create socket handles, and check for potential lifecycle leaks.
  **[Pipe handle leak](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-guidelines#maintenance-and-debugging-information-about-special-handles)**
  1. Since the printed diagnostic information is for the entire device, first search within the log by the process PID or name to view the pipe handles occupied by your app.
  2. Check whether the app code uses APIs like pipe() and pipe2() to create pipe handles, and check for potential lifecycle leaks.
  **[Sync file leak](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-guidelines#maintenance-and-debugging-information-about-special-handles)**
  1. Since the printed diagnostic information is for the entire device, first search within the log by the process PID or name to view the sync handles occupied by your app.
  2. The app may have acquired sync file handles using APIs such as OH_NativeImage_AcquireNativeWindowBuffer(). It is essential to strictly follow the official documentation. For example, the documentation for this API explicitly states that it must be used together with OH_NativeImage_ReleaseNativeWindowBuffer(); otherwise, a memory leak will occur. When a fenceFd (that is, the sync file handle) is no longer needed, you must close it.
4. If localization remains difficult after the preliminary analysis, you are advised to enable the system resource leak log option in Developer options and analyze based on the continuous log during scenario reproduction. Once a handle leak is detected, the system hooks the process's system calls (such as pipe() and open()) for 10 minutes to capture call stacks, which are clustered based on identical stacks. Each line in the following example represents a call stack (read from right to left). The number after num indicates how many times this stack was captured, and bt is followed by the specific stack. The stack addresses can be parsed to function names using addr2line.
  ```
  *****************************
  LOGGER_MEMCHECK_FD_STACK_INFO
  pid: 12326
  get stack time: 2024/06/17 19:16:48
  ==============================FdTrack Stack==============================
  Generated by HiviewDFX @OpenHarmony
  ==============================Sorted by num==============================
  num 8272 bt [/system/lib64/libfdleak_tracker.so+0x1fb58] [/system/lib/ld-musl-aarch64.so.1+0x1d3154] [/system/lib/ld-musl-aarch64.so.1+0x148940] [/system/lib64/platformsdk/libuv.so+0x1ab30] [/system/lib64/platformsdk/libuv.so+0x1cbd0] [/system/lib64/module/file/libfs.z.so+0x17109c] [/system/lib64/module/file/libfs.z.so+0x170af4] [/system/lib64/module/file/libfs.z.so+0x1701c8] [/system/lib64/platformsdk/libace_napi.z.so+0x34828] 
  num 3968 bt [/system/lib64/libfdleak_tracker.so+0x1fb58] [/system/lib/ld-musl-aarch64.so.1+0x1d3154] [/system/lib64/platformsdk/libipc_core.z.so+0x4ac64] [/system/lib64/platformsdk/libbackup_kit_inner.z.so+0x532d4] [/system/lib64/platformsdk/libbackup_kit_inner.z.so+0x4f8fc] [/system/lib64/platformsdk/libipc_core.z.so+0x38420] [/system/lib64/platformsdk/libipc_core.z.so+0x4e99c] [/system/lib64/platformsdk/libipc_core.z.so+0x4eb34] [/system/lib64/platformsdk/libipc_core.z.so+0x4edc8] 
  num 3968 bt [/system/lib64/libfdleak_tracker.so+0x1fb58] [/system/lib/ld-musl-aarch64.so.1+0x1d3154] [/system/lib64/platformsdk/libipc_core.z.so+0x4ac64] [/system/lib64/platformsdk/libbackup_kit_inner.z.so+0x532b0] [/system/lib64/platformsdk/libbackup_kit_inner.z.so+0x4f8fc] [/system/lib64/platformsdk/libipc_core.z.so+0x38420] [/system/lib64/platformsdk/libipc_core.z.so+0x4e99c] [/system/lib64/platformsdk/libipc_core.z.so+0x4eb34] [/system/lib64/platformsdk/libipc_core.z.so+0x4edc8]
  ```

1. This counts all handle allocation call stacks within the 10-minute window, without removing those that have already been closed.
2. Stack information is present by default only in the log version. The nolog version does not capture stacks unless the system resource leak log option (under Developer options) is enabled. If stack information is missing, enable this feature to capture it.

#### Analyzing Thread Leaks

After a thread leak is detected in a process, the leak plugin dumps a thread leak log file **[[pid]_thread_leak.txt]** for troubleshooting.

1. The **summary** field in the leak log records the number of threads within the process when the leak was determined. You can assess the severity of the leak for the current process based on this thread count.
  ```
  summary: XXXX
  ```
2. The thread leak details cluster threads by name, listing the top 10 thread names by their count, along with thread start times and other data, to aid in identification and localization.
  - Top 10 leaking threads
    This information provides a preliminary view of the main thread names and their corresponding counts at the time of the leak.
    ```
    Top 10 Thread Name:
    913 process1
    3 gpu-work-client
    2 OS_Actor_402
    1 IPC_11_13795
    1 IPC_12_13796
    1 IPC_13_13797
    ```
  - Thread start times
    This information helps correlate with continuous logs to analyze the cause and scenario of thread creation.
    ```
    ======================================================
    tid	thread_name	start_time(jiffies)
    221	process1	4688297
    240	IPC_3_4318	3081382
    ...
    ...
    ```
3. The log includes thread snapshots of all threads at the sampling moment. Based on the snapshot information, you can determine the state each thread was in at that time (such as waiting for a lock and **__pthread_cond_timedwait**, which indicates the thread is waiting to be woken up).
  ```
  ======================================================
  Result: 0 ( no error )
  Timestamp:2024-06-27 03:45:20.000
  Pid:41897
  Uid:1013
  Process name:process1
  Tid:1527, Name:xxx
  #00 pc 00000000001b6464 /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+192)(98dc7600a0fc62125e291b93ca336154)
  #01 pc 00000000001b8468 /system/lib/ld-musl-aarch64.so.1(__pthread_cond_timedwait+188)(98dc7600a0fc62125e291b93ca336154)
  #02 pc 00000000000c108c /system/lib64/libc++.so(std::__h::condition_variable::wait(std::__h::unique_lock<std::__h::mutex>&)+20)(9cbc937082b3d7412696099dd58f4f78242f9512)
  #03 pc 000000000024654c /system/lib64/platformsdk/xxx.so(mindspore::Worker::WaitUntilActive()+204)(534ce78b66262dc14658c35fa018662f)
  #04 pc 000000000023da14 /system/lib64/platformsdk/xxx.so(mindspore::ActorWorker::RunWithSpin()+256)(534ce78b66262dc14658c35fa018662f)
  #05 pc 000000000023edb0 /system/lib64/platformsdk/xxx.so(void* std::__h::__thread_proxy[abi:v15004]<std::__h::tuple<std::__h::unique_ptr<std::__h::__thread_struct, std::__h::default_delete<std::__h::__thread_struct>>, void (mindspore::ActorWorker::*)(), mindspore::ActorWorker*>>(void*)+60)(534ce78b66262dc14658c35fa018662f)
  #06 pc 00000000001baac0 /system/lib/ld-musl-aarch64.so.1(start+236)(98dc7600a0fc62125e291b93ca336154)
  ```

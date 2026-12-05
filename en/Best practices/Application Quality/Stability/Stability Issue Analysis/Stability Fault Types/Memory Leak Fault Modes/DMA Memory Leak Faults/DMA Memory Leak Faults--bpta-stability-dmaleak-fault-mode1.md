---
title: "DMA Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode1
fileName: bpta-stability-dmaleak-fault-mode1
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > DMA Memory Leak Faults"
updated: "2026-11-23 13:54:11"
---
# DMA Memory Leak Faults

#### Introduction

If an app process uses the **Image** or **ArkWeb** component incorrectly, the DMA memory usage becomes excessively high. In this case, the system determines that a DMA memory leak occurs in the app and manages and controls the app. As a result, the app crashes unexpectedly. This topic describes the common root causes of DMA memory leaks in apps and provides case studies on how to analyze problems in the development and O&M states.

#### Root Cause

DMA memory resources are typically related to services such as image display. The common root causes of DMA memory leaks are as follows:

- Media renderer frame listener not unregistered: When the frame data output of AVPlayer or AVRecorder is used, only the player instance is released when the page exits, and the off('audioFrameAvailable') API is not called to unregister the listener. As a result, the internal buffer queue cannot be released.
- Native object associated with XComponent not destroyed: When XComponent is destroyed in ArkUI, OH_NativeImage_Release() is not called or the associated EGLImage/GraphicBuffer is not released in the destruction callback registered in napi_init.
- PixelMap not released in a timely manner after off-screen rendering or screenshot: After the screenshot or image editing API is called frequently, the newly generated PixelMap object does not call release(). As a result, the DMA memory is stacked.
- Component-level surface creation and destruction not paired: When a Surface or XComponent is dynamically created for video preview or barcode scanning, the Surface or XComponent is not destroyed, or the destruction timing is inappropriate.

#### Problem Analysis

#### Problem Analysis in the O&M State

You can analyze the DMA memory maintenance and debugging information in the logs based on the [problem analysis in the O&M state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section10889164472315) to locate the suspicious service or leak point of the DMA memory leak.

#### Problem Analysis in the Development State

If you confirm that a DMA memory leak occurs in the app, you can use the **Allocation** feature of the Profiler tool in DevEco Studio to monitor the memory usage and distribution of the app and capture the memory allocation stack to locate the leak point. For details, see [Problem Analysis in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section796854014215).

#### Case Analysis

To illustrate how to locate DMA memory leaks, the following describes the problem analysis process in the development and O&M states based on two negative cases: memory leaks caused by excessive cache of the **Image** component and memory leaks caused by improper use of the ArkWeb component.

#### Case 1: Memory Leak Caused by Excessive Cache of the Image Component

In this negative case, an app creates an oversized image resource and does not release it. After detecting a DMA memory leak in the app, the system controls the app in the foreground. As a result, the app crashes.

**Problem analysis in the O&M state:**

If you encounter this issue in the O&M state, perform the following steps for analysis:

1. Subscribe to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events) to receive fault logs related to DMA memory leak in the sandbox.
2. Find the keyword **LOGGER_MEMCHECK_PROC_INFO** in the fault log and read the data as follows:
  ```
  LOGGER_MEMCHECK_PROC_INFO
  MM_DMABUF_INFO
  realtime:	2026/05/23 12:00:37
  Process 	pid     	fd      	size_bytes	ino     	exp_pid 	exp_task_comm	buf_name	exp_name	buf_type	leak_type	ahost-cpid	ahost-iova	ahost-usage	
  xample.dfx_test	28812   	67      	130965504	7899    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
  xample.dfx_test	28812   	69      	130965504	5397    	37152   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-32188836-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
  xample.dfx_test	28812   	71      	130965504	7900    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
  xample.dfx_test	28812   	73      	130965504	7901    	28812   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
  xample.dfx_test	28812   	76      	147456  	7902    	28812   	xample.dfx_test	srcImageSize-192x192-pixelMapSize-192x192-streamsize-5386-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	  	
  xample.dfx_test	28812   	90      	131563520	13452   	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
  xample.dfx_test	28812   	92      	131563520	14509   	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
  xample.dfx_test	28812   	96      	131563520	13453   	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
  ......
  ************ endl ************
  ```
3. It is found that a large number of DMA memory blocks with the size of 130965504 and 131563520 exist in the current memory maintenance and debugging, and these memory blocks occupy more than 5 GB. Therefore, it can be determined that memory leaks occur.
  ```
  Process 	pid     	fd      	size_bytes	ino     	exp_pid 	exp_task_comm	buf_name	exp_name	buf_type	leak_type	ahost-cpid	ahost-iova	ahost-usage	
  xample.dfx_test	28812   	69      	130965504	5397    	37152   	xample.dfx_test	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-32188836-mimetype-png	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0       	
  xample.dfx_test	28812   	77      	131563520	5398    	1428    	allocator_host	srcImageSize-7008x4672-pixelMapSize-7008x4672-streamsize-3422437-mimetype-jpeg	mm_heap_helpers	pixelmap	pixelmap	28812   	0       	0
  ```
4. Based on the **buf_name** and **leak_type** of the DMA memory, it can be determined that a PixelMap memory leak occurs. By matching **buf_name** according to the rules, it can be determined that the leak occurs when [ImageSource is used to decode images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-decoding).
5. The leak point cannot be directly located by using the DMA memory tag. Therefore, you are advised to obtain the DMA memory stack logs by using the [memory stack log obtaining method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section2689241446) and import the memory stack logs to DevEco Studio. For details about how to locate the DMA memory call stack as follows, see [Analyzing Memory Stack Logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section94641340515).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/B5p-S86JSpSmTYEryXHHgw/en-us_image_0000002795564826.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=4774D0D8FCF84FC7571436D1E2313A3906D1B27922910805F23BE7B0172567CC)
6. According to the code analysis, the current app allocates a large amount of DMA memory using the **createImageSource()** function but does not release it. As a result, a DMA memory leak occurs. The code snippet pointed to by the memory call stack is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/6NgCNQ-bQzqHslLHIQlLzw/en-us_image_0000002824004857.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C4415CA1B011560F937B466803E9C2CDC5B76570AED651C96F8DE722FCC3779)

**Problem analysis in the development state:**

For problems in the development state, you can roughly infer the scenario where a DMA memory leak occurs. In this case, you can capture the DMA memory call stack by referring to [Problem Analysis in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section796854014215).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/-3TDZvUNTROfXkjDYhhb9w/en-us_image_0000002824004859.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BA4372740E1509E68654AFBAFEF36360A5DD7D9BBA4EE028169CB1705FC0FA7)

According to the code analysis, the current app allocates a large amount of DMA memory using the **createImageSource()** function but does not release it. As a result, a DMA memory leak occurs. The code snippet pointed to by the memory call stack is shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/bQ8f6skFTM6WQQbbZZ3zTA/en-us_image_0000002795564822.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0FC2EF0D5F398907B686B3F2B9F1B0E29F9E04A1AAFAF786D1F0ADCD337D026)

#### Case 2: Memory Leak Caused by Improper Use of the ArkWeb Component

In this negative case, when an app uses the ArkWeb component for rendering, it continuously allocates large graphics buffers and cyclically imports them to the **Surface** component. As a result, the DMA memory is continuously occupied and cannot be reclaimed. After detecting a DMA memory leak in the app, the system controls the app in the foreground. As a result, the app crashes.

**Problem analysis in the O&M state:**

If you encounter this issue in the O&M state, perform the following steps for analysis:

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), you can receive fault logs related to DMA memory leaks in the sandbox.
2. Find the keyword **LOGGER_MEMCHECK_PROC_INFO** in the fault log and read the data as follows:
  ```
  *****************************
  LOGGER_MEMCHECK_PROC_INFO
  MM_DMABUF_INFO
  realtime:	2026/06/02 21:31:39
  Process 	pid     	fd      	size_bytes	ino     	exp_pid 	exp_task_comm	buf_name	exp_name	buf_type	leak_type	ahost-cpid	ahost-iova	ahost-usage	
  xample.dfx_test	52223   	70      	101122048	24041   	51660   	allocator_host	NULL    	mm_heap_helpers	xcomponent	xcomponent-s-surfaceView	1520    	0       	0       	
  xample.dfx_test	52223   	72      	101122048	22100   	51660   	allocator_host	NULL    	mm_heap_helpers	xcomponent	xcomponent-s-surfaceView	1520    	0       	0       	
  xample.dfx_test	52223   	74      	101122048	23399   	51660   	allocator_host	NULL    	mm_heap_helpers	xcomponent	xcomponent-s-surfaceView	1520    	0       	0       	
  xample.dfx_test	52223   	76      	101122048	23400   	51660   	allocator_host	52223   	mm_heap_helpers	xcomponent	xcomponent-s-surfaceView	1520    	0       	0       	
  xample.dfx_test	52223   	551     	13418496	23460   	1301    	allocator_host	52223   	mm_heap_helpers	last_buffer	web-surface-391	1520    	0       	0       	
  xample.dfx_test	52223   	561     	13418496	23461   	1301    	allocator_host	52223   	mm_heap_helpers	last_buffer	web-surface-356	1520    	0       	0       	
  xample.dfx_test	52223   	563     	13418496	24098   	1301    	allocator_host	52223   	mm_heap_helpers	last_buffer	web-surface-365	1520    	0       	0       	
  xample.dfx_test	52223   	573     	13418496	24103   	1301    	allocator_host	52223   	mm_heap_helpers	last_buffer	web-surface-392	1520    	0       	0       	
  xample.dfx_test	52223   	575     	13418496	24104   	1301    	allocator_host	52223   	mm_heap_helpers	last_buffer	web-surface-390	1520    	0       	0       	
  xample.dfx_test	52223   	579     	13418496	23464   	1301    	allocator_host	52223   	mm_heap_helpers	last_buffer	web-surface-383	1520    	0       	0       	
  xample.dfx_test	52223   	595     	13418496	23465   	1301    	allocator_host	52223   	mm_heap_helpers	last_buffer	web-surface-401	1520    	0       	0       	
  xample.dfx_test	52223   	597     	13418496	23466   	1301    	allocator_host	NULL    	mm_heap_helpers	last_buffer	web-surface-329	1520    	0       	0       	
  ************ endl ************
  ```
3. It is found that a large number of DMA memory blocks with the size of 101122048 and 13418496 exist in the current memory maintenance and debugging, and these memory blocks occupy more than 2.5 GB. Therefore, it can be determined that memory leaks occur.
  ```
  Process 	pid     	fd      	size_bytes	ino     	exp_pid 	exp_task_comm	buf_name	exp_name	buf_type	leak_type	ahost-cpid	ahost-iova	ahost-usage	
  xample.dfx_test	52223   	102     	101122048	5702    	51660   	allocator_host	NULL    	mm_heap_helpers	xcomponent	xcomponent-s-surfaceView	1520    	0       	0  	
  xample.dfx_test	52223   	597     	13418496	23466   	1301    	allocator_host	NULL    	mm_heap_helpers	last_buffer	web-surface-329	1520    	0       	0
  ```
4. Based on the **buf_name** and **leak_type** of the DMA memory and the DMA naming rules, it is determined that the ArkWeb component has a memory leak. You can then check the services that use the ArkWeb component to locate the DMA memory leak point.
5. After obtaining the memory call stack using the [method for obtaining memory stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section2689241446), find the suspicious memory block and its call stack by [analyzing the memory stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section94641340515), as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/xsbAzCAeTJadIzij1jYtvQ/en-us_image_0000002795564824.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=74B71E63A532EE2DEAE64F0FD17274ABA3026BA26F0D21F264BA3AAF3C5EB61B)
6. According to the code analysis, the app uses the **RequestBufferBySurfaceId()** function to obtain the surface ID related to the ArkWeb component delivered by the JS layer, and allocates five ultra-large buffers with dimensions of 5000 × 5000. These buffers are then cyclically imported to the **Surface** component for rendering. As a result, the overall DMA memory usage of the app increases sharply and cannot fall back. The code snippet pointed to by the memory call stack is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/vWBcJrCWQmqzooB_Mu5n8Q/en-us_image_0000002795404880.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7BEDB0F9C401B3DA546B062A491EE613DF4CB38374047547ADC0197BEED1E1A)

**Problem analysis in the development state:**

For problems in the development state, if you can roughly infer the scenario where the leak occurs and find that the DMA memory in the current allocation increases the fastest during problem reproduction, you can capture the DMA memory call stack as follows by referring to [Problem Analysis in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section796854014215):

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/C_czPkKISIilhvg3XUgM0A/en-us_image_0000002824004861.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D666DFE093526121DAE12CEED8E78F377F46DE5376F4E4613636ACDA4242F783)

According to the code analysis, the app uses the **RequestBufferBySurfaceId()** function to obtain the surface ID related to the ArkWeb component delivered by the JS layer, and allocates five ultra-large buffers with dimensions of 5000 × 5000. These buffers are then cyclically imported to the **Surface** component for rendering. As a result, the overall DMA memory usage of the app increases sharply and cannot fall back. The code snippet pointed to by the memory call stack is shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/MP_QMoNmSSySkhwXxTnw2w/en-us_image_0000002824004853.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC85E537AA21D90B736100AFA289CFE191902472147388A4C3222A2337FA2FC3)

#### Handling Suggestions

#### Image Component Leaks or Too Many Caches

1. Ensure that image resource objects are explicitly released.
2. Unbind old resources before switching images.
3. Implement an image cache policy with an upper limit.
4. Avoid static or long-lived objects holding images.

#### ArkWeb Component Leaks

1. Avoid storing ArkWeb instances directly in global variables, global maps, or singleton containers. It is recommended to use WeakRef weak references for storage.
2. If an event callback is registered for the Web component, unbind the listener before destruction. The closure implicitly holds the Web object, blocking GC and kernel destruction.
3. Promptly clear obsolete web references from the route/page cache list to prevent them from being long-term mounted in the page stack.

#### Memory Allocated by Using the NDK API of Surface Is Not Released

The following APIs must be used in pairs:

1. OH_NativeWindow_NativeWindowRequestBuffer() and OH_NativeWindow_NativeWindowFlushBuffer() must be used in pairs.
2. If OH_NativeWindow_NativeWindowFlushBuffer() fails to be executed, you can use OH_NativeWindow_NativeWindowAbortBuffer() in the exception handling process to return the allocated buffer to the buffer queue.
3. OH_NativeBuffer_Alloc() and OH_NativeBuffer_Unreference() must be used in pairs.

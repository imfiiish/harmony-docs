---
title: "GPU Memory Leak Faults in Single-App Self-Rendering"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gpuleak-self-rendering-fault-mode
fileName: bpta-stability-gpuleak-self-rendering-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > GPU Memory Leak Faults"
updated: "2026-11-23 13:54:12"
---
# GPU Memory Leak Faults in Single-App Self-Rendering

#### Introduction

This topic describes the main root causes of GPU memory leaks in app self-rendering scenarios and provides case studies on how to analyze problems in the development and O&M states.

#### Root Cause

GPU memory leak in single-app self-rendering occurs when an app does not release GPU memory resources (such as textures, buffers, and images) in a timely manner during self-rendering. As a result, the app continuously occupies the memory and the system cannot reclaim it. This triggers the system control mechanism, causing the app process to crash in the foreground or undergo a cold start.

The common causes of GPU memory leaks during app self-rendering are as follows:

- Vulkan memory allocation and deallocation are not paired: vkAllocateMemory()/vkFreeMemory().
- OpenGLES memory allocation and deallocation are not paired:
  - Image creation and destruction: eglCreateImageKHR()/eglDestroyImageKHR().
  - Buffer creation and destruction: glGenBuffers()/glDeleteBuffers().
- OpenCL memory allocation and deallocation are not paired:
  - Image creation and destruction: clCreateImage()/clReleaseMemObject().
  - Buffer creation and destruction: clCreateBuffer()/clReleaseMemObject().

#### Problem Analysis

#### Problem Analysis in the O&M State

You can locate the root cause of the fault log based on the [problem method in the O&M state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gpuleak-fault-mode-overreview#section1045562816), and then locate the specific level-2 root cause of the GPU memory leak. If you have obtained the GPU memory stack log using the [memory stack log obtaining method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gpuleak-fault-mode-overreview#section2689241446), you can further locate the memory leak point based on the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gpuleak-fault-mode-overreview#section94641340515).

#### Problem Analysis in the Development State

If a GPU memory leak occurs in an app, you can locate the leak point based on the [problem analysis method in the development state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gpuleak-fault-mode-overreview#section6388155112816).

#### Case Analysis

#### Case 1: Vulkan Memory Allocation and Deallocation Are Not Paired

This case simulates a scenario where the Vulkan memory is too large and a GPU leak occurs. The system manages and controls the app, causing the app to exit unexpectedly.

**Problem analysis in the O&M state**

- By subscribing to resource leak events, you can receive basic GPU memory maintenance and debugging logs in the sandbox. For details, see the GPU/GPU_RS memory leak maintenance and debugging information in Log Specifications of ashmem/ION/GPU/GPU_RS Memory Leaks.
- Find the keyword LOGGER_MEMCHECK_PROC_INFO in the fault log and read the data as follows:
  ```
  LOGGER_MEMCHECK_PROC_INFO
  ctx_141      14981      14981 used summary:2064384000 grow:0 driver:700416 kmd:671744 jit:0 map:12 0 0
  com.example.dfx_test
  Total U(device): 216329800
  Total A(device): 271974400
  Total P(device): 0
  Total U(host): 13404608
  Total A(host): 14221312
  Total P(host): 0
  C: vulkan default device : 4976200
  C: vulkan image : 209715200
  C: vulkan hebc header : 1638400
  C: cq memory(not in total memory) : 819200
  C: vulkan default device (Total memory: 4976200)
    1:                  200 / 200
    6:                  400 / 16000
    7:                  600 / 38400
    8:                  200 / 32000
    9:                  200 / 89600
   11:                  200 / 204800
   13:                  200 / 1318400
   15:                  200 / 3276800
  
  C: vulkan image (Total memory: 2097152000)
   21:                  200 / 2097152000
  
  C: vulkan hebc header (Total memory: 1638400)
   14:                  200 / 1638400
  
  C: cq memory(not in total memory) (Total memory: 819200)
   13:                  200 / 819200
  
  C: vulkan external memory(not in total memory) (Total memory: 0)
   (empty)
  
  C: host default memory (Total memory: 1473600)
    5:                  400 / 6400
    6:                  600 / 25600
    7:                  400 / 32000
    8:                 1200 / 185600
    9:                 1200 / 384000
   10:                  200 / 102400
   11:                  600 / 737600
  
  C: host internal memory (Total memory: 11574208)
    5:                  400 / 6400
    7:                10498 / 1007808
    8:                  200 / 38400
    9:                 2600 / 832000
   10:                  600 / 523200
   11:                 1000 / 1552000
   16:                  200 / 7614400
  
  C: host vulkan shadermodule (Total memory: 0)
   (empty)
  
  C: host vulkan imageinfo (Total memory: 153600)
    9:                  200 / 51200
   10:                  200 / 102400
  ......
  ```
- According to the preceding log, the total GPU memory usage of the vulkan image channel is 2,097,152,000 bytes, which is the GPU memory leak point.
  ```
  C: vulkan image (Total memory: 2097152000)
   21:                  200 / 2097152000
  ```
  "21: 200 / 2097152000" indicates that the app has allocated GPU memory of 2^20 to 2^21 bytes for 200 times, and the total memory usage is 2,097,152,000 bytes. You can identify the leak point based on application scenarios and texture allocation sizes (Vulkan is mainly used for texture rendering).
- After obtaining the memory call stack by referring to the method of obtaining memory stack logs, you can perform further analysis based on the memory stack log analysis method.
  - Click the Open File button in position 1 in the following figure to import the memory stack logs.
  - Based on the preceding analysis, the GPU memory of the Vulkan type leaks. Therefore, select the Vulkan lane, as shown in position 2 in the following figure.
  - Click Call Trees in position 3 to view the memory allocation call stack.
  - Click Created & Existing in position 4 to filter the memory that has been allocated but not released and its call stack.
  - Find the memory that fails to be allocated and its call stack, as shown in positions 5 and 6 in the following figure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/Bkr2CZUrR3O2HP9RRGc7Fg/en-us_image_0000002823964699.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=59BFEF9559FF358194D4204F1805302B002F29238A0E78ADC68077ED7408D0F7)
  - According to the ArkTS stack analysis, after the GPU-Leak-Vulkan-Sync button is clicked, the app allocates GPU memory once and does not release it.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/rpGubxcsT6u5f7hMzbwHQA/en-us_image_0000002824004675.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=32AC951248E607713362D7FE4E6EA215FEC99CB1BD2B51EDEE85E3FEEA0D6E66)
  - Based on the native call stack, locate LeakMemoryGPUvkAllocateMemorySync(). The leak occurs because a large amount of GPU memory is dynamically allocated in VulkanImageExample mode but is not proactively released.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/TRYPwH5NS3ye_d1gwBN04A/en-us_image_0000002824004679.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=7872E6F7839E1E9243805C92B2C2E46735C1C3ECB050606410054E370FA5E055)

**Problem analysis in the development state**

- If an app crashes during debugging, you can find the log component in DevEco Studio, as shown in position 1 in the following figure. Then, click AppKilled (position 2). Click 3 to select the app process name and filter out the historical exit causes of the app. As shown in position 4, the cause of the last crash is ResourceLeak:Gpu Leak, indicating that a GPU memory leak occurs during app debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/Qh95iPU9Q3Ccl713sBCXpA/en-us_image_0000002824004673.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=32446EDAD04658EE1FAF122A0B027D0A6840C431BCF34222E1B57447283CDDE0)

- After confirming that the problem is a GPU memory leak, you can use the Allocation feature of the Profiler tool in DevEco Studio for analysis. For details, see Memory Analysis: Allocation.
- Before capturing the GPU memory allocation trend, add the filter Graphic Memory lane and then start recording.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/yRCTE32ATAeZma_ygCsL7Q/en-us_image_0000002795564640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1249295040E0C220605E95F575F819F192DF3E33BE4357CCC55AA89B6AA77FC)
- During the recording, you can continuously reproduce the suspected memory leak scenario.
- After the recording is complete, select the Vulkan lane in Graphic Memory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/QYh9gw_nSuycowQxv67_Mw/en-us_image_0000002795564638.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=58FF1AC4ABA5416C11FFB352B1F35A2926FA297148D5EFB8B53FB72BB51382C1)
- Click Call Trees in position 1 and filter Created & Existing in position 2 to find the memory block that is abnormally allocated and its memory allocation call stack. The memory allocation call stack is shown in position 3 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/SQSVaylKSnuoo3AG_223PQ/en-us_image_0000002823964693.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BE65F4720330E9914E70BD4C91C2A2857747FBDD3D734348898DA8486E7288C)
- According to the ArkTS stack analysis, after the GPU-Leak-Vulkan-Sync button is clicked, the app allocates GPU memory once and does not release it.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/2IiKSlCKQxSkPPGJK2qz2g/en-us_image_0000002795564646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F079D307E385EDAD37925ED9CAC7BF4F07B5A9F8265BB9051EBEDBEE4C91BA0)
- Based on the native call stack, locate LeakMemoryGPUvkAllocateMemorySync(). The leak occurs because a large amount of GPU memory is dynamically allocated in VulkanImageExample mode but is not proactively released.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/eK02YQULS8i8J9yxRoM9tQ/en-us_image_0000002795404702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=396801B8E2A83C9B1607C3A6AD26D14A23FD439D3410D8E5C8D8EE69924AACF9)

#### Prevention Suggestions

1. Enforce the "construction-destruction" symmetry principle
  - Each Create/Allocate call must have only one corresponding Destroy(), Release(), or Free() call in the same logical module or clear responsibility chain.
  - You are advised to use RAII (resource acquisition/initialization) wrapper classes (such as C++ smart pointers or custom destructors) to bind the resource lifecycle to the object scope, ensuring that resources are automatically released upon abnormal exit.
2. Forcibly clear error processing paths
  - For all initialization operations (such as binding and enqueuing) performed after resource allocation, if subsequent steps fail, complete resource release operations must be performed in the error handling branch.
  - Use the goto cleanup unified cleanup mode or the built-in defer (such as Go) and finally (such as Java) mechanisms of the language to avoid omissions.
3. Ensure that the following APIs are paired:
  - Vulkan memory allocation and deallocation pairing: vkAllocateMemory()/vkFreeMemory()
  - OpenGLES memory allocation and deallocation pairing:
    - Image creation and destruction pairing: eglCreateImageKHR()/eglDestroyImageKHR()
    - Buffer creation and destruction pairing: glGenBuffers()/glDeleteBuffers()
  - OpenCL memory allocation and deallocation pairing:
    - Image creation and destruction pairing: clCreateImage()/clReleaseMemObject()
    - Buffer creation and destruction pairing: clCreateBuffer()/clReleaseMemObject()

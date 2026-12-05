---
title: "Memory Out-of-Bounds Access"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-memory-overflow-fault-mode
fileName: bpta-stability-memory-overflow-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Out-of-Bounds Address Fault Types"
updated: "2026-11-23 13:53:47"
---
# Memory Out-of-Bounds Access

Both heap and stack memory objects have a specific valid address range. An index calculation error may cause the program to read or write an address outside the object boundary, resulting in out-of-bounds memory access, data exceptions, or app crashes. After detection is enabled, information such as the abnormal address, access size, and call stack can be recorded during out-of-bounds access.

Based on typical cases of Hardware-assisted AddressSanitizer (HWASan), AddressSanitizer (ASan), and GWP-ASan Will Provide Allocation SANity (GWP-ASan), this topic describes the log characteristics and locating methods about heap and stack memory out-of-bounds access, including:

- HWASan for Heap Memory Out-of-Bounds Access
- ASan for Heap Memory Out-of-Bounds Access
- GWP-ASan for Heap Memory Out-of-Bounds Access
- HWASan for Stack Memory Out-of-Bounds Access
- ASan for Stack Memory Out-of-Bounds Access

#### HWASan for Heap Memory Out-of-Bounds Access

#### Root Cause

Heap memory out-of-bounds access usually refers to the code accessing an area beyond the boundary of the requested memory block on the heap, including upper and lower out-of-bounds access. The essence of this type of problem is that a program requests a heap memory segment, but later accesses it beyond the valid range of the heap object due to errors in subscript, offset, length, or object size calculation. After [HWASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hwasan#section38898177587) for an app, the pointer and memory tags are verified during runtime. Once the access crosses the heap object boundary, the app exits due to a tag-mismatch exception.

#### Problem Analysis

The possible causes are as follows:

1. The size of the requested memory does not match the size of the actual use.
2. The array subscript, offset, and loop boundary are incorrectly calculated.
3. The length parameter passed to APIs such as memcpy(), memmove(), memset(), and strcpy() is incorrect.

Analysis process:

1. Check the key error fields in the HWASan log to determine the fault type. Check whether information such as **heap-buffer-overflow** exists. If the log contains "Cause: heap-buffer-overflow", the problem can be preliminarily determined as out-of-bounds access to the heap memory. In addition, check fields such as **READ/WRITE of size** to determine whether the exception is out-of-bounds read or write.
2. Analyze information such as "is located X bytes to the right/left of Y-byte region" in the log to determine whether the out-of-bounds access occurs on the left or right boundary of the object and confirm the size of the out-of-bounds access. Due to the HWASan determination mechanism, if the size exceeds 1000, the use-after-free problem is suspected first.
3. Analyze the error stack and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the allocation stack to determine which function is used to request the heap object. Based on the requested size and usage mode, further determine the cause of the out-of-bounds access.
5. If the root cause still cannot be located after steps 1 to 4 are performed and the allocation stack is not associated with the error stack, check whether the ring buffer is full. HWASan depends on the ring buffer to record the allocation stack. If **malloc()** or **free()** is called frequently, the ring buffer may be full and historical records are overwritten. You are advised to change the upper limit of the ring buffer and reproduce the pressure test.

#### Keywords

Pay attention to fields such as **heap-buffer-overflow**, **READ/WRITE**, and **right of/left** to determine the fault type, access type (read/write), and out-of-bounds direction. After confirming that the heap memory is accessed out of bounds, analyze the call stack frame code on the service side first.

#### Case Analysis

**Case 1**: upper out-of-bounds access in the heap memory due to the lack of a terminator in the character string

**Symptom**

When HWASan detection is triggered during app running, the app exits unexpectedly and an HWASan fault log is generated. The fault log shows that heap-buffer-overflow out-of-bounds read occurs.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log contains "Cause: heap-buffer-overflow" and shows that the current exception is "READ of size 1". Therefore, it can be preliminarily determined that the problem is heap memory out-of-bounds read.
  ```
  Module name:XXXXX
  Version:6.0.0.735
  Pid:18212
  Uid:20020052
  Reason:heap-buffer-overflow
  ==appspawn==18212==ERROR: HWAddressSanitizer: tag-mismatch on address 0x000100f466e1 at pc 0x005a430f9d38
  READ of size 1 at 0x000100f466e1 tags: f9/01(f9) (ptr/mem) in thread 18310
      #0 0x5a430f9d38  (/lib/ld-musl-aarch64-asan.so.1+0x19ed38) (BuildId: c6e182d3bbb6f96e51d042120532d4b3)
      #1 0x5ab5d88f0c  (/data/storage/el1/bundle/com.huawei.hmos.photobrowser/browserlibrary/libs/arm64/libHuaweiImageEditor.so+0x5c8f0c) (BuildId: 69576485bdb7e5e28f6ce1245c8e137b168b5828)
      #2 0x5ab5b1a0ac  (/data/storage/el1/bundle/com.huawei.hmos.photobrowser/browserlibrary/libs/arm64/libHuaweiImageEditor.so+0x35a0ac) (BuildId: 69576485bdb7e5e28f6ce1245c8e137b168b5828)
      ...
  
  [0x000100f466e0,0x000100f46700) is a small allocated heap chunk; size: 32 offset: 1, Allocated By 18310
  Currently allocated here:
      #0 0x5a4446b970  (/system/asan/lib64/libclang_rt.hwasan.so+0x2b970) (BuildId: a2031fbf7d31e0be7d1e53fa375bc405637a720b)
      #1 0x5ab5b1a0ac  (/data/storage/el1/bundle/com.huawei.hmos.photobrowser/browserlibrary/libs/arm64/libHuaweiImageEditor.so+0x45a0ac) (BuildId: 69576485bdb7e5e28f6ce1245c8e137b168b5828)
      ...
  Cause: heap-buffer-overflow
  0x000100f466e1 is located 0 bytes to the right of 1-byte region [0x000100f466e0,0x000100f466e1)
  allocated here:
      #0 0x5a4446b970  (/system/asan/lib64/libclang_rt.hwasan.so+0x2b970) (BuildId: a2031fbf7d31e0be7d1e53fa375bc405637a720b)
      #1 0x5ab5b1a0ac  (/data/storage/el1/bundle/com.huawei.hmos.photobrowser/browserlibrary/libs/arm64/libHuaweiImageEditor.so+0x45a0ac) (BuildId: 69576485bdb7e5e28f6ce1245c8e137b168b5828)
      ...
  ```
2. Analyze the out-of-bounds boundary information to determine the out-of-bounds features.
  Evidence 2: The information indicates that the exception is an upper out-of-bounds access exception and just crosses the boundary of the requested memory.
  ```
  Cause: heap-buffer-overflow
  0x000100f466e1 is located 0 bytes to the right of 1-byte region [0x000100f466e0,0x000100f466e1)
  ```
  The out-of-bounds address is located outside the right boundary of the 1-byte heap area [0x000100f466e0,0x000100f466e1), indicating that the code continues to access backward when reading a small heap object, eventually triggering HWASan detection.
3. Analyze the error stack to determine the location where the error is triggered.
  Evidence 3:
  ```
  ==appspawn==18212==ERROR: HWAddressSanitizer: tag-mismatch on address 0x000100f466e1 at pc 0x005a430f9d38
  READ of size 1 at 0x000100f466e1 tags: f9/01(f9) (ptr/mem) in thread 18310
      #0 0x5a430f9d38  (/lib/ld-musl-aarch64-asan.so.1+0x19ed38) (BuildId: c6e182d3bbb6f96e51d042120532d4b3)
      #1 0x5ab5d88f0c  (/data/storage/el1/bundle/com.huawei.hmos.photobrowser/browserlibrary/libs/arm64/libHuaweiImageEditor.so+0x5c8f0c) (BuildId: 69576485bdb7e5e28f6ce1245c8e137b168b5828)
  ```
  Use llvm-addr2line to parse the first service stack (except the system library) in the error stack and locate the specific code line. The command is as follows. For details about how to use llvm-addr2line, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  llvm-addr2line -Cfpie /data/storage/el1/bundle/com.huawei.hmos.photobrowser/browserlibrary/libs/arm64/libHuaweiImageEditor.so 0x5c8f0c
  ```
  The following figure shows the code after parsing. Out-of-bounds access occurs at position 1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/Fcz4qmnzS5qoE28mzWOBug/en-us_image_0000002795564306.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=E79690F75407E517401C1E0B876BB628E2D66B2A574B3ED1B70FA3E66542934D)
  The app passes **imageValue.data** to the **atoi()** process. **atoi()** is an API based on C string semantics. It continuously traverses the string in a loop until it encounters a non-digit character or '\0'. Therefore, if the input data does not end with **'\0'**, **atoi()** will continue to read backward, which may cause out-of-bounds access. It is preliminarily suspected that this problem may be related to the lack of a terminator in the string. Further tracing of the data source revealed that **imageValue.data** was assigned a value by reference at position 2. Therefore, it is necessary to further analyze the process of assigning a value to **imageValue.data** in the **OH_PictureMetadata_GetProperty()** API.
4. Analyze the allocation stack to further determine the cause of the out-of-bounds access.
  Evidence 4:
  ```
  Cause: heap-buffer-overflow
  0x000100f466e1 is located 0 bytes to the right of 1-byte region [0x000100f466e0,0x000100f466e1)
  allocated here:
      #0 0x5a4446b970  (/system/asan/lib64/libclang_rt.hwasan.so+0x2b970) (BuildId: a2031fbf7d31e0be7d1e53fa375bc405637a720b)
      #1 0x5ab5b1a0ac  (/data/storage/el1/bundle/com.huawei.hmos.photobrowser/browserlibrary/libs/arm64/libHuaweiImageEditor.so+0x45a0ac) (BuildId: 69576485bdb7e5e28f6ce1245c8e137b168b5828)
  ```
  Parse allocation stack #1 and locate the specific service code line, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/kPUAaIqwTNCSgQOyYaMR8w/en-us_image_0000002824004337.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF96F39C27749EF6F8895BDF26082A39B169199976A92FA8C83BDA7C0C21E1D7)
  According to the source code, the **value** variable passed in position 1 is obtained through copying via **memcpy_s()** in position 2. The **source** parameter is a string pointer, which actually contains the end-of-string terminator **'\0'**. However, **source_size** directly uses **val.size()**, which only counts the length of valid characters and does not include the terminator **'\0'**. Therefore, the string returned by the callback does not explicitly contain the terminator **'\0'**. As a result, the string is processed as a C string, leading to upper out-of-bounds access in the heap memory.

**Conclusion and summary**

The root cause of this problem is that the string returned by **OH_PictureMetadata_GetProperty()** does not end with the terminator **'\0'**. However, the caller passes the string to the **atoi()** function as a C string. As a result, the **atoi()** function continuously reads data backwards, leading to out-of-bounds read in the heap memory.

**Handling suggestions**

The **atoi()** function is a dangerous function. For data obtained through external APIs, you should verify the data, such as checking whether the data length is valid, whether the data ends with the terminator **'\0'**, and whether the data is a numeric string. This prevents unverified data from being directly passed to APIs that depend on C strings, such as **atoi()**, **strlen()**, and **strcmp()**.

**Case 2**: upper out-of-bounds access in the heap memory due to buffer boundary not verified

**Symptom**

When HWASan detection is triggered during app running, the app exits unexpectedly and an HWASan fault log is generated. The fault log shows that heap-buffer-overflow out-of-bounds write occurs.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log contains "Cause: heap-buffer-overflow" and shows that the current exception is "WRITE of size 1". Therefore, it can be preliminarily determined that the problem is heap memory out-of-bounds write.
  ```
  Module name:com.example.sanitzerdemo
  Version:1.0.0
  Pid:59315
  Uid:20020225
  Reason:heap-buffer-overflow
  ==appspawn==59315==ERROR: HWAddressSanitizer: tag-mismatch on address 0x00010065518a at pc 0x00622e54fc9c
  WRITE of size 1 at 0x00010065518a tags: 06/0a(06) (ptr/mem) in thread 59315
      #0 0x622e54fc9c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xfc9c) (BuildId: e3e597aa173012c654732b13c047067e1886992b)
      #1 0x622e54fb74  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xfb74) (BuildId: e3e597aa173012c654732b13c047067e1886992b)
      #2 0x622e5503bc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x103bc) (BuildId: e3e597aa173012c654732b13c047067e1886992b)
      #3 0x6210072e54  (/system/lib64/platformsdk/libace_napi.z.so+0x72e54) (BuildId: 1b237bc53a63dae13a2b44989f68017a)
  
  [0x000100655180,0x0001006551a0) is a small allocated heap chunk; size: 32 offset: 10, Allocated By 59315
  
  Cause: heap-buffer-overflow
  0x00010065518a is located 0 bytes to the right of 10-byte region [0x000100655180,0x00010065518a)
  allocated here:
      #0 0x617fbe4a94  (/system/lib64/libclang_rt.hwasan.so+0x24a94) (BuildId: 0e5c342d2c6f83688605941d1eb2b8b10d075263)
      #1 0x622e54fb08  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xfb08) (BuildId: e3e597aa173012c654732b13c047067e1886992b)
      #2 0x622e5503bc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x103bc) (BuildId: e3e597aa173012c654732b13c047067e1886992b)
      #3 0x6210072e54  (/system/lib64/platformsdk/libace_napi.z.so+0x72e54) (BuildId: 1b237bc53a63dae13a2b44989f68017a)
  ```
2. Analyze the out-of-bounds boundary information to determine the out-of-bounds features.
  Evidence 2: The information indicates that the abnormal address is exactly outside the right boundary of the requested memory, which is a typical case of "just crossing the boundary" for out-of-bounds write. The size of this memory block is 10 bytes.
  ```
  Cause: heap-buffer-overflow
  0x00010065518a is located 0 bytes to the right of 10-byte region [0x000100655180,0x00010065518a)
  ```
3. Analyze the error stack to determine the location where the error is triggered.
  Evidence 3: Parse the call stack and locate the specific service code line, as shown in the following figure. Out-of-bounds access occurs at position 1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/5V0VU0WPTYmUaNUMC1sbkg/en-us_image_0000002795564304.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2577793AEED58893AF6C52EC47DE36A204BDA6F7CC671B455F1A92B224B7E50)
  The **Append()** function directly writes characters to **buffer_[length]** and then increments the length. This is obviously a risky operation. If the length exceeds the buffer size, out-of-bounds write occurs.

**Conclusion and summary**

The root cause of this problem is that no verification is performed when the string is written. When the length exceeds the buffer size, characters are still appended.

**Handling suggestions**

When writing a string, add boundary verification to ensure that the length of the string to be written does not exceed the size of the target buffer.

**Case 3**: stack not on site due to full ring buffer

**Symptom**

Analyze the existing stack. The root cause cannot be determined, and the stack is not the first site.

**Problem analysis**

Evidence 1:

```
Module name:xxxx
Version:5.1.5.353
Pid:24864
Uid:20020042
Reason:heap-buffer-overflow
==appspawn==24864==ERROR: HWAddressSanitizer: tag-mismatch on address 0x000600146000 at pc 0x00599f120840
READ of size 8 at 0x000600146000 tags: df/40 (ptr/mem) in thread 24864
#0 0x599f120840  (/data/storage/el1/bundle/arkwebcore_asan/libs/arm64//libarkweb_engine.so+0x7ae0840) (BuildId: 3dc2d56f0c958c088f6ef139a6a3e3953e8b814b)
#1 0x599fa894d0  (/data/storage/el1/bundle/arkwebcore_asan/libs/arm64//libarkweb_engine.so+0x84494d0) (BuildId: 3dc2d56f0c958c088f6ef139a6a3e3953e8b814b)
#2 0x599f5d1eec  (/data/storage/el1/bundle/arkwebcore_asan/libs/arm64//libarkweb_engine.so+0x7f91eec) (BuildId: 3dc2d56f0c958c088f6ef139a6a3e3953e8b814b)
 
[0x000600146000,0x0006001460c0) is a small unallocated heap chunk; size: 192 offset: 0, Allocated By 25010
Searched 1086630 records, find 0 with same addr 0x000600146000

Cause: heap-buffer-overflow
0x000600146000 is located 9216 bytes to the left of 168-byte region [0x000600148400,0x0006001484a8)
allocated here:
#0 0x595ec6b03c  (/system/asan/lib64/libclang_rt.hwasan.so+0x2b03c) (BuildId: 85ec92e5c808b63464374c75fb5f422d1fcabbac): 
#1 0x599a6a62f4  (/data/storage/el1/bundle/arkwebcore_asan/libs/arm64//libarkweb_engine.so+0x30662f4) (BuildId: 3dc2d56f0c958c088f6ef139a6a3e3953e8b814b)
#2 0x599a6a619c  (/data/storage/el1/bundle/arkwebcore_asan/libs/arm64//libarkweb_engine.so+0x306619c) (BuildId: 3dc2d56f0c958c088f6ef139a6a3e3953e8b814b)
 
Thread: T0 0x005a00002000 stack: [0x007fa37a6000,0x007fa3fa5000) sz: 8384512 tls: [0x00595dc6b290,0x00595dc6ba18) rb:(1023000/1023000) records(25065821/o:0) tid: 24864
Thread: T1 0x005a00006000 stack: [0x00598926f000,0x00598946f720) sz: 2098976 tls: [0x00598946f720,0x005989487a29) rb:(0/1023) records(0/o:0) tid: 24876
Thread: T2 0x005a0000a000 stack: [0x00598926f000,0x00598946f720) sz: 2098976 tls: [0x00598946f720,0x005989487a29) rb:(2/1023) records(2/o:0) tid: 24876
...
Thread: T68 0x005a00112000 stack: [0x0059b5851000,0x0059b5a51e80) sz: 2100864 tls: [0x0059b5a51e80,0x0059b5a6c8a1) rb:(1023/1023) records(71212/o:0) tid: 25010
```

After the stack analysis of the logs, it is found that the root cause cannot be located by following steps 1 to 4. The call stack is not the onsite stack. You can further analyze the ring buffer usage of related threads. The ring buffer is used to record historical information such as recent heap memory allocation and release of threads. When the ring buffer is full, new records overwrite earlier records. The exception in this case involves the main thread (tid:24864) and child thread (tid:25010). The ring buffer status of the two threads is as follows:

```
Thread: T0 0x005a00002000 stack: [0x007fa37a6000,0x007fa3fa5000) sz: 8384512 tls: [0x00595dc6b290,0x00595dc6ba18) rb:(1023000/1023000) records(25065821/o:0) tid: 24864
Thread: T68 0x005a00112000 stack: [0x0059b5851000,0x0059b5a51e80) sz: 2100864 tls: [0x0059b5a51e80,0x0059b5a6c8a1) rb:(1023/1023) records(71212/o:0) tid: 25010
```

The ring buffer usage of the main thread and child thread is **1023000/1023000** and **1023/1023**, respectively, which have reached the upper limit. This indicates that the ring buffers of the two threads are full. In the preceding information, **rb** is in the format of "Number of currently occupied entries/Upper limit of the capacity", indicating the usage of the ring buffer. **records** indicates the total number of memory operations recorded by the thread and can be used as the reference upper limit of the actual required ring buffer capacity.

If the value of **records** significantly exceeds the upper limit of the ring buffer, new data has overwritten the allocation stack records in the ring buffer for multiple times during the running process. As a result, the historical allocation stack may be lost. In this case, the number of main thread records reaches 25,065,821, and the number of child thread records reaches 71,212, both of which are far greater than the respective ring buffer capacities (1,023,000 and 1,023). This indicates that the recorded stack may have been overwritten.

**Conclusion and summary**

HWASan depends on the ring buffer to record the memory allocation stack and error stack. In high-frequency **malloc()**/**free()** call or high-concurrency scenarios, the ring buffer may be quickly filled and historical records are overwritten. As a result, the historical stack information is lost, and the call stack is not the onsite stack, affecting fault locating.

**Handling suggestions**

You can set the **heap_history_size** and **heap_history_size_main_thread** parameters in the **app.json5** file to increase the ring buffer capacity and reproduce the problem through a pressure test. The sample code is as follows:

```
{
  "app": {
    "appEnvironments": [
      {
        "name": "HWASAN_OPTIONS",
        "value": "heap_history_size=10230 heap_history_size_main_thread=10230000"
      },
    ],
    ...
  }
}
```

The parameters are described as follows.

| Parameter | Default Value | Mandatory | Description |
| --- | --- | --- | --- |
| heap_history_size | 1023 | No | Ring buffer capacity of each thread for storing its heap memory deallocation records. |
| heap_history_size_main_thread | 102300 | No | Ring buffer capacity of the main thread for storing its heap memory deallocation records. |

#### ASan for Heap Memory Out-of-Bounds Access

#### Root Cause

After [ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-asan#section111599216114) for an app, redzones are inserted before and after heap objects, and shadow memory is used to mark whether the app memory is accessible. When the program accesses the redzone outside the heap object boundary, ASan detects invalid access and reports a heap-buffer-overflow error. The app process usually terminates and exits.

#### Problem Analysis

The possible causes are as follows:

1. The size of the requested memory does not match the size of the actual use.
2. The array subscript, offset, and loop boundary are incorrectly calculated.
3. The length parameter passed to APIs such as memcpy(), memmove(), memset(), and strcpy() is incorrect.

The analysis process is as follows:

1. Check the key error fields in the ASan log to determine the fault type. Check whether information such as **heap-buffer-overflow** exists. If the log contains "heap-buffer-overflow", the problem can be preliminarily determined as out-of-bounds access to the heap memory. In addition, check fields such as **READ/WRITE of size** to determine whether the exception is out-of-bounds read or write.
2. Analyze information such as "is located X bytes to the right/left of Y-byte region [start, end)" in the log to determine whether the out-of-bounds access occurs on the upper or lower the boundary and confirm the size of the out-of-bounds access.
3. Analyze the error stack and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the allocation stack to determine which function is used to request the heap object. Based on the requested size and usage mode, further determine the cause of the out-of-bounds access.
5. Confirm the issue based on the ASan shadow information. The shadow bytes in the ASan log can help determine the memory status of the abnormal address.

#### Keywords

Pay special attention to fields such as **heap-buffer-overflow**, **READ/WRITE**, and **right/left of** to determine the fault type, access type (read/write), out-of-bounds direction, and memory allocation location. After confirming that the heap memory is accessed out of bounds, analyze the call stack frame and corresponding code on the service side first, and locate the root cause based on the allocation stack and shadow bytes information.

#### Case Analysis

**Case 1**: upper out-of-bounds access in the heap memory due to buffer boundary not verified

**Symptom**

When ASan detection is triggered during app running, the app exits unexpectedly and an ASan fault log is generated. The fault log shows that heap-buffer-overflow out-of-bounds write occurs.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log contains "heap-buffer-overflow" and shows that the current exception is "WRITE of size 1". Therefore, it can be determined that the problem is upper out-of-bounds write of the heap memory.
  ```
  Module name:xxxx
  Version:6.1.0.166
  Pid:7769
  Uid:20020064
  Reason:heap-buffer-overflow
  ==appspawn==46804==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x006dd7c7c080 at pc 0x007c07f56bf0 bp 0x007fec4a81e0 sp 0x007fec4a81d8
  WRITE of size 1 at 0x006dd7c7c080 thread T0 (xample.dfx_test)
      #0 0x7c07f56bec  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x256bec) (BuildId: 749b1ab3684661ce4f308078e717067b1486605a)
      #1 0x7ade2a7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #2 0x7fee9c29f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #3 0x7fee016900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
   
  0x006dd7c7c080 is located 0 bytes to the right of 1024-byte region [0x006dd7c7bc80,0x006dd7c7c080)
  allocated by thread T0 (xample.dfx_test) here:
      #0 0x5a56eab758  (/system/lib64/libclang_rt.asan.so+0xeb758) (BuildId: e535b144d2e5a0b26e777a78001e130175ae94be)
      #1 0x7c07f56b6c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x256b6c) (BuildId: 749b1ab3684661ce4f308078e717067b1486605a)
      #2 0x7ade2a7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #3 0x7fee9c29f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #4 0x7fee016900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
   
  SUMMARY: AddressSanitizer: heap-buffer-overflow (/data/storage/el1/bundle/libs/arm64/libentry.so+0x256bec) (BuildId: 749b1ab3684661ce4f308078e717067b1486605a) 
  Shadow bytes around the buggy address:
    0x001dbaf8f7c0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
    0x001dbaf8f7d0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
    0x001dbaf8f7e0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
    0x001dbaf8f7f0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
    0x001dbaf8f800: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  =>0x001dbaf8f810:[fa]fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001dbaf8f820: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001dbaf8f830: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001dbaf8f840: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001dbaf8f850: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001dbaf8f860: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  Shadow byte legend (one shadow byte represents 8 application bytes):
    Addressable:           00
    Partially addressable: 01 02 03 04 05 06 07 
    Heap left redzone:       fa
    Freed heap region:       fd
    Stack left redzone:      f1
    Stack mid redzone:       f2
    Stack right redzone:     f3
    Stack after return:      f5
    Stack use after scope:   f8
    Global redzone:          f9
    Global init order:       f6
    Poisoned by user:        f7
    Container overflow:      fc
    Array cookie:            ac
    Intra object redzone:    bb
    ASan internal:           fe
    Left alloca redzone:     ca
    Right alloca redzone:    cb
  ```
2. Analyze the out-of-bounds boundary information to determine the out-of-bounds features.
  Evidence 2: The information indicates that the requested size of the memory is 1,024 bytes, and the abnormal address is exactly on the right boundary of the requested memory, which is the upper out-of-bounds access.
  ```
  0x006dd7c7c080 is located 0 bytes to the right of 1024-byte region [0x006dd7c7bc80,0x006dd7c7c080)
  ```
3. Analyze the error stack to determine the location where the error is triggered.
  Evidence 3: Parse the call stack using **llvm-addr2line -Cfipe libentry.so 0x256bec** and locate the specific service code line, as shown in the following figure. Out-of-bounds access occurs at position 1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/OXopFbR_Sc-blHntu2gLyg/en-us_image_0000002824004343.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AA061D18952DCB901BCA4D623004479661D665B06CDF00C2ADD3CCA80D3C62D)
  This line continuously writes to **heap_buffer** in the loop. However, the upper limit of the loop is 1,500, which exceeds the size of the actually allocated 1024-byte buffer. Therefore, out-of-bounds write occurs when i == 1024.
4. Confirm the issue based on the ASan shadow information.
  Evidence 4:
  ```
  Shadow bytes around the buggy address:
    ...
    0x001dbaf8f800: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  =>0x001dbaf8f810:[fa]fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  ```
  The shadow value corresponding to the abnormal address is **fa**, which indicates the redzone of the heap memory. The redzone is an inaccessible area inserted by ASan outside the heap object boundary and is used to detect heap out-of-bounds access. The shadow value **00** indicates that the corresponding mapped memory can be accessed normally, and **fa** indicates that the corresponding memory cannot be accessed. According to the log, the abnormal address is located at the first **fa** position on the right of the continuously accessible area **00**, which indicates that the problem is caused by the upper out-of-bounds access in the heap memory.

**Conclusion and summary**

This problem occurs because the service code applies for 1024-byte heap memory, but 1,500 bytes are actually written in the loop. As a result, the access exceeds the valid range of the heap object. This is a typical case where the requested memory does not match the used memory, and the array boundary is not considered.

**Handling suggestions**

Ensure that the requested memory size is the same as the actual write length. Verify the array subscript and buffer size before writing data.

#### GWP-ASan for Heap Memory Out-of-Bounds Access

#### Root Cause

After [GWP-ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gwpasan-detection#section2735718353) for an app, the heap memory allocation is sampled during runtime, and the sampled heap objects are allocated to a special protected memory area. When a program accesses a protected page beyond the object boundary, GWP-ASan captures the invalid memory access behavior and generates a corresponding fault log.

#### Problem Analysis

The possible causes are as follows:

1. The size of the requested memory does not match the size of the actual use.
2. The array subscript, offset, and loop boundary are incorrectly calculated.
3. The length parameter passed to APIs such as memcpy(), memmove(), memset(), and strcpy() is incorrect.

The analysis process is as follows:

1. Check the key error fields in the log to determine the fault type. Check whether information such as **Buffer Overflow/Underflow** exists.
2. Analyze the out-of-bounds boundary information to determine the out-of-bounds location. Analyze information such as "X bytes to the left of a Y-byte allocation at" in the log to determine whether the out-of-bounds access occurs on the left or right boundary of the object and confirm the size of the out-of-bounds access.
3. Analyze the error stack and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the allocation stack to determine which function is used to request the heap object. Based on the requested size and usage mode, further determine the cause of the out-of-bounds access.

#### Keywords

The keyword in the log for this type of issue is **Buffer Overflow/Underflow**. After confirming that the fault is caused by heap memory out-of-bounds access, analyze the call stack frame code on the service side first.

#### Case Analysis

**Case 1**: upper out-of-bounds access in the heap memory due to mix-up between the number of bytes and the element subscript

**Symptom**

When GWP-ASan detection is triggered during app running, a fault log is generated, indicating that buffer overflow out-of-bounds access occurs.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log contains "Buffer Overflow", indicating that the current access address is beyond the right boundary of the requested heap memory. This is the upper out-of-bounds access in the heap memory.
  ```
  *** GWP-ASan detected a memory error ***
  Buffer Overflow at 0x5bfb29c000 (4096 bytes to the right of a 1024-byte allocation at 0x5bfb29b000) by thread 18082 here:
   #0 0x5d555c93e4  (/data/storage/el1/bundle/libs/arm64/libsample.so+0x93e4) (BuildId: bd62f2189214ed4486ec200dbf54542ff571104d)
   #1 0x5d555ccdec  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xcdec) (BuildId: bd62f2189214ed4486ec200dbf54542ff571104d)
   #2 0x5d555ccd84  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xcd84) (BuildId: bd62f2189214ed4486ec200dbf54542ff571104d)
   #3 0x5d555cc884  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xc884) (BuildId: bd62f2189214ed4486ec200dbf54542ff571104d)
   #4 0x5b4b8cea54  (/lib/ld-musl-aarch64.so.1+0x1dca54) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #5 0x5b4b7a6394  (/lib/ld-musl-aarch64.so.1+0xb4394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
  0x5bfb29c000 was allocated by thread 18082 here:
   #0 0x5b4b83e394  (/lib/ld-musl-aarch64.so.1+0x14c394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #1 0x5b4b83dad0  (/lib/ld-musl-aarch64.so.1+0x14bad0) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #2 0x5b4b860168  (/lib/ld-musl-aarch64.so.1+0x16e168) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #3 0x5b4b8e8e88  (/lib/ld-musl-aarch64.so.1+0x1f6e88) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #4 0x5d555c93d0  (/data/storage/el1/bundle/libs/arm64/libsample.so+0x93d0) (BuildId: bd62f2189214ed4486ec200dbf54542ff571104d)
   #5 0x5d555ccdec  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xcdec) (BuildId: bd62f2189214ed4486ec200dbf54542ff571104d)
   #6 0x5d555ccd84  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xcd84) (BuildId: bd62f2189214ed4486ec200dbf54542ff571104d)
   #7 0x5d555cc884  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xc884) (BuildId: bd62f2189214ed4486ec200dbf54542ff571104d)
   #8 0x5b4b8cea54  (/lib/ld-musl-aarch64.so.1+0x1dca54) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #9 0x5b4b7a6394  (/lib/ld-musl-aarch64.so.1+0xb4394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
  *** End GWP-ASan report ***
  ```
2. Analyze the out-of-bounds boundary information to determine the out-of-bounds features.
  Evidence 2:
  ```
  at 0x5bfb29c000 (4096 bytes to the right of a 1024-byte allocation at 0x5bfb29b000)
  ```
  The start address of the requested memory is 0x5bfb29b000, and the requested size is 1,024 bytes. Then, the abnormal access address is 0x5bfb29c000, which exceeds the right boundary of the requested memory by 3,072 bytes (4,096 – 1,024). Therefore, this access is the upper out-of-bounds access in the heap memory far away from the start memory block.
3. Analyze the error stack to determine the location where the error is triggered.
  Evidence 3: Parse the error stack using **llvm-addr2line -Cfipe libsample.so 0x93e4** and locate the specific service code line, as shown in the following figure. Out-of-bounds access occurs at position 1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/lejMo_MEQ02k2NOox2Mi2Q/en-us_image_0000002824004339.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=7813B455330590541E87B637E977E40B372A31F9C3B33811F71622A317EF38D1)
  The **malloc(bufferSize)** function requests 1,024 bytes of heap memory, and the buffer type is int*. One int occupies 4 bytes. Therefore, the memory can store a maximum of 256 ints, and the valid subscript range is buffer[0] to buffer[255]. In the code, buffer[bufferSize] is used, but buffer[1024] is actually accessed, corresponding to the offset (1,024 × 4) of 4,096 bytes from the relative start address. This address exceeds the right boundary (3,072 bytes) of the requested memory, which is consistent with the description "4096 bytes to the right of a 1024-byte allocation" in the log. Therefore, the root cause of this problem is that **bufferSize**, which indicates the number of bytes, is directly used as the subscript of the int array. As a result, the number of bytes is mixed up with the number of elements, triggering the upper out-of-bounds access in the heap memory.

**Conclusion and summary**

This problem occurs because the service code incorrectly uses the number of bytes of the requested memory as the array subscript. The code requests 1,024 bytes of heap memory, which can only accommodate 256 int elements. However, buffer[1024] is accessed, causing the access address to exceed the right boundary of the requested memory. As a result, the upper out-of-bounds access occurs in the heap memory.

**Handling suggestions**

When requesting array memory, clearly distinguish the number of bytes from the number of elements, and ensure that the accessed subscript is less than the actual number of elements. The number of elements that can be accommodated can be calculated based on the number of requested bytes.

**Case 2**: lower out-of-bounds access in the heap memory due to negative subscript access

**Symptom**

When GWP-ASan detection is triggered during app running, a fault log is generated, indicating that buffer overflow out-of-bounds access occurs.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log contains "Buffer Underflow", indicating that the current access address is beyond the left boundary of the requested heap memory. This is the lower out-of-bounds access in the heap memory.
  ```
  *** GWP-ASan detected a memory error ***
  Buffer Underflow at 0x5bfb29cffc (4 bytes to the left of a 1024-byte allocation at 0x5bfb29d000) by thread 61754 here:
   #0 0x5d55749460  (/data/storage/el1/bundle/libs/arm64/libsample.so+0x9460) (BuildId: 00b8f3471cfecb119d13fe4d8c227253fee9cae4)
   #1 0x5d5574cdf0  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xcdf0) (BuildId: 00b8f3471cfecb119d13fe4d8c227253fee9cae4)
   #2 0x5d5574cd88  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xcd88) (BuildId: 00b8f3471cfecb119d13fe4d8c227253fee9cae4)
   #3 0x5d5574c888  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xc888) (BuildId: 00b8f3471cfecb119d13fe4d8c227253fee9cae4)
   #4 0x5b4b8cea54  (/lib/ld-musl-aarch64.so.1+0x1dca54) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #5 0x5b4b7a6394  (/lib/ld-musl-aarch64.so.1+0xb4394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
  0x5bfb29cffc was allocated by thread 61754 here:
   #0 0x5b4b83e394  (/lib/ld-musl-aarch64.so.1+0x14c394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #1 0x5b4b83dad0  (/lib/ld-musl-aarch64.so.1+0x14bad0) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #2 0x5b4b860168  (/lib/ld-musl-aarch64.so.1+0x16e168) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #3 0x5b4b8e8e88  (/lib/ld-musl-aarch64.so.1+0x1f6e88) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #4 0x5d55749454  (/data/storage/el1/bundle/libs/arm64/libsample.so+0x9454) (BuildId: 00b8f3471cfecb119d13fe4d8c227253fee9cae4)
   #5 0x5d5574cdf0  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xcdf0) (BuildId: 00b8f3471cfecb119d13fe4d8c227253fee9cae4)
   #6 0x5d5574cd88  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xcd88) (BuildId: 00b8f3471cfecb119d13fe4d8c227253fee9cae4)
   #7 0x5d5574c888  (/data/storage/el1/bundle/libs/arm64/libsample.so+0xc888) (BuildId: 00b8f3471cfecb119d13fe4d8c227253fee9cae4)
   #8 0x5b4b8cea54  (/lib/ld-musl-aarch64.so.1+0x1dca54) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #9 0x5b4b7a6394  (/lib/ld-musl-aarch64.so.1+0xb4394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
  *** End GWP-ASan report ***
  ```
2. Analyze the out-of-bounds boundary information to determine the out-of-bounds features.
  Evidence 2:
  ```
  at 0x5bfb29cffc (4 bytes to the left of a 1024-byte allocation at 0x5bfb29d000)
  ```
  The start address of the requested memory is 0x5bfb29d000, and the requested size is 1,024 bytes. Then, the abnormal access address is 0x5bfb29cffc, which is 4 bytes to the left boundary of the start address of the requested memory. Therefore, this access is the lower out-of-bounds access in the heap memory.
3. Analyze the error stack to determine the location where the error is triggered.
  Evidence 3: Parse the error stack using **llvm-addr2line-Cfipelibsample.so+0x9460** and locate the specific service code line, as shown in the following figure. Out-of-bounds access occurs at position 1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/GfK2ikFdQY-X5EuHfDHKjA/en-us_image_0000002824004341.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=4863A562EBE53E0DF9E1F4213822B72257DF6A713A6A26801FD6BAB5AEE3250E)
  buffer[-1] accesses an int before the start address of the buffer. An int contains 4 bytes, which corresponds to "4 bytes to the left of a1024-byte allocation" in the log.

**Conclusion and summary**

This problem occurs because the service code requests 1024-byte heap memory, but actually accesses the 4-byte area before the start address of the requested memory. As a result, the access exceeds the valid range of the heap object. This problem is a typical out-of-bounds array subscript access. The root cause is that the lower limit of the subscript is not verified when the array is accessed.

**Handling suggestions**

Ensure that the array subscript and buffer boundary are verified before accessing the heap memory. Do not use a negative subscript to access the array.

#### HWASan for Stack Memory Out-of-Bounds Access

#### Root Cause

Stack memory out-of-bounds access occurs when a program requests a specific memory space from the stack area and then reads or writes data beyond the boundary of the requested space. As a result, the program accesses memory that does not belong to it, causing data corruption or logic exceptions. This can be either upper or lower out-of-bounds access. After [HWASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hwasan#section38898177587) for an app, the pointer and memory tags are verified during runtime. Once the access crosses the protected page, the app triggers a stack tag-mismatch exception and exits.

#### Problem Analysis

The possible causes are as follows:

1. The memory size of the local variable on the stack does not match the size of the actual use, for example, improper string operations.
2. The array subscript is out of bounds, for example, the offset or loop boundary is incorrectly calculated.

The analysis process is as follows:

1. View the log content and determine the fault type. Analyze the out-of-bounds boundary information to determine the out-of-bounds location.
2. Analyze the error stack and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Further determine the cause of the out-of-bounds access based on the service code.

#### Keywords

The keyword in the log for this type of issue is **stack tag-mismatch**. After confirming that the fault is caused by stack memory out-of-bounds access, analyze the call stack frame code on the service side first.

#### Case Analysis

**Case 1**: lower out-of-bounds access in the stack memory due to negative subscript access

**Symptom**

When HWASan detection is triggered during app running, the app exits unexpectedly and an HWASan fault log is generated. The fault log shows that stack tag-mismatch out-of-bounds write occurs.

**Problem analysis**

1. View the log content and determine the fault type. Analyze the out-of-bounds boundary information to determine the out-of-bounds location.
  Evidence 1: The log contains "stack tag-mismatch", indicating that a stack memory usage error occurs. In addition, "WRITE of size 1 at 0x007e30edbc9f" indicates that an exception is triggered when the program writes 1 byte to the address 0x007e30edbc9f.
  ```
  Reason:stack tag-mismatch
  ==appspawn==8081==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e30edbc9f at pc 0x00650153840c
  WRITE of size 1 at 0x007e30edbc9f tags: 5c/00 (ptr/mem) in thread 8081
      #0 0x650153840c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb840c) (BuildId: 8b63901e46d3a0ce16ac9bf84bf3dbc1be014da8)
      #1 0x5aec17010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  
  Cause: stack tag-mismatch
  Address 0x007e30edbc9f is located in stack of thread 8081
  Thread: T0 0x005b00002000 stack: [0x007e306ea000,0x007e30ee9000) sz: 8384512 tls: [0x005a5cfd18f0,0x005a5cfd1feb) rb:(102300/102300/102300) records(1403725/o:0) tid: 8081
  ```
2. Analyze the error stack to locate the specific service code line.
  Evidence 2: Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #0 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  ==appspawn==8081==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e30edbc9f at pc 0x00650153840c
  WRITE of size 1 at 0x007e30edbc9f tags: 5c/00 (ptr/mem) in thread 8081
      #0 InjectStackBufferUnderflow(napi_env__*, napi_callback_info__*) at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:306)
      #1 0x5aec17010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  ```
  According to the parsed #0 frame information, the specific location that triggers the memory exception is line 306 in the **napi_init.cpp** file, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/UptJgB9oQAKDkLFmZAbREw/en-us_image_0000002823964351.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=2501A963394D525B67F28A3922276BDA40D9B7927BC0EB25B2E6D55133AF7B56)
3. Further determine the cause of the out-of-bounds access based on the service code.
  The program defines an array that contains 42 char elements. The valid index range is from buffer[0] to buffer[41]. The buffer[subscript] attempts to access the -1th element, which is the lower out-of-bounds access in the stack memory.

**Conclusion and summary**

This is a typical array subscript out-of-bounds issue. The buffer[subscript] is used to access the -1th element, and the left boundary of the array is not considered.

**Handling suggestions**

Verify the array subscript and buffer boundary. Do not use a subscript that exceeds the boundary to access the array.

**Case 2**: upper out-of-bounds access in the stack memory due to memory copy exceeding the buffer boundary

**Symptom**

When HWASan detection is triggered during app running, the app exits unexpectedly and an HWASan fault log is generated. The fault log shows that stack tag-mismatch out-of-bounds write occurs.

**Problem analysis**

1. View the log content and determine the fault type. Analyze the out-of-bounds boundary information to determine the out-of-bounds location.
  Evidence 1: The log contains "stack tag-mismatch", indicating that a stack memory usage error occurs. In addition, "WRITE of size 5 at 0x007e093b2cd3" indicates that an exception is triggered when the program writes 5 byte to the address 0x007e093b2cd3.
  ```
  Reason:stack tag-mismatch
  ==appspawn==49272==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e093b2cd3 at pc 0x005ac88a7178
  WRITE of size 5 at 0x007e093b2cd3 tags: 96/06(96) (ptr/mem) in thread 49272
  Invalid access starting at offset 3
      #0 0x5ac88a7178  (/system/lib64/libclang_rt.hwasan.so+0x27178) (BuildId: 29cd839fde93692a63b6bd1b64b35830f6de6e33)
      #1 0x5b70af7e08  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb7e08) (BuildId: a12eb0b9ce683ad6964819d87f4b992d31c33409)
      #2 0x5b53db010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  
  Cause: stack tag-mismatch
  Address 0x007e093b2cd3 is located in stack of thread 49272
  Thread: T0 0x005c00002000 stack: [0x007e08bc1000,0x007e093c0000) sz: 8384512 tls: [0x005ac71c88f0,0x005ac71c8feb) rb:(102300/102300/102300) records(1286855/o:0) tid: 49272
  Previously allocated frames:
    record_addr:0x5b4c9ec4b0 record:0xb2cf005b70af7d7c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb7d7c) (BuildId: a12eb0b9ce683ad6964819d87f4b992d31c33409)
    record_addr:0x5b4c9ec4a8 record:0xbd2c005b70af6d88  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb6d88) (BuildId: a12eb0b9ce683ad6964819d87f4b992d31c33409)
    record_addr:0x5b4c9ec4a0 record:0xbaf3005b70af6c0c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb6c0c) (BuildId: a12eb0b9ce683ad6964819d87f4b992d31c33409)
  Searched 107650 records, find 0 with same addr 0x007e093b2cd3
  ```
2. Analyze the error stack to locate the specific service code line.
  Evidence 2: Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #1 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  ==appspawn==49272==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e093b2cd3 at pc 0x005ac88a7178
  WRITE of size 5 at 0x007e093b2cd3 tags: 96/06(96) (ptr/mem) in thread 49272
  Invalid access starting at offset 3
      #0 0x5ac88a7178  (/system/lib64/libclang_rt.hwasan.so+0x27178) (BuildId: 29cd839fde93692a63b6bd1b64b35830f6de6e33)
      #1 InjectMemcpyParamOverlap(napi_env__*, napi_callback_info__*) at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:244)
      #2 0x5b53db010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  ```
  According to the parsed #1 frame information, the specific location that triggers the memory exception is line 244 in the **napi_init.cpp** file, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/ADZfKOiOR9eVz6WTTkhMbg/en-us_image_0000002795564308.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=8113DC5D57F8D51D836D3A59F5F5C83CB77C60FBBBBD4229952A46DE19122395)
3. Further determine the cause of the out-of-bounds access based on the service code.
  The program defines a string that contains five valid letters. The valid index range is from buffer to buffer+5. The **memcpy()** function attempts to write data to buffer+6, which is the upper out-of-bounds access in the stack memory.

**Conclusion and summary**

This is a typical case of improper string operation. The right boundary of the string is not considered.

**Handling suggestions**

Verify string operations and use secure string functions.

#### ASan for Stack Memory Out-of-Bounds Access

#### Root Cause

Stack memory out-of-bounds access occurs when a program requests a specific memory space from the stack area and then reads or writes data beyond the boundary of the requested space. As a result, the program accesses memory that does not belong to it, causing data corruption or logic exceptions. This can be either upper or lower out-of-bounds access. After [ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-asan#section111599216114) for an app, the pointer and memory tags are verified during runtime. Once the access crosses the protected page, the app triggers a stack-buffer-overflow/stack-buffer-underflow exception and exits.

#### Problem Analysis

The possible causes are as follows:

1. The memory size of the local variable on the stack does not match the size of the actual use, for example, improper string operations.
2. The array subscript is out of bounds, for example, the offset or loop boundary is incorrectly calculated.

The analysis process is as follows:

1. View the log content and determine the fault type. Analyze the out-of-bounds boundary information to determine the out-of-bounds location.
2. Analyze the error stack and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Further determine the cause of the out-of-bounds access based on the service code.

#### Keywords

The keyword in the log for this type of issue is **stack-buffer-overflow/stack-buffer-underflow**. After confirming that the fault is caused by stack memory out-of-bounds access, analyze the call stack frame code on the service side first.

#### Case Analysis

**Case 1**: lower out-of-bounds access in the stack memory due to negative subscript access

**Symptom**

When ASan detection is triggered during app running, the app exits unexpectedly and an ASan fault log is generated. The fault log shows that stack-buffer-underflow out-of-bounds write occurs.

**Problem analysis**

1. View the log content and determine the fault type. Analyze the out-of-bounds boundary information to determine the out-of-bounds location.
  Evidence 1: The log contains "stack-buffer-underflow", indicating that the lower out-of-bounds access occurs in the stack memory. In addition, "WRITE of size 1 at 0x007e0eb55bdf" indicates that an exception is triggered when the program writes 1 byte to the address 0x007e0eb55bdf.
  ```
  Reason:stack-buffer-underflow
  ==appspawn==62569==AddressSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  =================================================================
  ==appspawn==62569==ERROR: AddressSanitizer: stack-buffer-underflow on address 0x007e0eb55bdf at pc 0x007b3ed9074c bp 0x007e0eb55bb0 sp 0x007e0eb55ba8
  WRITE of size 1 at 0x007e0eb55bdf thread T0 (e.myapplication)
      #0 0x7b3ed90748  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xd0748) (BuildId: 6deec5f7da2a968662207c8b5aa0dfbc4e55b0fa)
      #1 0x7a2b03010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
      #2 0x7e111361e8  (/system/lib64/module/arkcompiler/stub.an+0xe8b1e8)
      #3 0x7e10728dac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
  
  Address 0x007e0eb55bdf is located in stack of thread T0 (e.myapplication) at offset 31 in frame
      #0 0x7b3ed905ec  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xd05ec) (BuildId: 6deec5f7da2a968662207c8b5aa0dfbc4e55b0fa)
  ```
2. Analyze the error stack to locate the specific service code line.
  Evidence 2: Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #0 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  Reason:stack-buffer-underflow
  ==appspawn==62569==AddressSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  =================================================================
  ==appspawn==62569==ERROR: AddressSanitizer: stack-buffer-underflow on address 0x007e0eb55bdf at pc 0x007b3ed9074c bp 0x007e0eb55bb0 sp 0x007e0eb55ba8
  WRITE of size 1 at 0x007e0eb55bdf thread T0 (e.myapplication)
      #0 InjectStackBufferUnderflow(napi_env__*, napi_callback_info__*) at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:306)
      #1 0x7a2b03010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
      #2 0x7e111361e8  (/system/lib64/module/arkcompiler/stub.an+0xe8b1e8)
      #3 0x7e10728dac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
  
  Address 0x007e0eb55bdf is located in stack of thread T0 (e.myapplication) at offset 31 in frame
      #0 InjectStackBufferUnderflow(napi_env__*, napi_callback_info__*) at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:303)
  ```
  According to the parsed #0 frame information, the specific location that triggers the memory exception is line 306 in the **napi_init.cpp** file, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/CcOyrsIaQem3DYXjCKMTtQ/en-us_image_0000002823964359.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C76D2F492A846D863EC3F89A3F80450BC9A49F36D22EA1AB419615E153E523E1)
3. Further determine the cause of the out-of-bounds access based on the service code.
  The program defines an array that contains 42 char elements. The valid index range is from buffer[0] to buffer[41]. The buffer[subscript] attempts to access the -1th element, which is the lower out-of-bounds access in the stack memory.

**Conclusion and summary**

This is a typical array subscript out-of-bounds issue. The buffer[subscript] is used to access the -1th element, and the left boundary of the array is not considered.

**Handling suggestions**

Verify the array subscript and buffer boundary. Do not use a subscript that exceeds the boundary to access the array.

**Case 2**: upper out-of-bounds access in the stack memory due to memory copy exceeding the buffer boundary

**Symptom**

When ASan detection is triggered during app running, the app exits unexpectedly and an ASan fault log is generated. The fault log shows that stack-buffer-overflow out-of-bounds write occurs.

**Problem analysis**

1. View the log content and determine the fault type. Analyze the out-of-bounds boundary information to determine the out-of-bounds location.
  Evidence 1: The log contains "stack-buffer-overflow", indicating that the upper out-of-bounds access occurs in the stack memory. In addition, "WRITE of size 10 at 0x007e5ab98c06" indicates that an exception is triggered when the program writes 10 byte to the address 0x007e5ab98c06.
  ```
  Reason:stack-buffer-overflow
  ==appspawn==4511==AddressSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  =================================================================
  ==appspawn==4511==ERROR: AddressSanitizer: stack-buffer-overflow on address 0x007e5ab98c06 at pc 0x005a0861ec58 bp 0x007e5ab98ba0 sp 0x007e5ab97b78
  WRITE of size 10 at 0x007e5ab98c06 thread T0 (e.myapplication)
      #0 0x5a0861ec54  (/system/lib64/libclang_rt.asan.so+0xdec54) (BuildId: f56f0195024955df4ca655d4a88c5c0cb1a29e1a)
      #1 0x7baf9cfca4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xcfca4) (BuildId: 6deec5f7da2a968662207c8b5aa0dfbc4e55b0fa)
      #2 0x7a9547010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  
  Address 0x007e5ab98c06 is located in stack of thread T0 (e.myapplication) at offset 38 in frame
      #0 0x7baf9cfb78  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xcfb78) (BuildId: 6deec5f7da2a968662207c8b5aa0dfbc4e55b0fa)
  ```
2. Analyze the error stack to locate the specific service code line.
  Evidence 2: Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #1 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  Reason:stack-buffer-overflow
  ==appspawn==4511==AddressSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  =================================================================
  ==appspawn==4511==ERROR: AddressSanitizer: stack-buffer-overflow on address 0x007e5ab98c06 at pc 0x005a0861ec58 bp 0x007e5ab98ba0 sp 0x007e5ab97b78
  WRITE of size 10 at 0x007e5ab98c06 thread T0 (e.myapplication)
      #0 0x5a0861ec54  (/system/lib64/libclang_rt.asan.so+0xdec54) (BuildId: f56f0195024955df4ca655d4a88c5c0cb1a29e1a)
      #1 InjectMemcpyParamOverlap(napi_env__*, napi_callback_info__*) at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:244)
      #2 0x7a9547010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  
  Address 0x007e5ab98c06 is located in stack of thread T0 (e.myapplication) at offset 38 in frame
      #0 InjectMemcpyParamOverlap(napi_env__*, napi_callback_info__*) at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:242)
  ```
  According to the parsed #1 frame information, the specific location that triggers the memory exception is line 244 in the **napi_init.cpp** file, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/-Iz0zAllQ1Gz6GEDwqdDXQ/en-us_image_0000002795564300.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1E62B1F61953F58F1E5DA42D7EF5BF1517365070A0E21FEBDB8E0D4B50E3C61)
3. Further determine the cause of the out-of-bounds access based on the service code.
  The program defines a string that contains five valid letters. The valid index range is from buffer to buffer+5. The **memcpy()** function attempts to write data to buffer+6, which is the upper out-of-bounds access in the stack memory.

**Conclusion and summary**

This is a typical case of improper string operation. The right boundary of the string is not considered.

**Handling suggestions**

Verify string operations and use secure string functions.

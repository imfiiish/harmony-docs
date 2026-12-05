---
title: "Data Race Abnormal Access Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-data-race-fault-mode
fileName: bpta-stability-data-race-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Out-of-Bounds Address Fault Types"
updated: "2026-11-23 13:54:04"
---
# Data Race Abnormal Access Faults

When multiple threads access shared resources at the same time without proper synchronization, data race and concurrent access errors may occur. When multiple threads read and write the same data, the data status may become abnormal or the program execution result may be uncertain. In severe cases, the app may even crash. This issue occurs occasionally due to the thread execution sequence and is difficult to reproduce consistently. After [ThreadSanitizer (TSan) is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-tsan-detection#section14181102916475), conflicting threads and their call stacks can be recorded. Based on typical cases, this topic describes the log characteristics and locating methods of such problems, including:

- Multi-Thread Memory Read/Write Conflict
- Multi-Thread C++ Object Read/Write Conflict
- Multi-Thread Concurrent Use-After-Free
- Tampering of errno During Signal Processing
- Signal Handler Calls Non-Signal-Safe Functions
- Invalid Repeated Unlocking

#### Multi-Thread Memory Read/Write Conflict

#### Root Cause

A multi-thread memory read/write conflict occurs when multiple threads access the same memory location, and at least one thread performs a write operation. TSan detects data races based on runtime memory instrumentation and access tracing mechanisms. An error alarm is triggered when both of the following conditions are met:

1. Concurrent access: Two or more threads concurrently access the same memory area, and no effective synchronization is established between the accesses.
2. Conflict check: Among multiple concurrent access operations, at least one write operation is performed.

#### Problem Analysis

Multi-thread memory read/write conflicts are usually caused by the following reasons:

1. Cross-thread sharing of global variables: Multiple threads directly read and write the same global variable without lock protection.
2. Access to heap memory shared across threads: The heap memory is transferred to multiple threads through pointers. However, there is no synchronization protection during the access process. As a result, multiple threads perform read and write operations in the same memory area at the same time.
3. Cross-thread reference of stack memory: When the address of a local variable is transferred to another thread, the lifecycle of the stack object and access synchronization must be confirmed to prevent multiple threads from accessing the stack memory at the same time or accessing invalid stack memory.
4. Race condition on struct members: Concurrent access to different members of a struct.

The analysis process is as follows:

1. Check the error keyword **data race** in the TSan log to determine whether the problem is caused by a multi-thread data race. Based on the **Read/Write of size** and **Previous read/write of size** fields, determine the conflicting threads, access address, size of accessed memory, and read/write type, and determine whether the conflict is a write-write conflict or a read-write conflict. Determine the memory type corresponding to the conflicting address based on the **Location is** field, for example, global variable or heap object.
2. Analyze the call stack of each thread and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the root cause based on the parsed code.

#### Keywords

You can determine the fault type based on the keyword **data race** in the log and further determine the conflicting thread, access address, and read/write type based on fields such as **Read/Write of size** and **Previous read/write of size**.

#### Case Analysis

Case: Abnormal access caused by read/write race for shared data among multiple threads

**Symptom**

When TSan detection is triggered during app running, the app exits unexpectedly and a TSan fault log is generated.

**Problem analysis**

1. Check the error keywords in the TSan log to determine the fault type.
  ```
  Reason:TSAN
  ==appspawn==44827==ThreadSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  ==================
  WARNING: ThreadSanitizer: data race (pid=44827)
    Write of size 4 at 0x0057149e83d0 by thread T56:
      #0 0x57147a8720  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a871c) (BuildId: e1c2ab39dfe25e44270263d1dd40f8c36760f8e5)
      #1 0x57147a8f8c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8f88) (BuildId: e1c2ab39dfe25e44270263d1dd40f8c36760f8e5)
      #2 0x555718a540  (/system/lib64/ndk/libffrt.so+0x8a53c) (BuildId: 91caabab1d7cb63c0b34b9fb2c74ca60)
  
    Previous write of size 1 at 0x0057149e83d0 by thread T58:
      #0 0x57147a86dc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a86d8) (BuildId: e1c2ab39dfe25e44270263d1dd40f8c36760f8e5)
      #1 0x57147a8764  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8760) (BuildId: e1c2ab39dfe25e44270263d1dd40f8c36760f8e5)
      #2 0x55572b97f4  (/system/lib64/libclang_rt.tsan.so+0x797f0) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
  
    Location is global '<null>' at 0x000000000000 (libentry.so+0x5e83d0)
    ...
  SUMMARY: ThreadSanitizer: data race (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a871c) (BuildId: e1c2ab39dfe25e44270263d1dd40f8c36760f8e5)
  ```
  Evidence 1: The **data race** keyword indicates a multi-thread data race error.
  ```
  WARNING: ThreadSanitizer: data race (pid=44827)
  ```
  Evidence 2: The
  Write of size
  and
  Previous write of size
  keywords indicate that a write-write conflict occurs between two threads at the same address. The
  Location is global
  keyword indicates that the conflicting address belongs to a global variable.
  ```
  Write of size 4 at 0x0057149e83d0 by thread T56:
  ...
  Previous write of size 1 at 0x0057149e83d0 by thread T58:
  ...
  Location is global '<null>' at 0x000000000000 (libentry.so+0x5e83d0)
  ```
  The log indicates that thread T56 is writing data to the memory area corresponding to the address **0x0057149e83d0**, while thread T58 has also written data to the same memory address before. The **Location is global** keyword indicates that the object for data races is located in the global variable area, meaning that multiple threads are contending for access to the same global variable.
2. Analyze the root cause based on the parsed code.
  Use parsing tools such as llvm-addr2line to perform symbol parsing on the address information of the call stack frames (focus on frames #0 and #1 in the call stack of each thread) of thread T56 and thread T58 in the log to locate the specific code lines, as shown in the following figure. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/iyfTheOXQCmJPEb3RtQc6g/en-us_image_0000002824004075.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5F47C5DA38EC546B6DA2AB82CAEF514C7DA03B3D3BC5067E58536A6F682E343)
  a. Line 143: Multiple threads are created to share and access the global variable **DataRaceGlobal**.
  b. Line 160: The **DataRaceSet1()** function is executed to modify the memory content at the address using a character pointer. This operation is essentially a write operation on the shared variable.
  c. Line 161: The **DataRaceSet2()** function is executed to directly assign a value to the shared variable, which is also a write operation on the shared variable. Therefore, the two threads perform concurrent write operations on the same memory location, and no synchronization protection is provided during the access process. As a result, the data access sequence is uncertain, and a write-write data race occurs.

**Conclusion and summary**

Multiple threads modify the shared global variable **DataRaceGlobal** at the same time, and no effective synchronization relationship is established between the threads. As a result, two write operations compete for the same memory area, causing a memory read/write conflict between multiple threads.

**Suggestion**

1. For concurrent read and write operations on simple variables, preferentially use atomic operations to ensure atomicity of data access and prevent data races caused by simultaneous modification by multiple threads.
2. In scenarios involving multiple operations or complex shared data structures, use mutex to protect critical sections and ensure that only one thread accesses shared data at a time.

#### Multi-Thread C++ Object Read/Write Conflict

#### Root Cause

A multi-thread C++ object read/write conflict occurs when multiple threads access the same C++ object without synchronization protection, and at least one thread performs a write operation. As a result, there is a risk of race for internal data access within the object. TSan detects data races between threads from the perspective of underlying memory access. When multiple threads concurrently access the internal data, such as member variables and object status, of the same object, conflicts may occur in underlying memory read/write operations, triggering a data race error.

#### Problem Analysis

Multi-thread C++ object read/write conflicts are usually caused by the following reasons:

1. Concurrent push_back(): Multiple threads add elements to a vector at the same time, which may damage the internal state of the vector.
2. Using an invalid iterator: The container is modified during iteration, and the iterator points to invalid memory.

The analysis process is as follows:

1. Check the error keyword **data race** in the TSan log to determine whether the problem is abnormal access caused by a multi-thread data race. Pay special attention to the fields **Read/Write of size** and **Previous read/write of size** to understand the operations performed by different threads and determine the conflict type, which may be a write-write conflict or a read-write conflict. The fields following **Location is** in the log can be used to determine the memory location for data races and whether the same memory address is accessed. There may be race for global variables, heap objects, or object members.
2. Analyze the error stack and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the root cause based on the parsed code. Focus on analyzing issues related to the C++ object model. For example, memeber read/write race, state modification race, internal STL container state race, invalid access by the iterator, and object lifecycle race.

#### Keywords

You can determine the fault type based on the keyword **data race** in the log, and analyze the object access conflict based on **Read/Write of size** and **Previous read/write of size**. You can determine the memory type of the competing object based on **Location is heap block/global** and further locate the root cause based on the call stack.

#### Case Analysis

**Case 1**: Objects destruction and virtual function call race

**Symptom**

When TSan detection is triggered during app running, the app exits unexpectedly and a TSan fault log is generated.

**Problem analysis**

1. Check the error keywords in the TSan log to determine the fault type.
  ```
  Reason:TSAN
  ==appspawn==44670==ThreadSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  ==================
  WARNING: ThreadSanitizer: data race on vptr (ctor/dtor vs virtual call) (pid=44670)
    Write of size 8 at 0x00571340a350 by thread T52:
      #0 0x57163a9154  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a9150) (BuildId: d710d92ecd0863dd9fca3fbf187ad81aa292cac8)
      #1 0x57163a90a8  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a90a4) (BuildId: d710d92ecd0863dd9fca3fbf187ad81aa292cac8)
      #2 0x57163a90e8  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a90e4) (BuildId: d710d92ecd0863dd9fca3fbf187ad81aa292cac8)
      #3 0x57163a869c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8698) (BuildId: d710d92ecd0863dd9fca3fbf187ad81aa292cac8)
      #4 0x5556d797f4  (/system/lib64/libclang_rt.tsan.so+0x797f0) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
  
    Previous read of size 8 at 0x00571340a350 by thread T51:
      #0 0x57163a8580  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a857c) (BuildId: d710d92ecd0863dd9fca3fbf187ad81aa292cac8)
      #1 0x5556d797f4  (/system/lib64/libclang_rt.tsan.so+0x797f0) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
  
    Location is heap block of size 40 at 0x00571340a350 allocated by main thread:
      #0 0x5556d77bd0  (/system/lib64/libclang_rt.tsan.so+0x77bcc) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
      #1 0x5715e3264c  (/data/storage/el1/bundle/libs/arm64/libc++_shared.so+0xb2648) (BuildId: eb9713b5d6c922165f7e536deb32107a24e0535d)
      #2 0x57163a7e2c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a7e28) (BuildId: d710d92ecd0863dd9fca3fbf187ad81aa292cac8)
      #3 0x5555668a98  (/lib/ld-musl-aarch64.so.1+0x9ca94) (BuildId: f284dd56109782ccbd4e823e5cb5ad46)
      #4 0x55e828c2d8  (/system/lib64/platformsdk/libace_napi.z.so+0x4c2d4) (BuildId: 06ec1a6195a5c70310af542a69ff2ebe)
      ...
  SUMMARY: ThreadSanitizer: data race on vptr (ctor/dtor vs virtual call) (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a9150) (BuildId: d710d92ecd0863dd9fca3fbf187ad81aa292cac8)
  ```
  Evidence 1: The keyword **data race on vptr** is displayed in the log.
  This keyword indicates that multiple threads access the virtual table pointer (**vptr**) in the same C++ polymorphic object at the same time. Because **vptr** is related to the virtual function call and destruction process of an object, it can be determined that the data race occurs during the use and destruction of the C++ object. This is an access race issue during the multi-thread C++ object lifecycle.
  ```
  WARNING: ThreadSanitizer: data race on vptr (ctor/dtor vs virtual call) (pid=44670)
  ```
  Evidence 2:
  Write of size
  and
  Previous read of size
  indicate that a write-read conflict occurs between two threads at the same address.
  Location is
  is used to determine the memory conflict location.
  ```
  Write of size 8 at 0x00571340a350 by thread T52:
  ...
  Previous read of size 8 at 0x00571340a350 by thread T51:
  ...
  Location is heap block of size 40 at 0x00571340a350 allocated by main thread:
  ```
  The log indicates that thread T52 is writing data to the memory area corresponding to the address **0x00571340a350**, and thread T51 has read data from the same address. **Location is heap** indicates that the race object is stored in the heap, and **allocated by main thread** indicates that the allocation is requested by the main thread. Currently, multiple threads access the heap memory area concurrently.
2. Analyze the root cause based on the parsed code.
  Use parsing tools such as llvm-addr2line to complete parsing of the call stack and locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/p3p6yduHRG6ztzHSmeVq-Q/en-us_image_0000002795404102.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=533D9EBE52254E2F400DA27EBB1EB6057DA7CA60BCC1C6048C881C151B9F30EE)
  a. Line 126: thread 1 executes **obj->F()** and calls a virtual function of the derived class through the base-class pointer. The call of the virtual function depends on the **vptr** inside the object. Therefore, the virtual table pointer information in the object memory needs to be read.
  b. Line 132: thread 2 triggers the object destruction process. During the destruction process, the internal state of the object is accessed and modified, and the memory resources occupied by the object are released. When thread 1 calls the virtual function, it accesses the internal **vptr** of the object. At the same time, thread 2 destroys the object. As a result, the two threads concurrently access the same internal data. Due to the lack of synchronization protection during object lifecycle management, a data race occurs between object access and object destruction. As a result, the **data race on vptr** error is detected.

**Conclusion and summary**

When **obj->F()** and **delete obj** are executed concurrently, one thread may be calling a virtual function, while another thread is destructing the object. As a result, a dangling pointer access or virtual table corruption occurs, leading to a read/write conflict among multiple threads for the C++ object.

**Suggestion**

1. You are advised to use mutex to protect object lifecycles.
2. Ensure that all threads have exited before the object is destroyed.

**Case 2**: Damaged container status caused by concurrent **push_back()** operations on a Vector

**Symptom**

When TSan detection is triggered during app running, the app exits unexpectedly and a TSan fault log is generated.

**Problem analysis**

1. Check the error keywords in the TSan log to determine the fault type.
  ```
  Reason:TSAN
  ==appspawn==55532==ThreadSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  ==================
  WARNING: ThreadSanitizer: data race (pid=55532)
    Read of size 8 at 0x00557d754628 by thread T68:
      #0 0x5696254a64  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x94a60) (BuildId: 7d2a5a0a7a16d58f142c4923b2adea80e2f278ea)
      #1 0x56963010f4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x1410f0) (BuildId: 7d2a5a0a7a16d58f142c4923b2adea80e2f278ea)
      #2 0x55572397f4  (/system/lib64/libclang_rt.tsan.so+0x797f0) (BuildId: 076da34c4d416d0e2540bbbb3105ad76348edaae)
  
    Previous write of size 8 at 0x00557d754628 by thread T67:
      #0 0x5696281a2c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xc1a28) (BuildId: 7d2a5a0a7a16d58f142c4923b2adea80e2f278ea)
      #1 0x5696281680  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xc167c) (BuildId: 7d2a5a0a7a16d58f142c4923b2adea80e2f278ea)
      #2 0x5696254aa4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x94aa0) (BuildId: 7d2a5a0a7a16d58f142c4923b2adea80e2f278ea)
      #3 0x56963010f4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x1410f0) (BuildId: 7d2a5a0a7a16d58f142c4923b2adea80e2f278ea)
      #4 0x55572397f4  (/system/lib64/libclang_rt.tsan.so+0x797f0) (BuildId: 076da34c4d416d0e2540bbbb3105ad76348edaae)
  
    Location is heap block of size 24 at 0x00557d754620 allocated by main thread:
      #0 0x5557237bd0  (/system/lib64/libclang_rt.tsan.so+0x77bcc) (BuildId: 076da34c4d416d0e2540bbbb3105ad76348edaae)
      #1 0x56938f264c  (/data/storage/el1/bundle/libs/arm64/libc++_shared.so+0xb2648) (BuildId: 252d99223528097ecf4c584b7d12da122cd20ef9)
      #2 0x5567722678  (/system/lib64/platformsdk/libace_napi.z.so+0x62674) (BuildId: 790355d8b83b7c804589de4d345e30e5)
      ...
  SUMMARY: ThreadSanitizer: data race (/data/storage/el1/bundle/libs/arm64/libentry.so+0x94a60) (BuildId: 7d2a5a0a7a16d58f142c4923b2adea80e2f278ea)
  ```
  Evidence 1: The keyword **data race** is found in the log, indicating that a data race error.
  ```
  WARNING: ThreadSanitizer: data race (pid=55532)
  ```
  Evidence 2: **Read of size** and **Previous write of size** indicate that a read-write conflict occurs between two threads on the same address. **Location is** is used to locate the memory conflict.
  ```
  Read of size 8 at 0x00557d754628 by thread T68:
  ...
  Previous write of size 8 at 0x00557d754628 by thread T67:
  ...
  Location is heap block of size 24 at 0x00557d754620 allocated by main thread:
  ```
  The log indicates that thread T68 is performing a read operation on the memory area corresponding to address **0x00557d754628**, and thread T67 has performed a write operation on the same memory address before. **Location is heap** indicates that the race object is located in the heap memory area. **allocated by main thread** indicates that the heap memory is allocated by the main thread. This indicates that multiple threads concurrently access the same heap memory area, causing data race between read and write operations.
2. Analyze the root cause based on the parsed code.
  Use parsing tools such as llvm-addr2line to complete parsing of the call stack and locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/aGCd4UAhRSq0G5tzRPFZ0w/en-us_image_0000002823964089.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBB20320CAA9C6ECEF58F7D13EEA3C02A6C7D802287359016D24A5C248BE6A6D)
  a. Line 236: Thread 1 calls **push_back()** to perform the read/write operation on the non-thread-safe container **std::vector**.
  b. Line 237: Thread 2 calls **push_back()** to perform the read/write operation on the non-thread-safe container **std::vector** and concurrently modifies the internal content of the vector, causing a data race. As a result, the container status becomes abnormal.

**Conclusion and summary**

Multiple threads call **std::vector::push_back()** to write data to the same vector object at the same time. Since **std::vector** is not a thread-safe container, the **push_back()** operation modifies the internal state of the vector, including the element storage area, size, capacity, and underlying data pointers. When multiple threads concurrently modify the data without synchronization protection, a race condition occurs between the threads. During execution, one thread may be inserting elements or expanding the memory, while another thread is accessing or modifying the internal state of the vector. As a result, the internal data structure of the vector becomes inconsistent. This may eventually lead to issues such as data write loss, abnormal number of vector elements, illegal memory access, and damage to the internal state of the container.

**Suggestion**

1. Use mutex to protect the shared vector.
2. Use the private vectors of the thread and combine them at last.

**Case 3**: Invalid access by the iterator due to modification of a container by multiple threads

**Symptom**

When TSan detection is triggered during app running, the app exits unexpectedly and a TSan fault log is generated.

**Problem analysis**

1. Check the error keywords in the TSan log to determine the fault type.
  ```
  Reason:TSAN
  ==appspawn==1037==ThreadSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  ==================
  WARNING: ThreadSanitizer: data race (pid=1037)
    Write of size 8 at 0x00557d757868 by thread T45:
      #0 0x5692cc1a2c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xc1a28) (BuildId: c5ece9966450ae177a14cd0b5b32b31c2e9a080e)
      #1 0x5692cc1680  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xc167c) (BuildId: c5ece9966450ae177a14cd0b5b32b31c2e9a080e)
      #2 0x5692c94aa4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x94aa0) (BuildId: c5ece9966450ae177a14cd0b5b32b31c2e9a080e)
      #3 0x5692d41804  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x141800) (BuildId: c5ece9966450ae177a14cd0b5b32b31c2e9a080e)
      #4 0x5556db97f4  (/system/lib64/libclang_rt.tsan.so+0x797f0) (BuildId: 076da34c4d416d0e2540bbbb3105ad76348edaae)
  
    Previous read of size 8 at 0x00557d757868 by thread T44:
      #0 0x5692d414f8  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x1414f4) (BuildId: c5ece9966450ae177a14cd0b5b32b31c2e9a080e)
      #1 0x5692d4138c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x141388) (BuildId: c5ece9966450ae177a14cd0b5b32b31c2e9a080e)
      #2 0x5556db97f4  (/system/lib64/libclang_rt.tsan.so+0x797f0) (BuildId: 076da34c4d416d0e2540bbbb3105ad76348edaae)
  
    Location is heap block of size 24 at 0x00557d757860 allocated by main thread:
      #0 0x5556db7bd0  (/system/lib64/libclang_rt.tsan.so+0x77bcc) (BuildId: 076da34c4d416d0e2540bbbb3105ad76348edaae)
      #1 0x5692f7264c  (/data/storage/el1/bundle/libs/arm64/libc++_shared.so+0xb2648) (BuildId: 252d99223528097ecf4c584b7d12da122cd20ef9)
      #2 0x55673a2678  (/system/lib64/platformsdk/libace_napi.z.so+0x62674) (BuildId: 790355d8b83b7c804589de4d345e30e5)
      ...
  SUMMARY: ThreadSanitizer: data race (/data/storage/el1/bundle/libs/arm64/libentry.so+0xc1a28) (BuildId: c5ece9966450ae177a14cd0b5b32b31c2e9a080e)
  ```
  Evidence 1: The keyword **data race** is found in the log, indicating that a data race error.
  ```
  WARNING: ThreadSanitizer: data race (pid=1037)
  ```
  Evidence 2: **Write of size** and **Previous read of size** indicate that a write-read conflict occurs between two threads at the same address. **Location is** is used to determine the memory conflict location.
  ```
  Write of size 8 at 0x00557d757868 by thread T45:
  ...
  Previous read of size 8 at 0x00557d757868 by thread T44:
  ...
   Location is heap block of size 24 at 0x00557d757860 allocated by main thread:
  ```
  The log indicates that thread T45 is writing data to the memory area corresponding to address **0x00557d757868**, and thread T44 has read data from the same memory address before. **Location is heap** indicates that the race object is located in the heap memory area. **allocated by main thread** indicates that the heap memory is allocated by the main thread. This indicates that multiple threads concurrently access the same heap memory area, causing data race between write and read operations.
2. Analyze the root cause based on the parsed code.
  Use parsing tools such as llvm-addr2line to complete parsing of the call stack and locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/S5juOHqnSduW0X2N8_YBiQ/en-us_image_0000002795564046.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE8492B01C615F664591BAC7EF757A7A4D182855D8D4B09EF619F95AC3EE956F)
  a. Line 279: thread 1 reads data based on the container iterator.
  b. Line 280: thread 2 modifies the container structure but does not use any synchronization mechanism to ensure the access sequence.

**Conclusion and summary**

In this scenario, one thread traverses and reads the container using an iterator, while another thread simultaneously performs the **push_back()** operation on the same container. The STL container is not thread-safe. Therefore, the modification operation may change the internal storage structure of the container, for example, by reallocating memory, moving elements, or releasing the original storage space. After the container structure changes, the iterator held by the original thread still points to the old address before the modification, and the iterator has become invalid. If the thread continues to access elements through the iterator, it will access an invalid memory area, causing a multi-thread C++ object read/write conflict.

**Suggestion**

1. Add synchronization protection for container access.
2. Use data replicas to avoid shared access.
3. Use thread-safe data structures.

#### Multi-Thread Concurrent Use-After-Free

#### Root Cause

The multi-thread concurrent use-after-free error refers to that after a thread releases a block of heap memory, other threads still hold pointers to that memory and continue to access the memory object that has been freed. This type of problem is usually caused by improper management of the lifecycle of cross-thread objects. After TSan is enabled for an app, the tool traces memory allocation, deallocation, and access behaviors. When a thread is detected accessing heap memory that has been freed, a heap-use-after-free error is reported, and the call stack information of the related thread is recorded.

#### Problem Analysis

Multi-thread concurrent use-after-free is usually caused by the following reasons:

1. Objects are transferred across threads through raw pointers.
2. The object is not cleared in a timely manner after being freed, or the invalid pointer is still used.

The analysis process is as follows:

1. Check whether the TSan log contains the keyword **heap-use-after-free** to confirm that the problem is caused by continued access after memory deallocation. Focus on analyzing the lifecycle management of shared objects. Determine which threads are involved in the creation, use, and deallocation of the objects, and check whether the deallocation occurs before the last access by other threads. Focus on checking issues such as cross-thread transfer, release, and access of raw pointers without synchronization protection, and abnormal thread exit sequence. Check whether there are objects that have been released but are still held and accessed by threads.
2. Analyze the error stack, determine the conflict code location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the root cause based on the parsed code.

#### Keywords

This type of problem can be identified based on the keyword **heap-use-after-free** in the log, which indicates that this is a multi-thread concurrent use-after-free problem.

#### Case Analysis

**Case**: Use of the freed memory

**Symptom**

When TSan detection is triggered during app running, the app exits unexpectedly and a TSan fault log is generated.

**Problem analysis**

1. Check the error keywords in the TSan log to determine the fault type.
  ```
  Reason:TSAN
  ==appspawn==56349==ThreadSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  ==================
  WARNING: ThreadSanitizer: heap-use-after-free (pid=56349)
    Write of size 4 at 0x005722327830 by main thread (mutexes: write M0):
      #0 0x57173e847c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8478) (BuildId: c23646f8a2d025be0ecce4de074efdd30421f56c)
      #1 0x57173e8c00  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8bfc) (BuildId: c23646f8a2d025be0ecce4de074efdd30421f56c)
      #2 0x55e496c2f8  (/system/lib64/platformsdk/libace_napi.z.so+0x6c2f4) (BuildId: 06ec1a6195a5c70310af542a69ff2ebe)
  
    Previous write of size 8 at 0x005722327830 by thread T56 (mutexes: write M0):
      #0 0x5556ff8290  (/system/lib64/libclang_rt.tsan.so+0x7828c) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
      #1 0x57173e83f0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a83ec) (BuildId: c23646f8a2d025be0ecce4de074efdd30421f56c)
      #2 0x5556ff97f4  (/system/lib64/libclang_rt.tsan.so+0x797f0) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
  
    Location is global '<null>' at 0x000000000000 ([anon:SizeClassAllocator]+0x27830)
  
    Mutex M0 (0x005717629080) created at:
      #0 0x5556ffb07c  (/system/lib64/libclang_rt.tsan.so+0x7b078) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
      #1 0x57173e8bd8  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8bd4) (BuildId: c23646f8a2d025be0ecce4de074efdd30421f56c)
      #2 0x55e496c2f8  (/system/lib64/platformsdk/libace_napi.z.so+0x6c2f4) (BuildId: 06ec1a6195a5c70310af542a69ff2ebe)
  
    Thread T56 (tid=56643, finished) created by main thread at:
      #0 0x5556ff9894  (/system/lib64/libclang_rt.tsan.so+0x79890) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
      #1 0x57173e8bf4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8bf0) (BuildId: c23646f8a2d025be0ecce4de074efdd30421f56c)
      #2 0x55e496c2f8  (/system/lib64/platformsdk/libace_napi.z.so+0x6c2f4) (BuildId: 06ec1a6195a5c70310af542a69ff2ebe)
  
  SUMMARY: ThreadSanitizer: heap-use-after-free (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8478) (BuildId: c23646f8a2d025be0ecce4de074efdd30421f56c)
  ```
  Evidence 1: The key **heap-use-after-free** indicates that this is a multi-thread concurrent use-after-free problem.
  ```
  WARNING: ThreadSanitizer: heap-use-after-free (pid=56349)
  ```
  Evidence 2: The **Write of size** and **Previous write of size** keywords indicate that a write-write conflict occurs between two threads at the same address. The **Location is global** keyword indicates that the conflicting address belongs to a global variable.
  ```
  Write of size 4 at 0x005722327830 by main thread (mutexes: write M0):
  ...
  Previous write of size 8 at 0x005722327830 by thread T56 (mutexes: write M0):
  ...
  Location is global '<null>' at 0x000000000000 ([anon:SizeClassAllocator]+0x27830)
  ```
  The log indicates that the main thread is writing data to the memory area corresponding to address **0x005722327830** and holds mutex M0 when accessing the memory. Before this, thread T56 has written data to the same memory address and also holds mutex M0. **Location is global** indicates that the race object is located in the global variable area. This means that multiple threads are accessing the same global storage area, which poses a risk of data race.
2. Analyze the root cause based on the parsed code.
  Use parsing tools such as llvm-addr2line to complete parsing of the call stack and locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/zrjlUv4tSd6MoJdbAmtT-A/en-us_image_0000002795564042.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AFCCD67ECEB5F50BF1CAB8070E77DFF7140B353CC5139F9B3DCE6824D1F0237)
  a. Line 88 of the code: **Previous write of size 8** at the top of the stack.
  b. Line 95 of the code: **Write of size 4** at the top of the stack. Multiple threads share the original pointer **mem**. Although the release and access operations are protected by mutex, no object lifecycle management mechanism is established. After the thread that releases the memory executes **free()**, other threads may still access the released memory area through the old pointer. As a result, the memory is used after deallocation.

**Conclusion and summary**

There is no lifecycle constraint on the release and use of the shared memory **mem**. Although mutex is used to prevent simultaneous access, it cannot ensure that the access occurs before the release. As a result, the memory is used after multi-thread concurrent use-after-free.

**Suggestion**

1. It is recommended that the pointer be set to null after the memory is freed and deallocated, and a null pointer check be added to ensure that multi-thread concurrent use-after-free will not occur.
2. You are advised to use smart pointers to manage the object lifecycle to avoid manual control of the object release time through raw pointers.

#### Tampering of errno During Signal Processing

#### Root Cause

During the execution of the signal processing function, the **errno** status saved by the current thread may be modified, overwriting the original error code information of the main program. As a result, an incorrect cause is obtained for the subsequent error handling logic. Signals may be triggered at any time during program execution. If the signal processing function calls a function that modifies the **errno** and the original **errno** is not saved and restored in advance, the program behavior may be abnormal.

#### Problem Analysis

Tampering of **errno** during signal processing is usually caused by the following reasons:

1. If a non-asynchronous signal-safe function is called in the signal processing function, the status of the current execution context (including errno) may be modified, which may damage the error code information on which the main process depends.
2. The main program checks errno immediately after a signal is triggered.
3. The signal processing function does not save or restore errno.

The analysis process is as follows:

1. Check whether the TSan log contains the keyword **signal handler spoils errno**. Focus on whether the signal processing function tampers with **errno** or calls a non-asynchronous signal-safe function. Analyze whether the original error state of the main thread is overwritten during signal triggering, which may cause an abnormal error code or unexpected program behavior.
2. Analyze the error stack and use parsing tools such as llvm-addr2line to parse the call stack and locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the root cause based on the parsed code. Check whether a non-asynchronous signal-safe function is called in the handler and whether **errn**o is directly or indirectly modified.

#### Keywords

Based on the keyword **signal handler spoils errno** in the log, this type of problem can determined as tampering of **errno** during signal processing.

#### Case Analysis

**Case**: The errno variable is modified in the signal handler.

**Symptom**

When TSan detection is triggered during app running, the app exits unexpectedly and a TSan fault log is generated.

**Problem analysis**

1. Check the error keywords in the TSan log to determine the fault type.
  ```
  Reason:TSAN
  ==appspawn==25179==ThreadSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  ==================
  WARNING: ThreadSanitizer: signal handler spoils errno (pid=25179)
    Signal 27 handler invoked at:
      #0 0x571452818c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8188) (BuildId: 3870db3853cf3654709c6af3560552f12c8c49c6)
      #1 0x57145282c4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a82c0) (BuildId: 3870db3853cf3654709c6af3560552f12c8c49c6)
      #2 0x5714528b64  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8b60) (BuildId: 3870db3853cf3654709c6af3560552f12c8c49c6)
      #3 0x55e7931c84  (/system/lib64/platformsdk/libace_napi.z.so+0x71c80) (BuildId: 450a6d44bdb4f26d59104e95c83ef40c)
  
  SUMMARY: ThreadSanitizer: signal handler spoils errno (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8188) (BuildId: 3870db3853cf3654709c6af3560552f12c8c49c6) 
  ==appspawn==25179==Process memory map follows:
  ```
  Evidence 1: **signal handler spoils errno** indicates that the signal handler has tampered with **errno**.
  ```
  WARNING: ThreadSanitizer: signal handler spoils errno (pid=25179)
  ```
2. Analyze the root cause based on the parsed code.
  Use parsing tools such as llvm-addr2line to perform symbol parsing on the #0, #1, and #2 stack frames in the call stack and locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/CTx6SUcsTVuhra6i8XVWag/en-us_image_0000002823964091.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=67DEF8E6B79BA0B3DE17CB0B21B49B3E4C582C40FC28FD02D3913CE819E32FC6)
  The code in line 63 indicates that the signal handler function damages the original **errno** status of the main program. **errno** is used to store the error code that indicates the cause of the most recent system call or library function failure. If the signal handler function modifies **errno**, the original valid error information of the main program will be overwritten.

**Conclusion and summary**

In **MyHandler**, **errno** is assigned with value **1**, which violates the design purpose of the error code **errno**. As a result, the interrupted library function or subsequent code reads an incorrect value of **errno**, causing the signal handler to tamper with **errno**.

**Suggestion**

1. Do not use errno directly in the signal handler.
2. Use pthread_mutex to protect shared variables and replace the signal mechanism.

#### Signal Handler Calls Non-Signal-Safe Functions

#### Root Cause

A signal handler calls a non-signal-safe function, which means that a non-asynchronous signal-safe function is called in the signal handler. Asynchronous signal safety means that when a function is called by a signal handler, even if the signal interrupts the normal implementation process, the function can ensure its own state consistency and will not cause deadlocks, data corruption, or undefined behavior. When a non-asynchronous signal-safe function is executed in the signal context, it may damage the internal state and cause program exceptions.

#### Problem Analysis

If a signal handler calls a non-signal-safe function, it is often caused by the following reasons:

- The signal handler and the main program compete for the same lock.
- When the signal handler calls a memory management function, it may get into an internal state race with the interrupted memory operation.
- The signal handler modifies the global state that the main program is using.

The analysis process is as follows:

1. Check whether the TSan log contains the keyword **signal-unsafe call inside of a signal**. Focus on whether the signal handler calls non-asynchronous signal-safe functions and analyze whether these functions may cause deadlocks, data corruption, or unpredictable behavior.
2. Analyze the error stack and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the root cause based on the parsed code. For example, a function that is not allowed to be called is called in the signal context, or the signal interrupts the lock holding process and then enters the lock protection logic again, causing a deadlock risk. During the execution of an asynchronous signal, the data on which the main process depends is modified, causing status inconsistency.

#### Keywords

Based on the keyword **signal-unsafe call inside of a signal** in the log, it can be determined that this problem is that the signal handler calls non-signal-safe functions.

#### Case Analysis

**Case**: A non-signal-safe function is called in the signal processing function.

**Symptom**

When TSan detection is triggered during app running, the app exits unexpectedly and a TSan fault log is generated.

**Problem analysis**

1. Check the error keywords in the TSan log to determine the fault type.
  ```
  Reason:TSAN
  ==appspawn==1115==ThreadSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  ==================
  WARNING: ThreadSanitizer: signal-unsafe call inside of a signal (pid=1115)
      #0 0x5556ff7bd0  (/system/lib64/libclang_rt.tsan.so+0x77bcc) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
      #1 0x5717a681c0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a81bc) (BuildId: c23646f8a2d025be0ecce4de074efdd30421f56c)
      #2 0x5557000eec  (/system/lib64/libclang_rt.tsan.so+0x80ee8) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
      #3 0x5717a68a54  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a8a50) (BuildId: c23646f8a2d025be0ecce4de074efdd30421f56c)
      #4 0x55e2b2c2f8  (/system/lib64/platformsdk/libace_napi.z.so+0x6c2f4) (BuildId: 06ec1a6195a5c70310af542a69ff2ebe)
  
  SUMMARY: ThreadSanitizer: signal-unsafe call inside of a signal (/system/lib64/libclang_rt.tsan.so+0x77bcc) (BuildId: 9e4eea1ddd93d526588139cd32aca12ad326c523)
  ```
  Evidence 1: **signal-unsafe call inside of a signal** indicates that the signal handler calls a non-signal-safe function.
  ```
  WARNING: ThreadSanitizer: signal-unsafe call inside of a signal (pid=1115)
  ```
2. Analyze the root cause based on the parsed code.
  Use parsing tools such as llvm-addr2line to complete parsing of the #1 call stack and locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/Vv9Up5uhSayIDOuQnbCkuA/en-us_image_0000002824004081.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=85FB01F593317E8F2DFE54CF35A570C7D353C0F6C83069FA2BF5ADC6C369F754)
  a. Line 56: The **malloc()** function is called.
  b. Line 58: The **free()** function is called. These two functions are not asynchronous signal-safe functions. Therefore, calling them in the signal handling context may cause undefined behavior.

**Conclusion and summary**

The signal handler calls non-asynchronous signal-safe functions such as **malloc()** and **free()**. Signals may interrupt a program at any execution point. During the execution of the handler, a safe internal state of the function cannot be guaranteed. This may lead to abnormal memory management status or unpredictable program behavior. As a result, the signal handler calls non-signal-safe functions.

**Suggestion**

1. You are advised to use a pre-allocated buffer instead of malloc() or free().
2. You are advised to use the volatile sig_atomic_t flags to avoid dynamic memory operations.

#### Invalid Repeated Unlocking

#### Root Cause

Invalid repeated unlocking refers to unlocking a synchronization primitive (such as mutex) beyond its lifecycle rules. For example, repeatedly unlocking a lock, unlocking a lock that is not held, or releasing a lock by a thread that does not hold it. When the locking and unlocking operations of a lock do not match, the internal state of the synchronization primitive is damaged, which may cause undefined behavior, program errors, or thread synchronization failures.

#### Problem Analysis

Invalid repeated unlocking is usually caused by the following reasons:

1. Imbalance caused by control flow branches: In branches such as if-else, switch, and the error handling branch, the paths for obtaining and releasing locks are inconsistent.
2. Double unlocking: A lock is unlocked twice.
3. Cross-thread unlocking: A thread attempts to unlock a lock held by another thread.
4. Unlocking an unlocked lock: The program calls unlock without obtaining the lock.

The analysis process is as follows:

1. Check whether the TSan log contains the keyword **unlock of an unlocked mutex**. Pay special attention to whether a thread unlocks the same lock for multiple times, whether the locking and unlocking processes match, and whether **unlock** is called when a lock is not held, whether the lock is released in advance in an abnormal process, and whether multiple threads incorrectly release the same lock. Focus on checking the lock lifecycle management and all unlocking paths to avoid undefined behavior, program crashes, or synchronization status exceptions.
2. Analyze the error stack and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the root cause based on the parsed code.

#### Keywords

Based on the keyword **unlock of an unlocked mutex** in the log, this type of problem can determined as invalid repeated unlocking.

#### Case Analysis

**Case**: Unlocking a lock that has been unlocked or does not belong to the current thread.

**Symptom**

When TSan detection is triggered during app running, the app exits unexpectedly and a TSan fault log is generated.

**Problem analysis**

1. Check the error keywords in the TSan log to determine the fault type.
  ```
  Reason:TSAN
  ==appspawn==47165==ThreadSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  ==================
  WARNING: ThreadSanitizer: unlock of an unlocked mutex (or by a wrong thread) (pid=47165)
      #0 0x5556b960d4  (/system/lib64/libclang_rt.tsan.so+0x960d0) (BuildId: 076da34c4d416d0e2540bbbb3105ad76348edaae)
      #1 0x57134e7ff0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a7fec) (BuildId: 5b10acd6634163d6c34262d172117b894406cd26)
      #2 0x57134e7ec8  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a7ec4) (BuildId: 5b10acd6634163d6c34262d172117b894406cd26)
      #3 0x57134e88b4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a88b0) (BuildId: 5b10acd6634163d6c34262d172117b894406cd26)
      #4 0x55e8b71c84  (/system/lib64/platformsdk/libace_napi.z.so+0x71c80) (BuildId: 450a6d44bdb4f26d59104e95c83ef40c)
  
    Location is stack of main thread.
  
    Location is global '<null>' at 0x000000000000 ([stack]+0x7ef5a8)
  
    Mutex M0 (0x007fffff05a8) created at:
      #0 0x5556b7b07c  (/system/lib64/libclang_rt.tsan.so+0x7b078) (BuildId: 076da34c4d416d0e2540bbbb3105ad76348edaae)
      #1 0x57134e7e0c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a7e08) (BuildId: 5b10acd6634163d6c34262d172117b894406cd26)
      #2 0x57134e7ea4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a7ea0) (BuildId: 5b10acd6634163d6c34262d172117b894406cd26)
      #3 0x57134e88b4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3a88b0) (BuildId: 5b10acd6634163d6c34262d172117b894406cd26)
      #4 0x55e8b71c84  (/system/lib64/platformsdk/libace_napi.z.so+0x71c80) (BuildId: 450a6d44bdb4f26d59104e95c83ef40c)
  
  SUMMARY: ThreadSanitizer: unlock of an unlocked mutex (or by a wrong thread) (/system/lib64/libclang_rt.tsan.so+0x960d0) (BuildId: 076da34c4d416d0e2540bbbb3105ad76348edaae) 
  ==appspawn==47165==Process memory map follows:
  ```
  Evidence 1: **unlock of an unlocked mutex** indicates that the mutex is unlocked repeatedly.
  ```
  WARNING: ThreadSanitizer: unlock of an unlocked mutex (or by a wrong thread) (pid=47165)
  ```
2. Analyze the root cause based on the parsed code.
  Use parsing tools such as llvm-addr2line to complete parsing of the #1 and #2 call stacks and locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/BfyLZXIHTT2skkIhI-FYZw/en-us_image_0000002795404108.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED6395AA70A873C4580CDBA7A5FD4946D4FB942D04EAE08F312E4BCC15D8B2BD)
  a. Line 43: After **local_lock.unlock()** is executed for the first time, the mutex is in the unlocked state.
  b. Line 44: When **local_lock.unlock()** is called for the second time, **pthread_mutex_unlock()** attempts to unlock the mutex that is not held by any thread, causing repeated invalid unlocking.

**Conclusion and summary**

Calling **local_lock.unlock()** twice causes **pthread_mutex_unlock()** to perform an undefined operation, resulting in repeated invalid unlocking.

**Suggestion**

1. You are advised to use mutex to manage the lock status.
2. Add the is_locked check protection to prevent repeated unlocking.

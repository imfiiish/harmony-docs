---
title: "Principles of Out-of-Bounds Access Detection Tools"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle
fileName: bpta-stability-address-sanitizer-principle
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Out-of-Bounds Access Detection"
updated: "2026-11-23 13:53:55"
---
# Principles of Out-of-Bounds Access Detection Tools

#### ASan Detection Principles

To maximize performance, C/C++ compilers and operating system runtime environments (on Windows, Linux, and macOS) do not perform safety detection on memory operations. This can lead to undetected memory-related issues. Address Sanitizer (ASan) addresses this gap. Integrated into DevEco Studio, ASan enables the detection of out-of-bounds access in C/C++ code and display error stack details and problematic code lines in FaultLog. Common errors detected by ASan include heap-buffer-overflow, stack-buffer-overflow/underflow, heap-use-after-free, and double-free. For details, see [Detectable Error Types](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-asan-detection#section12508111110451) of ASan.

#### How to Implement

ASan primarily consists of two core components: an instrumentation module and a runtime library.

The instrumentation module provides the following features:

- For stack memory allocation, ASan instruments code to create additional redzones that act as boundaries for safety checks. It also utilizes shadow memory to track the accessibility of these memory regions.
- For every memory access (read/write), ASan instruments code to verify the validity of the operation, ensuring that the access is neither out-of-bounds nor targeting uninitialized memory.

The runtime library provides the following features:

- ASan intercepts calls to malloc or free functions. During malloc execution, it allocates extra memory for redzones and poisons the corresponding shadow memory, while the shadow memory for the major allocated region remains unpoisoned.
- Upon calling free or delete, ASan poisons all allocated memory regions and places them into a FIFO quarantine queue. This ensures that the memory is not reallocated for a specific period.

Summary: ASan instruments code during compilation and monitors shadow memory values at runtime to determine whether a memory error has occurred.

#### Shadow Mechanism

ASan utilizes shadow memory at runtime to track memory states and detect invalid memory operations. By default, ASan employs a scale-of-8 mapping, where every 8 bytes of app memory are mapped to 1 byte of shadow memory. When calling **malloc(13)**, ASan allocates 16 bytes of valid memory (aligning the 13-byte request to the nearest 8-byte boundary) and inserts 8-byte redzones both before and after the allocation, as illustrated below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/iUNFN6CxQLeyiwoyXL5KaA/en-us_image_0000002795565298.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=41975ED6E7F2B73DC4512804EBAD2AD92E60D1822C1C27A0402A87A9C82560D2)

The log includes **Shadow byte legend** which defines the specific meaning of each shadow byte. Each shadow byte represents an 8-byte block of app memory. These bytes provide a detailed map of memory accessibility, enabling precise diagnosis of memory errors.

```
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

| Value | Name | Description |
| --- | --- | --- |
| 00 | Addressable | Valid memory, which is accessible for read/write. |
| 01-07 | Partially addressable | Partially accessible bytes. The first *k* bytes are accessible, while the remaining 8 – *k* bytes are not. For example, **03** means the first 3 bytes are valid and the last 5 are redzones. |
| fa | Heap left redzone | Redzone to the left of a heap object (often used for the right redzone as well). |
| fd | Freed heap region | Freed heap memory region, where access triggers a use-after-free error. |
| f1 | Stack left redzone | Redzone to the left of a stack variable, which is used to detect stack buffer underflows. |
| f2 | Stack mid redzone | Quarantine region between stack variables, which is used to prevent cross-variable overflows. |
| f3 | Stack right redzone | Redzone to the right of a stack variable, which is used to detect stack buffer overflows. |
| f5 | Stack after return | Local variable used after the function returns, where access triggers a stack-use-after-return error. |
| f8 | Stack use after scope | Memory accessed after a variable has gone out of scope. |
| f9 | Global redzone | Redzone surrounding global variables, used to detect global buffer overflows, where access triggers a global-overflow error. |
| f6 | Global init order | Initialization order of global variables, where access triggers an initialization-order-fiasco error. |
| f7 | Poisoned by user | Memory region manually poisoned via the **ASAN_POISON_MEMORY_REGION** API to mark it as inaccessible, where access triggers a use-after-poison error. |
| fc | Container overflow | Overflow buffer for container objects (such as **std::vector**). |
| ac | Array cookie | Metadata region allocated for dynamic arrays (storing information such as array size). |
| bb | Intra object redzone | Redzone between members within an object, which is enabled via **-fsanitize-address-field-padding**. |
| fe | ASan internal | Reserved region for ASan's internal data structures, where app access triggers an error. |
| ca | Left alloca redzone | Redzone to the left of memory allocated via **alloca()**. |
| cb | Right alloca redzone | Redzone to the right of memory allocated via **alloca()**. |

#### Quarantine Mechanism

ASan's detection of UAF errors relies on the quarantine. When the **free()** function is called, the entire memory region is marked as inaccessible and placed into the quarantine, preventing it from being immediately reallocated via **malloc** to the app. Currently, the quarantine is implemented as a FIFO queue with a default capacity of 256 MB, which can be adjusted via the **quarantine_size_mb** parameter in **asan.option**.

- The quarantine does not retain freed objects indefinitely. Once quarantine_size_mb reaches the upper limit (256 MB by default), the associated memory blocks are made available for reallocation. When a block is reallocated, access by its original owner will not trigger an error, as the corresponding shadow memory is no longer 0xfd. This represents a known missed detection case in ASan.
- For programs with high-frequency memory allocation and release, it is recommended that tune the quarantine_size_mb appropriately to improve detection accuracy while maintaining performance.
- The quarantine may increase the runtime memory footprint, which is a deliberate trade-off ASan makes to enhance its memory error detection capabilities.

For details, see LLVM [AddressSanitizer documentation](https://clang.llvm.org/docs/AddressSanitizer.html).

#### HWASan Detection Principles

#### How to Implement

Hardware-assisted Address Sanitizer (HWASan) is a memory error detection toolkit provided by LLVM Clang. It is designed to detect common memory access errors in C/C++. Compared with ASan, HWASan offers significant improvements in performance and memory. Relying on the compiler's address tagging feature, HWASan allows apps to store custom data in the 8-bit top byte of a virtual address and the 8-bit top byte is ignored when the CPU operates on the virtual address. The principles by which HWASan detects out-of-bounds access are as follows:

1. The entire virtual memory space is partitioned into user memory and shadow memory at a 16:1 ratio. The base addresses of all memory objects (including heap, stack, and global objects) are 16-byte aligned. This ensures that every 16 bytes of user memory maps directly to exactly 1 byte of shadow memory.
2. Upon object allocation, a random 8-bit tag is embedded into the 8-bit top byte of the object's virtual address. Simultaneously, this same tag is stored in the corresponding shadow memory.
3. The compiler instruments checks before every load or store operation, which compares the tag embedded in the virtual address's 8-bit top byte against the tag stored in the corresponding shadow memory.
4. When an object is reclaimed, a new random tag is assigned to its shadow memory region. Any subsequent access using the old pointer will result in a tag mismatch, triggering an exception.

For an allocated object smaller than 16 bytes, the unused memory is not allocated to other objects. In this case, the shadow memory stores the actual size of the allocated object, while the tag itself is stored in the last byte of the 16-byte granule.

Common errors detected by HWASan include stack-buffer-overflow/underflow, stack-use-after-return, and heap-buffer-overflow. For details, see [Detectable Error Types](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-hwasan-detection#section207321025115510) of HWASan.

#### Key Features

HWASan can detect the same range of memory errors as ASan:

- Stack and heap buffer overflow/underflow.
- Heap use-after-free errors.
- Double-free and invalid-free errors

Compared with ASan, HWASan offers the following advantages:

- HWASan does not require a redzone to detect buffer overflows, greatly reducing memory consumption and avoiding the cases of undetected buffer overflows that can occur with ASan.
- HWASan does not require a quarantine for use-after-free detection, avoiding missed detections that ASan may encounter.
- HWASan can also detect access to stack memory after a function returns.

#### Tagging and Shadow Mechanisms

The tagging mechanism is the core of HWASan. Leveraging the processor's Top Byte Ignore (TBI) feature, HWASan identifies memory objects by embedding a randomly generated tag into the top byte (usually 8 bits) of the memory address. This tag is shared with the pointer to the memory object, enabling consistency checks during memory access.

- Tag generation during allocation: When the program allocates memory, HWASan generates a random 8-bit tag for the memory object. This tag value is stored within the top byte of the object's virtual address.
- Tag synchronization for pointers: The pointer to the memory object is assigned the same tag value. Consequently, when the program accesses the object, the tag in the pointer must match the tag associated with the memory object; otherwise, an error is triggered and reported in HWASan logs.
- Tag storage in shadow memory: Beyond storing tags in pointers, HWASan maintains a corresponding tag for each memory object in shadow memory. Shadow memory acts as an auxiliary storage area for memory object tags, with a mapping of 1 byte of shadow memory for every 16 bytes of app memory. For allocations smaller than 16 bytes, known as short granules, HWASan applies a specialized handling of the shadow memory. The shadow memory stores the actual length of the allocation, while the tag itself is stored in the last byte of that 16-byte memory granule.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/GrH7nJtRQX29YbQX8OO9NA/en-us_image_0000002823965343.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFC45DACE885210AB4D839BEE523F5D778FDDE5C965C13E4A249B5B3919D7F7C)

For details, see LLVM [Hardware-assisted AddressSanitizer documentation](https://clang.llvm.org/docs/HardwareAssistedAddressSanitizerDesign.html).

#### MemDebug Detection Principles

#### How to Implement

The MemoryDebug detection mechanism combines memory quarantine with poisoning. By leveraging HWASan's tagging, MemoryDebug is specifically designed to detect heap errors within libraries uninstrumented by HWASan while not affecting code modules that have been instrumented. The core logic involves placing freed memory into a quarantine to prevent immediate reallocation. In quarantine, the memory is poisoned with special values and is, in theory, inaccessible for read/write operations. When the quarantine reaches capacity limit or a thread exits, a portion or all of the quarantined memory is freed back to the allocator. During this transition, the poisoned values are validated. If the values have been modified, a use-after-free error is triggered.

1. Double-free
  Leveraging the HWASan mechanism, random tags are generated for both the pointer and shadow memory during allocation and release. When memory is freed, the pointer's tag is validated against the corresponding shadow memory tag. A mismatch triggers a use-after-free error. Theoretically, there is a 1/256 probability of identical tags, meaning there is a 1/256 probability of a missed detection.
2. Use-after-free (write)
  This also relies on the poisoning and quarantine mechanisms. Upon being freed, memory is poisoned with a specific poison value (e.g., **0x55**) and placed in quarantine to prevent reallocation. If a subsequent write operation modifies the memory content, the error is not reported immediately. Instead, the violation is detected when the memory is actually freed from the quarantine and returned to the allocator. If the content does not match the designated poison value, a UAF (write) error is identified. Because this is a deferred detection method, it cannot provide the call stack execution context at the point of failure.
3. Heap-buffer-overflow
  Overflows cannot be directly detected by MemoryDebug. When an out-of-bounds write occurs, it may modify the value in an adjacent chunk. If the modified chunk has been freed and filled and is still in the quarantine, the overflow will be detected when the chunk is returned to the allocator after leaving the quarantine. However, the site cannot be detected. Additionally, under the HWASan mechanism, if an allocated chunk contains a tail, an overflow write will corrupt the poisoned **tail_magic**. This corruption is subsequently detected when the chunk is freed into the quarantine. This mechanism cannot detect the overflow/underflow event at the point of failure.

#### GWP-ASan Detection Principles

While ASan effectively locates memory violations during development, its significant performance and memory overhead make it unsuitable for production. GWP-ASan detects a subset of these violations with negligible overhead, allowing for production deployment and eliminating the need for separate reproduction using ASan.

#### How to Implement

GWP-ASan functions as a memory allocator designed to detect use-after-free and heap-buffer-overflow bugs. When enabled, GWP-ASan randomly samples heap allocations and places them into a dedicated memory region to capture elusive heap corruption errors. Given a sufficiently large user base, GWP-ASan can uncover memory safety issues that escape conventional testing, even at low sampling rates. Common GWP-ASan exception types include double-free, user-after-free, and invalid-free-left. For details, see [GWP-ASan: Detecting Memory Errors](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gwpasan-detection).

GWP-ASan works by instrumenting the memory allocator. It utilizes probabilistic sampling to randomly select a fraction of allocations for protection, striking a balance between performance efficiency and error detection coverage.

When an allocation is sampled by GWP-ASan, it is performed in a page-aligned manner. GWP-ASan detects illegal memory accesses by manipulating page-level permissions. If the permissions of a page are set to unreadable and unwritable, any attempt to read from or write to that page will cause the process to receive a SIGSEGV error signal.

**Implementation mechanism**

GWP-ASan works by hooking into memory allocation paths (e.g., malloc, calloc, and realloc). It utilizes [GuardedPoolAllocator](https://gitcode.com/openharmony/third_party_llvm-project/blob/master/compiler-rt/lib/gwp_asan/guarded_pool_allocator.cpp) to manage memory allocations, which ensures that each allocated block is flanked by guard pages.

During initialization, GWP-ASan pre-allocates a guarded pool based on a specified number of slots as shown in the figure below. Each guard page is set to be unreadable and unwritable to detect heap buffer overflows and underflows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/ueY0H6nTQ_6xIuGoc3zhBQ/en-us_image_0000002795405360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5BCE8A1A7CDE49F0A3409E2E14F621351B835DF41BA03E089E897EA9FBDF23D)

Once the hooks are active, the allocator randomly decides whether a heap allocation request should be handled by GWP-ASan or the native system allocator. If GWP-ASan is selected, the memory is allocated into an available slot with randomized left or right alignment while the allocation call stack is recorded.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/pU1doU6aSeCjb-t-lfDYgQ/en-us_image_0000002824005333.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=630B621747DF1DEF6DE52FC352D9916BB8F4139E0957A80D1CC7E71A1909F0E4)

When memory is freed, GWP-ASan first determines if the target memory address resides within its guarded pool. If it does, the memory chunk and its corresponding slot are freed, the slot page is set to be unreadable and unwritable, and the freed call stack is recorded. Once the slot is returned to the idle pool, it becomes available for future reallocation. The stack information is recorded in the metadata.

For details, see LLVM [GWP AddressSanitizer documentation](https://llvm.org/docs/GwpAsan.html).

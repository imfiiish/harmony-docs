---
title: "Typical Out-of-Bounds Access Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-catagory
fileName: bpta-stability-address-sanitizer-catagory
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Out-of-Bounds Access Detection"
updated: "2026-11-23 13:53:46"
---
# Typical Out-of-Bounds Access Issues

#### heap-use-after-free

**Definition**

This occurs when heap memory is accessed for read or write operations after it has been freed. This behavior can lead to undefined behavior, data corruption, or even remote code execution. The cause is that developers fail to manage the memory lifecycle correctly, leaving behind dangling pointers that are subsequently used during code execution.

Detecting UseAfterFree errors requires:

1. Memory regions that have been freed must be marked with a special state.
2. Freed memory regions must be placed in a quarantine zone for a period to prevent the scenario where, by the time an error occurs, the region has already been reallocated to another use via malloc. If reallocated, the UseAfterFree error might be missed.

**Impact**

This can lead to security vulnerabilities in the application, posing risks of functional abnormalities or even crashes.

**Sample Code**

The following is the sample code for heap-use-after-free:

```
int HeapUseAfterFree()
{
    int *array = new int[100];
    delete[] array;
    return array[5];
}
```

**ASan Log Example**

For such logs, focus on three key pieces of information: the allocation location, the deallocation location, and the access location. First, find the context where the program accessed the freed memory. This is usually at the beginning of the log, indicated by **READ of size ...** or **WRITE of size ...**, specifying the type and size of the illegal access, along with the call stack information when triggered. Then, look below for **previously allocated by** to locate where this memory was initially allocated and for **freed by** to determine when this memory was freed.

To further verify whether the memory state is as expected, ASan also provides auxiliary information from **shadow memory**. As shown in the log example, the line pointed to by **=>** has a byte value marked with brackets, for example, **[fd]**. This represents the value of **shadow memory** corresponding to the faulty memory address. **fa** preceding it indicates the heap left redzone, which is a remnant from when this region was valid. There are 50 consecutive **fd** values; each shadow memory byte corresponds to eight normal memory bytes, so the total size of the freed memory is 400 bytes (50 × 8).

```
=================================================================
==6254== ERROR: AddressSanitizer: heap-use-after-free on address 0x603e0001fc64 at pc 0x417f6a bp 0x7fff626b3250 sp 0x7fff626b3248
READ of size 4 at 0x603e0001fc64 thread T0
    #0 0x417f69 in main example_UseAfterFree.cc:5
    #1 0x7fae62b5076c (/lib/x86_64-linux-gnu/libc.so.6+0x2176c)
    #2 0x417e54 (a.out+0x417e54)
0x603e0001fc64 is located 4 bytes inside of 400-byte region [0x603e0001fc60,0x603e0001fdf0)
freed by thread T0 here:
    #0 0x40d4d2 in operator delete[](void*) /home/kcc/llvm/projects/compiler-rt/lib/asan/asan_new_delete.cc:61
    #1 0x417f2e in main example_UseAfterFree.cc:4
previously allocated by thread T0 here:
    #0 0x40d312 in operator new[](unsigned long) /home/kcc/llvm/projects/compiler-rt/lib/asan/asan_new_delete.cc:46
    #1 0x417f1e in main example_UseAfterFree.cc:3
Shadow bytes around the buggy address:
  0x1c07c0003f30: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  0x1c07c0003f40: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  0x1c07c0003f50: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  0x1c07c0003f60: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  0x1c07c0003f70: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
=>0x1c07c0003f80: fa fa fa fa fa fa fa fa fa fa fa fa[fd]fd fd fd
  0x1c07c0003f90: fd fd fd fd fd fd fd fd fd fd fd fd fd fd fd fd
  0x1c07c0003fa0: fd fd fd fd fd fd fd fd fd fd fd fd fd fd fd fd
  0x1c07c0003fb0: fd fd fd fd fd fd fd fd fd fd fd fd fd fd fa fa
  0x1c07c0003fc0: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  0x1c07c0003fd0: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
```

#### stack-use-after-return

**Definition**

This occurs in concurrent scenarios where the stack memory in thread A is freed and the memory on the stack is still passed to thread B, which continues to perform read or write operations on that memory address. This behavior may cause abnormalities when thread B uses it, triggering a CPP_CRASH error.

**Impact**

This can lead to security vulnerabilities in the application, posing risks of functional abnormalities or even crashes.

**Sample Code**

The following is the sample code for stack-use-after-return:

```
int *ptr;

__attribute__((noinline))
void FunctionThatEscapesLocalObject()
{
    int local[100];
    ptr = &local[0];
    printf("address: %p", local);
}

int StackUseAfterReturn(int argc)
{
    FunctionThatEscapesLocalObject();
    return ptr[argc];
}
```

**ASan Log Example**

As shown below, the final erroneous **shadow memory** value is **f5**, indicating that this is a memory region accessed after the function returned.

```
=================================================================
==52583==ERROR: AddressSanitizer: stack-use-after-return on address 0x007a50590c2c at pc 0x007bfe89a5d8 bp 0x007fe7bfd590 sp 0x007fe7bfd588
READ of size 4 at 0x007a50590c2c thread T0 (e.myapplication)
    #0 0x7bfe89a5d4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x5a5d4) (BuildId: 7bd557d1f1104b6d2201c007074c00b2d049f2fa)
    #1 0x7adafcc4a4  (/system/lib64/platformsdk/libace_napi.z.so+0x4c4a4) (BuildId: 885449edb5de58e60c275a3b46d06982)
    #2 0x7af82232c8  (/system/lib64/module/arkcompiler/stub.an+0x5c82c8)
    #3 0x7af7c6bae0  (/system/lib64/module/arkcompiler/stub.an+0x10ae0)

Address 0x007a50590c2c is located in stack of thread T0 (e.myapplication) at offset 44 in frame
    #0 0x7bfe896f10  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x56f10) (BuildId: 7bd557d1f1104b6d2201c007074c00b2d049f2fa)

  This frame has 1 object(s):
    [32, 432) 'local' (line 345) <== Memory access at offset 44 is inside this variable
HINT: this may be a false positive if your program uses some custom stack unwind mechanism, swapcontext or vfork
      (longjmp and C++ exceptions *are* supported)
SUMMARY: AddressSanitizer: stack-use-after-return (/data/storage/el1/bundle/libs/arm64/libentry.so+0x5a5d4) (BuildId: 7bd557d1f1104b6d2201c007074c00b2d049f2fa) 
Shadow bytes around the buggy address:
  0x001f4a0b2130: f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5
  0x001f4a0b2140: f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5
  0x001f4a0b2150: f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5
  0x001f4a0b2160: f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5
  0x001f4a0b2170: f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5
=>0x001f4a0b2180: f5 f5 f5 f5 f5[f5]f5 f5 f5 f5 f5 f5 f5 f5 f5 f5
  0x001f4a0b2190: f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5
  0x001f4a0b21a0: f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5
  0x001f4a0b21b0: f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5 f5
  0x001f4a0b21c0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x001f4a0b21d0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
```

#### overflow

**Definition**

This occurs when the data exceeds the allocated memory space or the range that a data type can represent. Overflow issues can be found in multiple areas, including but not limited to integer overflow and stack overflow.

- Integer overflow: This occurs when the value of an integer variable exceeds the range it can represent, for example, when the value of a signed 8-bit integer variable exceeds the range of -128 to 127.
- Stack overflow: This occurs when function calls involve excessively deep recursion or overly long input data, which exhausts the available stack space.

Detecting HeapBufferOverflow errors requires:

- A properly configured heap requires redzones of specific lengths to be inserted before and after it. The shadow memory corresponding to these redzones must be marked with a special state. In ASan implementation, the redzones are marked as 0xfa.

**Impact**

Overflow issues may cause:

1. Data errors: When a variable cannot accommodate a value beyond its range, the content stored in the variable is truncated or altered, leading to incorrect data calculations.
2. Program crashes: When a program attempts to allocate space beyond the available memory range, the operating system might forcibly terminate the program, causing a crash or abnormal termination.
3. Performance issues: During high-volume data processing, overflow issues may lead to slow program execution or excessive resource consumption.

**Sample Code**

The following is the sample code for heap-buffer-overflow:

```
int HeapBufferOverflow()
{
    char* buffer;
    buffer = (char *)malloc(100);
    *(buffer + 101) = 'n';
    *(buffer + 102) = 'n';
    free(buffer);
    printf("address: %p", buffer);
    return buffer[1];
}
```

**ASan Log Example**

As shown below, the final erroneous **shadow memory** value is **0x4**, indicating that only the first four bytes of the normal memory corresponding to this shadow memory are addressable. Preceding the **0x4** shadow memory are twelve **0x0** values, indicating that the preceding 12 memory regions (each region having 8 bytes) are fully addressable. Therefore, the total addressable size is 100 bytes (12 × 8 + 4 = 100), which matches the size malloced in the code. The error occurred because address **0x00609ee303e5** attempted to access the fifth byte of the last region, but only the first four bytes of that region are addressable. Since what follows **0x4** is **0xfa**, this error is classified as a HeapBufferOverflow.

```
=================================================================
==appspawn==7656==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x00609ee303e5 at pc 0x007bb8897c18 bp 0x007e02723fa0 sp 0x007e02723f98
WRITE of size 1 at 0x00609ee303e5 thread T0 (e.myapplication)
    #0 0x7bb8897c14  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x57c14) (BuildId: 9e7ce7cc7ace9cc03f6720335ea2147c140eff23)
    #1 0x7b2966afcc  (/system/lib64/platformsdk/libace_napi.z.so+0x6afcc) (BuildId: 24e2a6bc2f2ee3af0a8e42bd42959091)
    #2 0x7badbd710c  (/system/lib64/module/arkcompiler/stub.an+0xdd710c)
    #3 0x7bace19d20  (/system/lib64/module/arkcompiler/stub.an+0x19d20)

0x00609ee303e5 is located 1 bytes to the right of 100-byte region [0x00609ee30380,0x00609ee303e4)
allocated by thread T0 (e.myapplication) here:
    #0 0x5a9d912678  (/system/lib64/libclang_rt.asan.so+0xd2678) (BuildId: 41a3c185ba5b0e795c1b5cc5f6d5680c5c523d3c)
    #1 0x7bb8897bb8  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x57bb8) (BuildId: 9e7ce7cc7ace9cc03f6720335ea2147c140eff23)
    #2 0x7b2966afcc  (/system/lib64/platformsdk/libace_napi.z.so+0x6afcc) (BuildId: 24e2a6bc2f2ee3af0a8e42bd42959091)
    #3 0x7badbd710c  (/system/lib64/module/arkcompiler/stub.an+0xdd710c)
    #4 0x7bace19d20  (/system/lib64/module/arkcompiler/stub.an+0x19d20)

SUMMARY: AddressSanitizer: heap-buffer-overflow (/data/storage/el1/bundle/libs/arm64/libentry.so+0x57c14) (BuildId: 9e7ce7cc7ace9cc03f6720335ea2147c140eff23) 
Shadow bytes around the buggy address:
  0x001c13dc6020: fa fa fa fa fa fa fa fa 00 00 00 00 00 00 00 00
  0x001c13dc6030: 00 00 00 00 00 00 00 00 fa fa fa fa fa fa fa fa
  0x001c13dc6040: fd fd fd fd fd fd fd fd fd fd fd fd fd fd fa fa
  0x001c13dc6050: fa fa fa fa fa fa fa fa fd fd fd fd fd fd fd fd
  0x001c13dc6060: fd fd fd fd fd fd fa fa fa fa fa fa fa fa fa fa
=>0x001c13dc6070: 00 00 00 00 00 00 00 00 00 00 00 00[04]fa fa fa
  0x001c13dc6080: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  0x001c13dc6090: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  0x001c13dc60a0: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  0x001c13dc60b0: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  0x001c13dc60c0: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
```

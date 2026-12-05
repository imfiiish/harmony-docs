---
title: "UBSan: Detecting Undefined Behavior"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ubsan-detection
fileName: bpta-stability-ubsan-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection"
updated: "2026-11-23 13:53:37"
---
# UBSan: Detecting Undefined Behavior

#### Technical Overview

Undefined behavior in code might seem harmless at first, but it can lead to program crashes or errors as code complexity grows, making the root cause difficult to pinpoint. Undefined Behavior Sanitizer (UBSan) is a tool designed to identify such behavior and assist in resolving runtime errors stemming from undefined behavior.

Common undefined behavior types detectable by UBSan include: store to misaligned address, member access within misaligned address, invalid value for type **bool**, and division by zero. For details, see [Detectable Error Types](#section124211321406).

#### Constraints

ASan, TSan, UBSan, and HWASan cannot be enabled simultaneously; only one of these sanitizers can be active at a time.

#### Enabling UBSan

The following describes two methods for enabling UBSan, each covering both DevEco Studio and pipeline scenarios.

#### Method 1

**DevEco Studio Scenario**

Choose **Run** > **Edit Configurations** > **Diagnostics** and select **UndefinedBehaviorSanitizer**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/vIujPIPzQIarY8YxmmpNkw/en-us_image_0000002795565624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6F572F2A0DCDE7F29077448FF829877E0D673C67A0DE6935C11B6C3A0D2D131)

**Pipeline Scenario**

Add **ohos-enable-ubsan=true** to the end of the hvigorw command and run the command. For details about other options, see [Using hvigorw](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-commandline).

```
hvigorw [taskNames...] ohos-enable-ubsan=true  <options>
```

#### Method 2

**DevEco Studio Scenario**

In the module where UBSan needs to be enabled, add build parameters to enable UBSan instrumentation. Specifically, in the **build-profile.json5** file of the module, add the following:

```
"arguments": "-DOHOS_ENABLE_UBSAN=ON"
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/rL0TxrvsTSe5K3Ie7-M5ww/en-us_image_0000002795405682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=876E868D79C5FA201E85AE7D11D951A1CF96A20D12B164C55D1D0BB775B8CB14)

**Pipeline Scenario**

After configuring the UBSan options in **AppScope/app.json5** and the module-level **build-profile.json5** file, directly execute the hvigorw command. For more options, see [Using hvigorw](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-commandline).

```
hvigorw [taskNames...]  <options>
```

The checkbox selection in DevEco Studio (method 1) overrides the UBSan setting in **app.json5**. Thus, UBSan remains enabled even if its option is set to **false** in **app.json5**.

#### Detectable Error Types

#### store to misaligned address

**Background**

Use of a misaligned pointer or reference address for a variable

**Example of Incorrect Code**

```
int8_t *buffer = static_cast<int8_t*> (malloc(64));
int32_t *pointer = (int32_t *)(buffer + 1);
*pointer = 42;
```

**Impact**

This can lead to security vulnerabilities in the application and risks of crashes.

When UBSan is enabled, executing the demo function triggers a UBSan error in the fault log: runtime error: store to misaligned address.

**Troubleshooting**

If the project code is available, enable UBSan and run in debug mode to reproduce the error. This triggers UBSan, and you can click the hyperlink in the stack trace to locate the erroneous code.

```
Reason:UBSAN
E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:8:5: runtime error: store to misaligned address 0x005acba55c01 for type 'int32_t' (aka 'int'), which requires 4 byte alignment
0x005acba55c01: note: pointer points here
 00 00 00  00 00 00 00 00 00 00 00  1f dd b2 e1 57 0f 44 58  08 6e 61 6d 65 00 00 00  a0 86 01 00 00
              ^ 
    #0 0x5bd3f020e8  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x20e8) (BuildId: cb738bedadc1fbdf663f3584c3546b3a16cf896d)
    #1 0x5ab8a7d908  (/system/lib64/platformsdk/libace_napi.z.so+0x3d908) (BuildId: fbb88ca45aa4ffefe148b9838dfd0db7)
    #2 0x5acfc6ca98  (/system/lib64/module/arkcompiler/stub.an+0x42ca98)
    #3 0x5acf84be54  (/system/lib64/module/arkcompiler/stub.an+0xbe54)

SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:8:5 in 
==com.example.mycppubsan==25467==Process memory map follows:
	0x001a60000000-0x001a90000000	[anon:ArkTS MemPoolCache]
	0x002890000000-0x002890080000	[anon:ArkTS Heap25467non movable space]
```

**Solution**

Ensure the memory address pointed to by the pointer is correctly aligned. For example, if a type requires 4-byte alignment, its address must be a multiple of 4.

**Suggestion**

Avoid assignment via address plus offset and ensure pointer byte alignment.

#### member access within misaligned address

**Background**

Use of a misaligned pointer or reference address for a member (such as a struct member)

**Example of Incorrect Code**

```
struct A {
    int32_t i32;
    int64_t i64;
};

int8_t *buffer = static_cast<int8_t*>(malloc(32));
struct A *pointer = (struct A *)(buffer + 1);
pointer->i32 = 7;
```

**Impact**

This can lead to security vulnerabilities in the application and risks of crashes.

When UBSan is enabled, executing the demo function triggers a UBSan error in the fault log: runtime error: member access within misaligned address.

**Troubleshooting**

If the project code is available, enable UBSan and run in debug mode to reproduce the error. This triggers UBSan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

```
Reason:UBSAN
E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:14:14: runtime error: member access within misaligned address 0x005be8bbb061 for type 'struct A', which requires 8 byte alignment
0x005be8bbb061: note: pointer points here
 00 00 00  00 00 00 00 00 00 00 00  6e 6e 65 63 74 69 6f 6e  00 00 00 00 00 00 00 00  00 00 00 00 00
              ^ 
    #0 0x5cf0b42128  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2128) (BuildId: d6de121f4d1e5fef552a5ff31b02d78637bd108f)
    #1 0x5bdc73d908  (/system/lib64/platformsdk/libace_napi.z.so+0x3d908) (BuildId: fbb88ca45aa4ffefe148b9838dfd0db7)
    #2 0x5bec62ca98  (/system/lib64/module/arkcompiler/stub.an+0x42ca98)
    #3 0x5bec20be54  (/system/lib64/module/arkcompiler/stub.an+0xbe54)

SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:14:14 in 
==com.example.mycppubsan==34776==Process memory map follows:
	0x001d00000000-0x001d30000000	[anon:ArkTS MemPoolCache]
```

**Solution**

Ensure the memory address pointed to by the pointer is correctly aligned. For example, if a type requires 4-byte alignment, its address must be a multiple of 4.

**Suggestion**

Avoid assignment via address plus offset and ensure pointer byte alignment.

#### not a valid value for type 'bool'

**Background**

Use of a **bool** value that is neither **true** nor **false**, typically caused by improper type conversion, such as using an integer or a pointer as a **bool** value

**Example of Incorrect Code**

```
int res = 2;
bool *predicate = (bool *)&res;
if (*predicate) { // Error: variable is not a valid Boolean
    res+=2;
}
```

**Impact**

This can lead to security vulnerabilities in the application and risks of crashes.

When UBSan is enabled, executing the demo function triggers a UBSan error in the fault log.

**Troubleshooting**

If the project code is available, enable UBSan and run in debug mode to reproduce the error. This triggers UBSan, and you can click the hyperlink in the stack trace to locate the code line.

```
Reason:UBSAN
E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:14:9: runtime error: load of value 2, which is not a valid value for type 'bool'
    #0 0x5bf7842114  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2114) (BuildId: bdc801021450256f3247301024c66ba35759bd8e)
    #1 0x5adb1bd908  (/system/lib64/platformsdk/libace_napi.z.so+0x3d908) (BuildId: fbb88ca45aa4ffefe148b9838dfd0db7)
    #2 0x5af332ca98  (/system/lib64/module/arkcompiler/stub.an+0x42ca98)
    #3 0x5af2f0be54  (/system/lib64/module/arkcompiler/stub.an+0xbe54)

SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:14:9 in 
==com.example.mycppubsan==61094==Process memory map follows:
0x001bb0000000-0x001be0000000	[anon:ArkTS MemPoolCache]
```

**Solution**

Use proper type conversion.

**Suggestion**

Avoid improper type conversion.

#### index xxx out of bounds for type xxx

**Background**

Out-of-bounds access on a fixed-length array

**Example of Incorrect Code**

```
int array[5];
for (int i = 0; i <= 5; ++i) {
    array[i] += 1; // Error: out-of-bounds access on the last iteration
}
```

**Impact**

This can lead to security vulnerabilities in the application and risks of crashes.

When UBSan is enabled, executing the demo function triggers a UBSan error in the fault log.

**Troubleshooting**

If the project code is available, enable UBSan and run in debug mode to reproduce the error. This triggers UBSan, and you can click the hyperlink in the stack trace to locate the erroneous code.

```
Reason:UBSAN
E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:14:9: runtime error: index 5 out of bounds for type 'int[5]'
    #0 0x5c2e6820f0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x20f0) (BuildId: ee21ab192e41eb5f030d33e86321164eb1171fae)
    #1 0x5b1217d908  (/system/lib64/platformsdk/libace_napi.z.so+0x3d908) (BuildId: fbb88ca45aa4ffefe148b9838dfd0db7)
    #2 0x5b2a46ca98  (/system/lib64/module/arkcompiler/stub.an+0x42ca98)
    #3 0x5b2a04be54  (/system/lib64/module/arkcompiler/stub.an+0xbe54)

SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:14:9 in 
==com.example.mycppubsan==555==Process memory map follows:
	0x001c60000000-0x001c90000000	[anon:ArkTS MemPoolCache]
```

**Solution**

Ensure that the index used for accessing a fixed-length array does not exceed its maximum index.

**Suggestion**

Validate the access position against the array length before accessing.

#### xxx is outside the range of representable values of type 'int'

**Background**

Overflow caused by floating-point conversion

**Example of Incorrect Code**

```
double n = 10e50;
int m = (int)n;
```

**Impact**

This can lead to security vulnerabilities in the application and risks of crashes.

When UBSan is enabled, executing the demo function triggers a UBSan error in the fault log.

**Troubleshooting**

When UBSan is enabled, executing the demo function triggers a UBSan error in the fault log: runtime error: 1e+51 is outside the range of representable values of type 'int'.

```
Reason:UBSAN
E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:13:18: runtime error: 1e+51 is outside the range of representable values of type 'int'
    #0 0x5bd2602080  (/data/storage/el1/bundle/patch_3000001/libs/arm64/libentry.so+0x2080) (BuildId: 17cfd563ada1f6699d9c7369d90e109ffae4ee1b)
    #1 0x5ab6cbd908  (/system/lib64/platformsdk/libace_napi.z.so+0x3d908) (BuildId: fbb88ca45aa4ffefe148b9838dfd0db7)
    #2 0x5ace06ca98  (/system/lib64/module/arkcompiler/stub.an+0x42ca98)
    #3 0x5acdc4be54  (/system/lib64/module/arkcompiler/stub.an+0xbe54)

SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:13:18 in 
==com.example.mycppubsan==9054==Process memory map follows:
	0x001ab0000000-0x001ae0000000	[anon:ArkTS MemPoolCache]
```

**Solution**

Use a data type with a larger range.

**Suggestion**

Check the value before explicit type conversion to prevent overflow.

#### division by zero

**Background**

Division by zero operation

**Example of Incorrect Code**

```
int sum = 10;
for (int i = 0; i < 64; ++i) {
    sum /= i; 
}
```

**Impact**

This can lead to security vulnerabilities in the application and risks of crashes.

When UBSan is enabled, executing the demo function triggers a UBSan error in the fault log: runtime error: division by zero.

**Troubleshooting**

If the project code is available, enable UBSan and run in debug mode to reproduce the error. This triggers UBSan, and you can click the hyperlink in the stack trace to locate the code line and identify the erroneous code position.

```
Reason:UBSAN
E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:12:14: runtime error: division by zero
    #0 0x5ba7a01ff4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x1ff4) (BuildId: 4d6b1a9e31b1ab325be3aabdd184a22476349eaf)
    #1 0x5a8edbd908  (/system/lib64/platformsdk/libace_napi.z.so+0x3d908) (BuildId: fbb88ca45aa4ffefe148b9838dfd0db7)
    #2 0x5aa366ca98  (/system/lib64/module/arkcompiler/stub.an+0x42ca98)
    #3 0x5aa324be54  (/system/lib64/module/arkcompiler/stub.an+0xbe54)

SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior E:/MyCppUbsan/entry/src/main/cpp/napi_init.cpp:12:14 in 
==com.example.mycppubsan==24346==Process memory map follows:
	0x001170000000-0x0011a0000000	[anon:ArkTS MemPoolCache]
```

**Solution**

Ensure that the divisor is not zero.

**Suggestion**

Add a non-zero check for the divisor.

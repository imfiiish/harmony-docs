---
title: "HarmonyOS ABIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ohos-abi
fileName: ohos-abi
lang: en
section: "Guides and API references > Guides > NDK Development > Hardware Compatibility"
updated: "2026-12-02 11:46:53"
---
# HarmonyOS ABIs

HarmonyOS supports various device forms, instruction sets, and OS kernels.

HarmonyOS complies with the Application Binary Interface (ABI) definition of OHOS, whose basic standards are described as follows:

#### Byte Order and Word Width

OHOS ABIs always use little-endian, ILP32 for 32-bit systems, and LP64 for 64-bit systems.

#### Procedure Call Standards

The parameter transfer mode in function calls, register usage rules, and stack operation rules are defined. Different C++ compilers, operating systems, and architectures may use different calling rules. For details, see [Calling conventions for different C++ compilers and operating systems](https://www.agner.org/optimize/calling_conventions.pdf). For details about the architecture-specific call standards, see the following:

- [Procedure Call Standard for the Arm® 32-bit Architecture (AArch32)](https://github.com/ARM-software/abi-aa/tree/main/aapcs32)
- [Procedure Call Standard for the Arm® 64-bit Architecture (AArch64)](https://github.com/ARM-software/abi-aa/tree/main/aapcs64)

#### C++ ABI

HarmonyOS uses libc++ in the LLVM project as the C++ runtime library. It uses the libc++.so library for the underlying system and the libc++_shared.so library for applications, with the same set of code but different C++ namespaces. For details about the symbol mangling rules of C++, see [Itanium C++ ABI](https://itanium-cxx-abi.github.io/cxx-abi/).

#### Floating-Point Format

HarmonyOS uses IEEE754 as the floating-point encoding format. For details about the definition of the long double format, see [Supported ABIs](#supported-abis).

#### Executable File Format

HarmonyOS uses ELF as the binary file format of the entire system. For details about the format, see [System V Application Binary Interface](https://refspecs.linuxfoundation.org/elf/gabi4+/contents.html). For details about the format definition related to the CPU architecture, see the following:

- [ELF for the Arm® Architecture](https://github.com/ARM-software/abi-aa/tree/main/aaelf32)
- [ELF for the Arm® 64-bit Architecture (AArch64)](https://github.com/ARM-software/abi-aa/tree/main/aaelf64)

#### Supported ABIs

This section describes the ABIs supported by HarmonyOS and their differences.

#### armeabi-v7a

armeabi-v7a is developed on the [Application Binary Interface](https://developer.arm.com/Architectures/ABI) and applies to 32-bit ARMv7-A CPUs. It supports ARM processors Cortex-A5, Cortex-A7, Cortex-A8, Cortex-A9, Cortex-A12, Cortex-A15, and Cortex-A17. It also supports ARM32, Thumb-2, and VFPv3-D16 instructions.

This ABI uses **-mfloat-cpu=softfp** to enforce the floating-point rule in function calls. The compiler still uses hardware floating point instructions. Other extensions including Neon are optional in this ABI. For better compatibility, you are advised to use **-mfpu=softvfp** to compile the native libraries.

This ABI uses 64-bit long double (IEEE binary64).

Currently, the armeabi-v7a compilation environment is not supported when you [build an NDK project using DevEco Studio](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-ide). To use the compilation environment in HarmonyOS, use [CMake](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-cmake).

#### arm64-v8a

arm64-v8a is developed on the Application Binary Interface (ABI) for the ARM Architecture. It supports the AArch64 instruction set and the Neon feature by default.

This ABI uses **-mfloat-cpu=softfp** to enforce the floating-point rule in function calls.

This ABI uses 128-bit long double (IEEE binary128).

#### x86_64

x86_64 is developed on Intel 64 and IA-32 ABI and supports MMX, SSE, SSE2, SSE3, SSSE3, and SSE4.1 instructions. For details about x86 specifications, see **System V Application Binary Interface** and **AMD64 Architecture Processor Supplement**.

This ABI uses 128-bit long double (IEEE binary128). Note that many x86 platforms use the float80 format, whereas HarmonyOS uses the 128-bit format.

#### Specifying the ABI in the Architecture at Build Time

#### Setting in DevEco Studio

In the C++ project of HarmonyOS, find the **buildOption/externalNativeOptions** field in the **build-profile.json5** file of the project where the C++ code is located, and add the **abiFilters** field.

```
{
    "apiType": "stageMode",
    "buildOption": {
        "externalNativeOptions": {
            "path": "./src/main/cpp/CMakeLists.txt",
            "arguments": "",
            "abiFilters": [
                "arm64-v8a"
            ]
        }
    }
}
```

If the **abiFilters** field is not set in DevEco Studio, the default architecture is arm64-v8a.

#### Setting in .cmake

When you develop native code using the SDK, some common environment variables for cross compilation of HarmonyOS are defined in **build/cmake/ohos.toolchain.cmake**. The **OHOS_ARCH** variable defines the target ABI for build, which can be **arm64-v8a**, **armeabi-v7a**, and **x86_64**.

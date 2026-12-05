---
title: "Quickly Locating App Crashes in the Develop State"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-locate-application-crashes
fileName: bpta-locate-application-crashes
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > App Crash Issue Analysis"
updated: "2026-11-23 13:54:03"
---
# Quickly Locating App Crashes in the Develop State

#### Introduction

Memory corruption occurs when a program writes data to an unallocated, freed, or out-of-bounds memory address, disrupting the normal memory layout. This can lead to abnormal program behavior, data corruption, or even crashes. Such crashes are often difficult to reproduce and time-consuming to locate, making them high-risk issues in terms of system stability.

This topic uses out-of-bounds memory access as a typical case to build an out-of-bounds array example project. It demonstrates the usage of HWASan (see [HWASan: Detecting Memory Errors](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-hwasan-detection)) and BinXO, provides a paradigm for locating memory corruption issues, and offers reusable practices for troubleshooting other high-frequency crash scenarios.

#### High-Frequency Crash Scenarios

- Out-of-bounds memory access: When an app reads or writes memory, it accesses memory beyond the boundaries of the memory area that has been legally allocated to it. This triggers a CppCrash log and ultimately causes a system exception or app crash.
- Uninitialized memory read: When an app reads a memory area, the memory has not been assigned any definite value (for example, only space has been allocated but no value has been assigned). This ultimately causes a system exception or app crash.
- Access after memory deallocation: After an app returns a memory block to the system (or allocator), it still reads, writes, or releases the memory using the previously stored pointer. This ultimately causes a system exception or app crash.
- Repeated memory release: An app calls the deallocation function (such as free or delete) again on the same memory block that has already been deallocated, ultimately causing a system exception or app crash.
- Illegal file handle closure: An app closes a file handle (or system resource handle such as a socket or pipe) that has already been closed, is invalid, or has never been successfully opened, ultimately causing a system exception or app crash.
- Abnormal memory deallocation address: The pointer address passed by an app to the memory deallocation function (such as free or delete) is not a valid address previously returned by the same allocator (such as malloc or new), ultimately causing a system exception or app crash.
- Undefined abnormal access: An app accesses a memory address that the OS does not allow it to access, triggering a hardware-level exception (such as a segmentation fault SIGSEGV). This ultimately causes a system exception or app crash.

#### Criterion-based Troubleshooting Process

**1. Reproduce the issue and obtain logs**

Trigger out-of-bounds array access, obtain the CppCrash logs from the FaultLog module at the bottom of DevEco Studio, and record the crash scene.

**2. Analyze the crash logs**

After parsing the CppCrash logs, it is found that the stack is not obviously related to the service logic, and the issue occurs randomly at a low probability. The crash type is "SIGSEGV(SEGV_MAPERR)", indicating that an invalid memory address is accessed.

**3. Enable HWASan**

Enable HWASan to recompile and run the code. The tool immediately captures out-of-bounds access and outputs detailed logs. Click the stack line in blue in the log to directly go to the source code location of the specific method where the out-of-bounds access occurs.

**4. Enable BinXO**

For the scenario where a third-party library .so file is called, enable BinXO (enhanced HWASan) and run the code again. The tool accurately captures the out-of-bounds array of the third-party library .so file. You can also click the blue stack in the log to quickly locate the specific method that calls the .so file.

**5. Fix and verify the issue**

Optimize the out-of-bounds code based on the location information, recompile the code, and repeat the preceding steps to reproduce the issue. Ensure that the app no longer crashes. The issue is then resolved.

Through the preceding process, HWASan and BinXO can efficiently locate underlying crashes such as memory overflows, providing a criterion-based operation path for troubleshooting complex crash issues. The following figure shows the detailed process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/vNi5bQKHS1aWnM_CFLGkQg/en-us_image_0000002795565360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F064547DB013E002E4BB3F042B885E00756B6B044DA1AB65B226D6D1A5830DD)

#### Out-of-Bounds Array Cases

#### Background

This topic uses an example project with an out-of-bounds array of length 8 to demonstrate how to use HWASan and BinXO and analyze logs. The example project involves two scenarios:

- Scenario 1: Accessing out-of-bounds arrays in local code (the index is greater than 7).
- Scenario 2: Accessing out-of-bounds arrays in a third-party library .so file. The local method accesses the out-of-bounds array access method in the third-party library .so file (the index is less than 0).

#### Analysis Process

1. Trigger out-of-bounds array access in scenarios 1 and 2.
  1. Set Build Mode to debug and open DevEco Studio. Run the example project in debug mode, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/4yiwfGsmTV-FUXP-hVWvvg/en-us_image_0000002824005395.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=236324186D5BBA487CF6834325D823CA6F5A3C8DC8698F6EE1953A9CC0A42A13)
  2. Run the app and repeatedly swipe the image to trigger an out-of-bounds index. When the index is greater than 7 or less than 0, there is a low probability that the app crashes and a CppCrash log is generated, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/elwxl9XCQgKBT96jZu1W8A/en-us_image_0000002795405416.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=9766DA1F951759A356FD474CFE45CDB9390525D2C5CDA52DAD0DD445B3BCAB58)
  3. Analyze the CppCrash log, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/kYCiSTvYQWSRv9IgejwFoA/en-us_image_0000002823965401.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=0786B00290C3EFEACA6BCB431D5138114437BA9B7823B4CE6DED12D0189F84FB)
  The **SIGSEGV(SEGV_MAPERR)** signal indicates that an invalid memory address is accessed. This type of crash is usually caused by the following memory operation errors:
  - Out-of-bounds array access
  - Dereference of a wild pointer
  - Repeated memory deallocation
  - Accessing deallocated memory (Use-After-Free)
  The actual crash point of the program is only the victim. Out-of-bounds write destroys the key object on the heap. The security check or access exception of other libraries is triggered only when the object is accessed or deallocated. Therefore, when the crash stack points to a system library and is not directly related to the app process, it is highly suspected that a memory corruption issue occurs.
2. Use HWASan for analysis
  1. Enable HWASan, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/VLc_Ajf5SB6tBbqKeFN2Hw/en-us_image_0000002795565350.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D88ACE26F22CBD3BE1D4113776636141223DDDA7530C8B3E2B8E9BF01038D33D)
  2. Run the app and swipe left on the image to exceed the index (> 7). The app will crash (HWASan immediately captures the out-of-bounds array access in the local code), triggering HWASan logs, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/mMz-h1-gRlydTgMoq_c9sQ/en-us_image_0000002795565356.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A9AF953318AA7CFB0F4AE1F2144C9AC21ECE094E459B0D283016D9B14C433C9)
  3. Analyze the HWASan logs. The logs display stack information, and you can click the blue link to go to the specific memory corruption method, facilitating fault locating and rectification, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/8ugcQvYZTguaHseRhDTJgA/en-us_image_0000002795565358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCB76D90C92FC350309A0F73C908F91C95E8B40ECF0F2B9F65CCFE36F8ADA08A)
  4. Run the app again and swipe right on the image to exceed the index (< 0). There is a low probability that the app crashes (HWASan does not immediately capture the out-of-bounds array access in the third-party library .so file). The crash generates HWASan logs, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/jP51QjljQ_qGhe1n05lcDg/en-us_image_0000002824005397.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=96ED12BF6E7F9A492CCB749B4727D1FFBB63D246D3F9C958F8EFCB332A1C269D)
  5. When analyzing HWASan logs, it is found that the output stack information cannot effectively locate the specific out-of-bounds access code line. The reason is that HWASan cannot immediately capture out-of-bounds array errors in third-party dynamic libraries (.so files). Even if an exception is captured, the generated logs cannot help you trace the source of the problem due to incomplete stack information or lack of symbol resolution. The following figure shows the specific symptoms.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/vsvZd2b4QzWs0DaE5RjYTA/en-us_image_0000002824005393.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EE0EE6449CC2AA44C3392534F3DB3784E95E707CE107FC9E60CC6D72F8FC001)
3. Use BinXO for analysis
  1. Enable BinXO based on HWASan, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/5Xk1TS9tQAmR7aSXvJqCOA/en-us_image_0000002795405410.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=542342BA968F49A8DB4A750E2DC292518DB8734B14CBF53F79E6FEE199226265)
  2. Run the app again and swipe right on the image to exceed the index (< 0). The app must crash (BinXO immediately captures the out-of-bounds array access in the third-party library .so file), triggering HWASan logs, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/ruNoCsXHRSK77MJBkqxT6A/en-us_image_0000002824005387.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B06E27C05ABA5FEE2607CE3E38D3CA67FE6B739F837F0F554A85AF7DF4D8A1B)
  3. Analyze the HWASan logs. The logs display stack information, and you can click the blue link to go to the specific memory corruption method, facilitating fault locating and rectification. The 0th frame of the stack displays information about the called third-party library .so file, and you can click the blue link in the 1st frame to go to the specific memory corruption method, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/FDZ-hl3VQ_2ZeMf0K2h8Ig/en-us_image_0000002795565352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9817E4D74138C7BB01665AA269D12450AEA068445A252A1B9D64099B229F9D0)

#### Code Analysis and Optimization

Scenario 1: The local code implements out-of-bounds array access, and no boundary check is performed on **imageAccessTime[index]**. If the index is greater than 7, an out-of-bounds array access issue occurs. The index check (as shown in the following commented-out code) needs to be performed before **imageAccessTime[index]** to prevent out-of-bounds access.

```
static napi_value GetImageNameNotFromSo(napi_env env, napi_callback_info info)
{
    std::int64_t *imageAccessTime = new std::int64_t[8]{0};

    size_t argc = 1;
    napi_value args[1] = {nullptr};
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);

    int index;
    napi_get_value_int32(env, args[0], &index);
    
    /*
     if (index < 0 || index >= g_count) {
         napi_throw_error(env, "", G_WARN_IMAGE);
         return nullptr;
     }
    */
    
    imageAccessTime[index] = std::time(nullptr);

    if (index < 0 || index >= g_count) {
        napi_throw_error(env, "", G_WARN_IMAGE);
        return nullptr;
    }

    napi_value imageName;
    napi_create_string_utf8(env, G_IMAGE_NAMES[index], strlen(G_IMAGE_NAMES[index]), &imageName);

    delete[] imageAccessTime;
    return imageName;
}
```

Scenario 2: A third-party library .so file is introduced to implement out-of-bounds array access. The input parameter index of the **GetImageName()** function is not checked. If the index is less than 0, out-of-bounds array access occurs. The index needs to be checked before **GetImageName()** is called (as shown in the following commented-out code) to prevent out-of-bounds access.

```
extern "C" const char *GetImageName(int index);

static napi_value GetImageNameFromSo(napi_env env, napi_callback_info info)
{
    size_t argc = 1;
    napi_value args[1] = {nullptr};
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);

    int index;
    napi_get_value_int32(env, args[0], &index);
    
    /*
     if (index < 0 || index >= g_count) {
         napi_throw_error(env, "", G_WARN_IMAGE);
         return nullptr;
     }
    */
    
    const char *imageNameStr = GetImageName(index);

    if (index < 0 || index >= g_count) {
        napi_throw_error(env, "", G_WARN_IMAGE);
        return nullptr;
    }
    napi_value imageName;
    napi_create_string_utf8(env, imageNameStr, strlen(imageNameStr), &imageName);

    return imageName;
}
```

#### Sample Code

- Example of Out-of-Bounds Array Access

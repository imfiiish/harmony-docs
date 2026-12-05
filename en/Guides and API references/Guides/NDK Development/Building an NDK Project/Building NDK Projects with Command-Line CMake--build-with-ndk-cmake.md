---
title: "Building NDK Projects with Command-Line CMake"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-cmake
fileName: build-with-ndk-cmake
lang: en
section: "Guides and API references > Guides > NDK Development > Building an NDK Project"
updated: "2026-12-02 11:46:54"
---
# Building NDK Projects with Command-Line CMake

In many complex app projects, C++ source code is built via command-line build systems such as CMake. This section describes how to switch an existing CMake project to the HarmonyOS toolchain, so that you can build the project using command-line CMake.

#### Obtaining the NDK Development Package

1. You can download the command line tools to obtain the NDK.
  Download and decompress command line tools. The NDK development tools are located in $Command Line Tools extraction directory **/sdk/default/HarmonyOS/native**.
2. You can install DevEco Studio to obtain the NDK.
  Download and install DevEco Studio. The NDK development tools are located in $DevEco Studio installation directory **/sdk/default/HarmonyOS/native**.

#### Configuring the Environment Variable

If you only use it in DevEco Studio, skip the following steps.

1. Add the CMake build tool bundled with the NDK to the environment variables.
  - Configure environment variables on Linux:
    ```
    # Open the .bashrc file.
    vim ~/.bashrc
    # Add the cmake path at the end of the file. This path is the directory where the file is placed. Then save and exit.
    export PATH=${SDK path}/native/build-tools/cmake/bin:$PATH
    # Execute source ~/.bashrc in the command line to make the environment variable take effect.
    source ~/.bashrc
    ```
  - Configure environment variables on macOS:
    ```
    # In the current user directory, open the .bash_profile file. If the file does not exist, create it.
    vim ~/.bash_profile
    # Add the cmake path at the end of the file. This path is the directory where the file is placed. Then save and exit.
    export PATH=${SDK path}/native/build-tools/cmake/bin:$PATH
    # Run `source ~/.bash_profile` on the command line to make the environment variables take effect.
    source ~/.bash_profile
    ```
  - Configure environment variables in Windows:
    Right-click **This PC**, select **Properties** from the context menu, and then click **Advanced system settings**. Go to **Environment Variables**, find **Path**, and click **Edit**. Click **New** to add the path, save the changes, and exit. Finally, open cmd. (If the next step cannot be completed, restart the computer and try again.)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/wH4pZayaRDmDQOJZ62xs1A/en-us_image_0000002800270698.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=947ADC783BF8B43FB10A10A87CE94D191F9CE98E35CAB421F9D0AA9AEF97169D)
    Open cmd, enter **cmake.exe -version**, and if the command line correctly returns the CMake version number, the environment variable configuration is complete.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/Yqu-eChYQ2iL7LMWCF8YiQ/en-us_image_0000002800110762.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FEB67537C27C8043A07B3C2B960314432EF3844DFF8884CB889BB6A2E976584)
2. Check the default CMake path.
  - On Linux and Mac systems:
    ```
    # Run the which command to query the current CMake path.
    which cmake
    # The result path is consistent with the setting in .bashrc.
    ~/ohos-sdk/ohos-sdk/linux/native/build-tools/cmake/bin/cmake
    ```
  - In Windows, the CMake installation path is the environment variable path you configured:
    You can check it in the **Path** variable under **This PC** -> **Advanced system settings** -> **Environment Variables**.

#### Using the NDK to Compile a Native Program

You can use the NDK development package to quickly develop native dynamic libraries, static libraries, and executable files. The NDK development package provides CMake build tool scripts. The following demonstrates the adaptation process by creating a C/C++ demo project.

#### Demo Project

The following is the content of a CMake demo project. This project contains two directories: the include directory contains the header files of the library, and the src directory contains all source code. The src directory contains two files: sum.cpp, the algorithm file, and hello.cpp, the main entry file that calls the algorithm. The goal is to compile them into an executable program and an algorithm dynamic library.

**Demo Project Directory**

```
demo
  ├── CMakeLists.txt
  ├── include
       └── sum.h
  └── src
       ├── CMakeLists.txt
       ├── sum.cpp
       └── hello.cpp
```

**CMakeLists.txt in the Root Directory**

```
# Specify the minimum CMake version.
CMAKE_MINIMUM_REQUIRED(VERSION 3.16)

# Specify the project name. In this example, the project is named HELLO.
PROJECT(HELLO)

# Add a subdirectory and build the targets in the subdirectory.
ADD_SUBDIRECTORY(src)
```

**Internal CMakeLists.txt**

```
SET(LIBHELLO_SRC hello.cpp)

# Set compilation options.
SET(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -O0")
 
# Set linker options. The specific options can be ignored as they are only provided as an example.
SET(CMAKE_EXE_LINKER_FLAGS "${CMAKE_EXE_LINKER_FLAGS} -Wl,--emit-relocs --verbose")

# Add a dynamic library target named libsum. A libsum.so file is generated after successful compilation.
ADD_LIBRARY(sum SHARED sum.cpp)

# Generate an executable program. Add an executable target named Hello. A Hello executable is generated after successful compilation.
ADD_EXECUTABLE(Hello ${LIBHELLO_SRC})

# Specify the include directory path for the Hello target.
TARGET_INCLUDE_DIRECTORIES(Hello PUBLIC ../include)

# Specify the libraries to be linked by the Hello target.
TARGET_LINK_LIBRARIES(Hello PUBLIC sum)
```

**Source Code**

hello.cpp source code

```
#include <iostream>
#include "sum.h"

int main(int argc,const char **argv)
{
    std::cout<< "hello world!" <<std::endl;
    int total = sum(1, 100);
    std::cout<< "Sum 1 + 100=" << total << std::endl;
    return 0;
}
```

sum.h source code

```
int sum(int a, int b);
```

sum.cpp source code

```
#include <iostream>
    
int sum(int a, int b)
{
    return a + b;
}
```

#### Compiling and Building the Demo Project

**In Linux and Mac System Environments**

In the module directory of the project, create a build directory to store intermediate files generated during the CMake build. ohos-sdk is the root directory of the downloaded SDK. You need to replace it with the actual download directory.

1. Use OHOS_STL=c++_shared to dynamically link the C++ library for building the project. If not specified, c++_shared is used by default. The OHOS_ARCH parameter determines the specific value based on the system architecture. For example, when OHOS_ARCH=armeabi-v7a, a 32-bit dynamic library is compiled; when OHOS_ARCH=arm64-v8a, a 64-bit dynamic library is compiled.
  ```
   mkdir build && cd build
   cmake -D OHOS_STL=c++_shared -D OHOS_ARCH=arm64-v8a -D OHOS_PLATFORM=OHOS -D CMAKE_TOOLCHAIN_FILE={ohos-sdk}/linux/native/build/cmake/ohos.toolchain.cmake ..
   cmake --build .
  ```
2. Use OHOS_STL=c++_static to statically link the C++ library for building the project. When OHOS_ARCH=armeabi-v7a, a 32-bit static library is compiled; when OHOS_ARCH=arm64-v8a, a 64-bit static library is compiled.
  ```
   mkdir build && cd build
   cmake -D OHOS_STL=c++_static -D OHOS_ARCH=arm64-v8a -D OHOS_PLATFORM=OHOS -D CMAKE_TOOLCHAIN_FILE={ohos-sdk}/linux/native/build/cmake/ohos.toolchain.cmake ..
   cmake --build .
  ```
  In this command, the OHOS_ARCH and OHOS_PLATFORM variables ultimately generate the --target parameter for clang++, which in this example are --target=arm-linux-ohos and --march=arm64-v8a.
  CMAKE_TOOLCHAIN_FILE specifies the toolchain file, in which --sysroot={ndk_sysroot directory} is set for clang++ by default, telling the compiler the root directory for locating system header files.

Dynamic linking loads library files at runtime, effectively saving disk space and memory, but it also adds runtime loading overhead and slightly affects startup performance. Static linking embeds library code directly into the executable, resulting in faster startup but larger file sizes. It is suitable for scenarios sensitive to startup performance or with constrained runtime environments, but not for apps or devices sensitive to disk space.

**On Windows**

When using CMake for building on Windows, unlike on Linux, you need to add the -G parameter to select a generator. Pressing Enter directly will list the available generators below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/TY3c0YHCSGOxvDE-ryCltg/en-us_image_0000002828550655.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9973AD23861E4DC51343265E0DD987FDAAFD39C791C053B1C6618859EB0E5C7)

Here, cmake .. -G "Ninja" is used. The parameter in quotation marks is the generator supported by the environment shown in the preceding figure. The built-in generator in the NDK is Ninja.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/8qDpM13eQiejDVI_QFBW_w/en-us_image_0000002828670587.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=41F5C2A1B70015D179855CA9F4BA748FC98FA2948B263A4BE831F83EF495DEE8)

Step 1. Similarly, create a build folder in the module directory of the project directory, enter the build directory, and run the following command:

```
 F:\windows\native\build-tools\cmake\bin\cmake.exe -G "Ninja" -D OHOS_STL=c++_shared -D OHOS_ARCH=arm64-v8a -D OHOS_PLATFORM=OHOS -D CMAKE_TOOLCHAIN_FILE=F:\windows\native\build\cmake\ohos.toolchain.cmake ..
```

For debug purposes, add the parameter -D CMAKE_BUILD_TYPE=Debug. Both the CMake path and the compilation toolchain ohos.toolchain.cmake path are the paths of the downloaded NDK.

The execution result is shown in the following figure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/YZukkPmaT1ukRRIV5BFOhA/en-us_image_0000002800270700.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2668A7F4892C04BD5D382228340962CE7E08958443DC52152FE2014C4C20817)

The generated build.ninja file is what we need.

Step 2. Use the ninja command to compile and generate the target files. The output location is shown in the following figure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/z8haLZtiQyCj716Qe50Gdg/en-us_image_0000002800110764.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F3C4108FE20E9562D4D7A3FAF53C5F66869AFFF765438295505EE9464E2984B)

Run ninja -f build.ninja or cmake --build . The execution result is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/TDjsCgtoRvmz9Xenr4zgEg/en-us_image_0000002828550657.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=60A543CBA84501B6602C8DB616B54952C6461B433B25F666BAD6DCD78F761009)

The compiled executable file is located in the src directory under the created build directory.

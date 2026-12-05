---
title: "Quickly Building Third-Party Libraries Using the Lycium Cross-Compilation Framework"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/toolchain-lycium-build-project
fileName: toolchain-lycium-build-project
lang: en
section: "Guides and API references > Guides > NDK Development > Compilation Toolchain"
updated: "2026-12-02 11:46:54"
---
# Quickly Building Third-Party Libraries Using the Lycium Cross-Compilation Framework

#### Overview

With the continuous advancement of technologies, the requirements for mobile app development are escalating. In conventional mobile app development, relatively complex configuration and environment setup are required, which inflates development costs. To address this issue, the [lycium](https://gitcode.com/openharmony-sig/tpc_c_cplusplus/tree/master/lycium) tool can be used to help you quickly develop applications, simplify the development process, and reduce the development time.

lycium is a compilation framework tool that helps you quickly cross-compile C/C++ third-party libraries using the shell language and quickly verify the compilation on HarmonyOS.

You only need to set the compilation mode and parameters for the corresponding C/C++ third-party library, and then use lycium to quickly compile binary files that can run on HarmonyOS.

This section uses OpenSSL as an example to describe how to use the lycium tool to quickly compile a third-party library.

#### Using the lycium Tool to Quickly Compile Third-Party Libraries

This section describes how to use the lycium tool to quickly compile the OpenSSL third-party library source code using the HarmonyOS SDK in the Linux environment.

#### Setting Up the Compilation Environment

1. For details about how to set up the Linux build environment and download the HarmonyOS SDK, see Environment Setup.
2. After the SDK is downloaded, configure the SDK toolchain to the environment variables.
  1. lycium supports cross compilation of C/C++ third-party libraries. The SDK toolchain involves only tools in the **native** directory. Therefore, the **OHOS_SDK** path must be set to the parent directory of the **native** tool. To configure the SDK environment variables in the Linux environment, perform the following operation:
    ```
    owner@ubuntu:/mnt/e$ export OHOS_SDK=/xxx/ohos-sdk/linux # Set the SDK path to your own SDK decompression directory.
    ```
  2. Copy the build tools.
    To simplify command configuration during development, several compilation commands are integrated for the Arm and AArch64 architectures and stored in the **lycium/Buildtools** directory. Before using the lycium tool, you need to copy the compilation commands to the corresponding directory of the SDK. The procedure is as follows:
    ```
    owner@ubuntu:/mnt/e/tpc_c_cplusplus-master$ cd lycium/Buildtools #: Go to the tool package directory.
    owner@ubuntu:/mnt/e/tpc_c_cplusplus-master/lycium/Buildtools$ sha512sum -c SHA512SUM # Check whether the tool package is normal. If "toolchain.tar.gz: OK" is displayed, the tool package is normal. Otherwise, the tool package is abnormal and needs to be downloaded again.
    owner@ubuntu:/mnt/e/tpc_c_cplusplus-master/lycium/Buildtools$ tar -zxvf toolchain.tar.gz # Decompress and copy the build tools.
    owner@ubuntu:/mnt/e/tpc_c_cplusplus-master/lycium/Buildtools$ cp toolchain/* ${OHOS_SDK}/native/llvm/bin # Copy the command to the **native/llvm/bin** directory of the toolchain.
    ```
  3. If the CMake version in the SDK is too early (CMake 3.26 or later is recommended), upgrade the SDK.

#### Compiling the Third-Party Library

1. Modify the compilation mode and parameters of the third-party library.
  The lycium framework provides the HPKBUILD file for you to build and configure the corresponding C/C++ third-party library.
  1. Create a folder in the **thirdparty** directory to store the third-party library file and HPKBUILD file.
    ```
    owner@ubuntu:/mnt/e/tpc_c_cplusplus-master/thirdparty$ mkdir openssl
    ```
  2. Copy the HPKBUILD template file to the new third-party library directory.
    ```
    owner@ubuntu:/mnt/e/tpc_c_cplusplus-master/thirdparty$ cp /xxx/tpc_c_cplusplus-master/lycium/template/HPKBUILD openssl
    ```
  3. Modify the configuration option in the HPKBUILD file based on the third-party library.
    ```
    pkgname=NAME # Database name (Required)
    pkgver=VERSION # Library version (Required)
    source="https://downloads.sourceforge.net/$pkgname/$pkgname-$pkgver.tar.gz" # Source code download link of the library (required)
    buildtools= # (Required) Build tools. Currently, the **cmake**, **configure**, and **make** tools are supported. Use a tool based on the compilation and building method of the third-party library.
    builddir= # (Required) Directory name after the source package is decompressed.
    # Omit some configuration options.
    # Prepare for the build, such as setting environment variables and creating build directories.
    prepare() {
    }
    
    # Run the build command.
    build() {
    }
    
    # Installation and packaging
    package() {
    }
    
    # Test
    check() {
    }
    
    # Clearing the Environment
    cleanbuild() {
    }
    ```
    Each build script must define the corresponding variables and five functions based on the preceding rules. The variables are required and must be correctly set based on the library information. Otherwise, the build fails.
    The following is an example:
    The OpenSSL compilation and build mode is **configure**. For **configure** cross compilation, the host type and corresponding environment variables need to be configured. The framework integrates the environment variable setting API, which is encapsulated in **envset.sh**. Therefore, in addition to basic information, you also need to define a host variable and import the **envset.sh** file. The basic variable configuration is as follows:
    ```
    pkgname=openssl # Library name
    pkgver=OpenSSL_1_1_1u # Version number of the library
    source="https://github.com/openssl/$pkgname/archive/refs/tags/$pkgver.zip" # Path of the source package of the library
    archs=("armeabi-v7a" "arm64-v8a") # Architecture information
    buildtools="configure" # The build mode is configure.
    builddir=$pkgname-${pkgver} # Name of the folder generated after the OpenSSL source package is decompressed.
    packagename=$builddir.zip # Package name
    source envset.sh # Execute envset.sh, the environment setup script, which (located at tpc_c_cplusplus/lycium/script) typically defines variables and functions required for the build process.
    host= # Define the host variable.
    ```
    Create a build directory in the **prepare()** function and configure the environment variables of the corresponding architecture.
    ```
    prepare() {
       mkdir -p $builddir/$ARCH-build
       if [ $ARCH == ${archs[0]} ] # Check if the environment variable $ARCH (representing the target CPU architecture) matches the first element of the archs array.
       then
         setarm32ENV
         host=linux-generic32
       elif [ $ARCH == ${archs[1]} ]
       then
         setarm64ENV
         host=linux-aarch64
       else
         echo "${ARCH} not support"
         return -1
       fi
    }
    ```
    The **build()** function uses the **configure** command to generate Makefile and execute the **make** command.
    ```
    build() {
       cd $builddir/$ARCH-build
       ../Configure $* $host > `pwd`/build.log 2>&1
       make -j4 >> `pwd`/build.log 2>&1
       ret=$?
       cd $OLDPWD
       return $ret
    }
    ```
    During the OpenSSL test, test cases need to be generated by compiling the target **depend**. Therefore, the corresponding **check()** function needs to be modified. Run the **make depend** command in the **check()** function, clear the corresponding environment variables after the execution, and use comments to describe the test method of the library on the device.
    ```
    check() {
       cd $builddir/$ARCH-build
       make depend >> `pwd`/build.log 2>&1
       cd $OLDPWD
       if [ $ARCH == ${archs[0]} ]
       then
         unsetarm32ENV
       fi
       if [ $ARCH == ${archs[1]} ]
       then
         unsetarm64ENV
       fi
         unset host
       echo "Test must be on HarmonyOS device!"
       # real test CMD
       # Add the compilation directory to the LD_LIBRARY_PATH environment variable.
       # make test
    }
    ```
    For the **package()** and **cleanbuild()** functions, use the default settings in the template.
2. Compile the third-party library.
  After the compilation mode parameters of the third-party library are configured, run the **./build.sh openssl** command (**openssl** is the name of the created directory) in the **lycium** directory to automatically compile the third-party library, package the library, and install it in the **usr/pkgname/ARCH** directory of the current directory (**pkgname** indicates the third-party library name, and **ARCH** indicates the architecture name).
  ```
  owner@ubuntu:/mnt/e/tpc_c_cplusplus-master/lycium$ ./build.sh openssl # Compile the libraries in the **thirdparty** directory by default.
  Build OS linux
  OHOS_SDK=/mnt/e/ohos-sdk/linux
  CLANG_VERSION=15.0.4
  Build openssl OpenSSL_1_1_1u start!
    % Total % Received % Xferd Average Speed     Time    Time     Time Current
                               Dload  Upload    Total    Spent     Left Speed
  100   222 0      222 0     0   457       0 --:--:-- --:--:-- --:--:--   456
  100 11.3M 0    11.3M 0     0  958k       0 --:--:-- 0:00:12  --:--:-- 1802k
  Compile HarmonyOS armeabi-v7a openssl OpenSSL_1_1_1u libs...
  # Omit some compilation information.
  ALL JOBS DONE!!!
  ```
  If no error is reported and the log prints "ALL JOBS DONE!!!", the third-party library is compiled successfully.
3. View the compiled third-party library file.
  After the compilation is successful, go to the **lycium/usr** directory to view the generated file.

#### Third-Party Libraries Integrated in Apps

1. Copy the binary file generated by the third-party library to the app project directory.
  To better manage the third-party libraries integrated into your app, create a **thirdparty** directory in the **cpp** directory of your app project and copy the generated binary files and header files to this directory.
  As shown in the following figure, xxx indicates the name of the third-party library. The **xxx** folder contains binary files generated in the AArch64 and Arm architectures. Each architecture directory contains the header file directory **include** and binary file directory **lib** of the library.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/9hOJs4r6ReOu5yPMmH9BNg/en-us_image_0000002828670633.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=F232AB4D487AD4278747416387909EE449B38EB536BAB069559930D60F0A72BB)
  If the binary file of the third-party library is a .so file, copy the .so file to the **entry/libs/${OHOS_ARCH}/** directory in the project directory, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/glhe2JL8RFCtWCwV17pjVg/en-us_image_0000002800270746.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E1B4286483788D0632E3CDAE01AADDA866F993ABBF6591FE9A69DC73D305188)
  Precautions for referencing dynamic libraries:
  1. When an application references a dynamic library, it searches for the library using the soname. Therefore, you need to copy the library file named soname to the **entry/libs/${OHOS_ARCH}/** directory. To view the soname, run the **${OHOS_SDK}/native/llvm/bin/llvm-readelf -d libxxx.so** command.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/MK6CnnERTJKxUe3BKRGBaQ/en-us_image_0000002800110810.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=120BAF4272B0E65AC41A11B99D59578CA6DFF99BEFB2D0B56DF39C6D83728E5F)
  2. Copy the .so file correctly.
    Copy method: Copy the .so file to the Windows OS without compression, or compress the .so file into a .zip file and copy it to the Windows OS. After the .so file is copied correctly, the size of the .so file should be the same as that of the entity file in the original library.
    If the .so file is copied to the Windows OS in .tar, .gz, .7z, or .bzip2 format and then decompressed, the file is a soft link of the entity library. The size of the file is different from that of the entity library. As a result, the file cannot be used.
2. Configure links.
  To configure links, you only need to add the corresponding **target_link_libraries** to the **CMakeLists.txt** file in the **cpp** directory. (You only need to enter one of the dynamic library link and static library link.)
  - Configure the static library link.
    ```
    target_link_libraries(entry PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/thirdparty/xxx/${OHOS_ARCH}/lib/libxxx.a)
    ```
  - Configure the dynamic library link.
    ```
    target_link_libraries(entry PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/thirdparty/xxx/${OHOS_ARCH}/lib/libxxx.so)
    ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/4IYbpPYJR5iUVnyfxdZXvQ/en-us_image_0000002828550703.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB3F696FF4908A883DB4D77232A66CA4AB6CC35534E27C148E9ABDAA9C5A3A83)
3. Configure the header file paths.
  Add the corresponding target_include_directories to the CMakeLists.txt file in the cpp directory.
  ```
  target_include_directories(entry PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/thirdparty/xxx/${OHOS_ARCH}/include)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/5_AQ59_WSQOpC0iuqWRdVg/en-us_image_0000002828670635.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0AC2BBBB07F6E93BB2ED7856C2253E6547B8698656C5782E3A39236578C4251)
4. After configuring the link and header file path of the third-party library, you can call the third-party library API in your application based on your service logic. For details, see [Integrating a Third-Party Dynamic Link Library](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/integrate-third-party-dlls).

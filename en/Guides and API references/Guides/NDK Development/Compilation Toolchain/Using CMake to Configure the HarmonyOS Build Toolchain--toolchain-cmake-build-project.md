---
title: "Using CMake to Configure the HarmonyOS Build Toolchain"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/toolchain-cmake-build-project
fileName: toolchain-cmake-build-project
lang: en
section: "Guides and API references > Guides > NDK Development > Compilation Toolchain"
updated: "2026-12-02 11:46:53"
---
# Using CMake to Configure the HarmonyOS Build Toolchain

#### Overview

CMake is a cross-platform build tool used to manage the build process and compile, link, and package software projects. It can generate build scripts for different OSs and compilers, such as Makefile. The cross-platform feature means CMake can run on different OSs, such as Linux, Windows, and macOS.

There are three phases of CMake build process:

- Configuration: CMake parses the CMakeLists.txt file. In this phase, CMake reads the CMakeLists.txt file and executes the commands in the file. The CMakeLists.txt file is the core of CMake and defines the build rules and dependencies of a project.
- Generation: CMake generates build files based on the configuration result. In this phase, CMake converts the build rules and dependencies defined in the CMakeLists.txt file into a form that can be understood by build tools.
- Build: CMake uses a build tool (such as Make or DevEco Studio) to compile the source code and generate the target file based on the generated build file. In this phase, the build tool reads the generated build file and performs build and linking operations based on the rules and dependencies defined in the file.

#### Adaptation Process of Using CMake to Build Third-Party Libraries

This section describes how to use the CMake tool to compile source code of cJSON third-party libraries based on the HarmonyOS SDK in the Linux environment, and generate the .so and binary files of the third-party libraries for the HarmonyOS platform.

#### Environment Setup

1. Set up the Linux build environment.
  You can select a familiar release version to set up the environment. The following uses Ubuntu as an example. Currently, Ubuntu18.04 and Ubuntu20.04 are supported.
2. To download the HarmonyOS SDK image, [click here](https://developer.huawei.com/consumer/en/download/) and download the command line tools.
3. Go to the directory where the SDK file is stored and run the **tar -zxvf** command to decompress the SDK file.
  The SDK version may change with version update. You can download the latest version. The following uses version 4.0.10.5 as an example.
  ```
  owner@ubuntu:/mnt/e/ohosSDK$ tar -zxvf version-Master_Version-HarmonyOS_4.0.10.5-20230824_120921-ohos-sdk-public_monthly.tar.gz
  ```
4. Go to the linux directory of the SDK and decompress the tool package.
  ```
  owner@ubuntu:/mnt/e/ohosSDK$ cd ohos-sdk/linux
  owner@ubuntu:/mnt/e/ohosSDK/ohos-sdk/linux$ for i in *.zip;do unzip ${i};done                  # Decompress all tool packages at a time through the for loop.
  owner@ubuntu:/mnt/e/ohosSDK/ohos-sdk/linux$ ls
  ets                                 native                                    toolchains
  ets-linux-x64-4.0.10.5-Release.zip  native-linux-x64-4.0.10.5-Release.zip     toolchains-linux-x64-4.0.10.5-Release.zip
  js                                  previewer
  js-linux-x64-4.0.10.5-Release.zip   previewer-linux-x64-4.0.10.5-Release.zip
  ```
  If the SDK is obtained through Command Line Tools, the Linux tools are generally located in the **xxx/command-line-tools/sdk/default/HarmonyOS/native** directory. However, the tool storage path may change with the SDK update.
5. Obtain the source code of the third-party library. If no version is specified, use the latest version. (In the **/mnt/e/cmake** directory, **cmake** indicates the name of the created folder, which is used to store the source code files of the third-party library. You can determine whether to create the folder.)
  ```
  owner@ubuntu:/mnt/e/cmake$ git clone https://github.com/DaveGamble/cJSON.git -b v1.7.18
  Cloning into 'cJSON'...
  remote: Enumerating objects: 4545, done.
  remote: Total 4545 (delta 0), reused 0 (delta 0), pack-reused 4545
  Receiving objects: 100% (4545/4545), 2.45 MiB | 1.65 MiB/s, done.
  Resolving deltas: 100% (3026/3026), done.
  Note: switching to 'd348621ca93571343a56862df7de4ff3bc9b5667'.
  
  You are in 'detached HEAD' state. You can look around, make experimental
  changes and commit them, and you can discard any commits you make in this
  state without impacting any branches by switching back to a branch.
  
  If you want to create a new branch to retain commits you create, you may
  do so (now or later) by using -c with the switch command. Example:
  
    git switch -c <new-branch-name>
  
  Or undo this operation with:
  
    git switch -
  
  Turn off this advice by setting config variable advice.detachedHead to false
  ```

#### Compiling the Third-Party Library

1. Create a build directory.
  To prevent the source code directory from being polluted, you are advised to create a build directory in the source code directory of the third-party library to generate a configuration file.
  In this test case, create a **build** directory in the **cJSON** directory.
  ```
  owner@ubuntu:/mnt/e/cmake$ cd cJSON-1.7.18                                   # Access the cJSON directory.
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18$ mkdir build && cd build              # Create a build directory and go to the directory.
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18/build$
  ```
2. Run the **cmake** command, configure cross build parameters, and generate the **Makefile**.
  ```
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18/build$ /xxx/ohos-sdk/linux/native/build-tools/cmake/bin/cmake -DCMAKE_TOOLCHAIN_FILE=/xxx/ohos-sdk/linux/native/build/cmake/ohos.toolchain.cmake -DCMAKE_INSTALL_PREFIX=/xxx/cJSON -DOHOS_ARCH=arm64-v8a .. -L                                                   # Run the cmake command.
  -- The C compiler identification is Clang 12.0.1
  -- Check for working C compiler: /mnt/e/ohosSDK/ohos-sdk/linux/native/llvm/bin/clang   # Use the compiler in SDK.
  -- Check for working C compiler: /mnt/e/ohosSDK/ohos-sdk/linux/native/llvm/bin/clang -- works
  ...
  # Omit some CMake information.
  ...
  ENABLE_PUBLIC_SYMBOLS:BOOL=ON
  ENABLE_SAFE_STACK:BOOL=OFF
  ENABLE_SANITIZERS:BOOL=OFF
  ENABLE_TARGET_EXPORT:BOOL=ON
  ENABLE_VALGRIND:BOOL=OFF
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18/build$ ls                             # After CMake is successfully executed, generate the Makefile in the current directory.
  cJSONConfig.cmake  cJSONConfigVersion.cmake  CMakeCache.txt  CMakeFiles  cmake_install.cmake  CTestTestfile.cmake  fuzzing  libcjson.pc  Makefile  tests
  ```
  Parameter description:
  - CMAKE_TOOLCHAIN_FILE: defines the cross build configuration file path. It should be set to the configuration file of the HarmonyOS toolchain.
  - CMAKE_INSTALL_PREFIX: path for installing the third-party library.
  - OHOS_ARCH: CPU architecture, such as arm64-v8a (for compiling a 64-bit third-party library) or armeabi-v7a (for compiling a 32-bit third-party library). In this example, the 64-bit cJSON library is compiled.
  - --L: Displays configurable items in CMake.
  The CMAKE_FIND_ROOT_PATH_MODE_XXX variable in ohos.toolchain.cmake can be set to the following values:
  - ONLY (default): search only in CMAKE_FIND_ROOT_PATH (that is, native sysroot).
  - NEVER: search for the Boost library only within the host system paths.
  - BOTH: search in CMAKE_FIND_ROOT_PATH first and then in the host system path.
  If the Boost library of the cross compilation version cannot be found after the compilation, you can set the CMAKE_FIND_ROOT_PATH_MODE_XXX variable in ohos.toolchain.cmake to BOTH and then perform the compilation.
  File description:
  - Makefile: Makefile for building a project, including build and linking instructions.
  - CMakeCache.txt: CMake cache file, which records CMake configuration options and variable information.
  - CMakeFiles: temporary file directory of CMake, which contains some intermediate files and build information for regenerating Makefile.
  - cmake_install.cmake: installation rule file, which is used to install the compiled file to the specified directory.
  - CTestTestfile.cmake: CMake script file used to perform tests, facilitating automatic tests.
3. Start building.
  Run the **make** command to build cJSON.
  ```
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18/build$ make                  # Run the make command for build.
  Scanning dependencies of target cjson
  [  2%] Building C object CMakeFiles/cjson.dir/cJSON.c.o
  clang: warning: argument unused during compilation: '--gcc-toolchain=/mnt/e/ohosSDK/ohos-sdk/linux/native/llvm' [-Wunused-command-line-argument]
    /mnt/e/cmake/cJSON-1.7.18/cJSON.c:561:9: warning: 'long long' is an extension when C99 mode is not enabled [-Wlong-long]
  ...
  # Some of command execution details are omitted here.
  ...
  clang: warning: argument unused during compilation: '--gcc-toolchain=/mnt/e/ohosSDK/ohos-sdk/linux/native/llvm' [-Wunused-command-line-argument]
  [ 97%] Building C object fuzzing/CMakeFiles/fuzz_main.dir/cjson_read_fuzzer.c.o
  clang: warning: argument unused during compilation: '--gcc-toolchain=/mnt/e/ohosSDK/ohos-sdk/linux/native/llvm' [-Wunused-command-line-argument]
  [100%] Linking C executable fuzz_main
  [100%] Built target fuzz_main
  ```
4. Obtain the compiled file.
  After the build is successful, you can run the **file** command to view file attributes to determine whether the cross build is successful. If the **libcjson.so** file is displayed as an **aarch64** file, the cross build is successful:
  ```
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18/build$ file libcjson.so.1.7.18                     # Command for viewing file attributes.
  libcjson.so.1.7.18: ELF 64-bit LSB shared object, ARM aarch64, version 1 (SYSV), dynamically linked, BuildID[sha1]=a79e4b52a332702b4853f2d6cac2fcd7dff95023, with debug_info, not stripped
  ```
5. Run the installation command.
  After the build is successful, run the **make install** command to install the compiled binary files and header files to the installation path configured by CMake.
  ```
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18/build$ make install                                # Run the installation command.
  [  4%] Built target cjson
  [  8%] Built target cJSON_test
  ...
  # Some of command execution details are omitted here.
  ...
  -- Installing: /mnt/e/cmake/cJSON-1.7.18/lib/cmake/cJSON/cJSONConfig.cmake
  -- Installing: /mnt/e/cmake/cJSON-1.7.18/lib/cmake/cJSON/cJSONConfigVersion.cmake
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18/build$
  ```
  ```
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18/build$ ls /mnt/e/cmake/cJSON-1.7.18                # View the installation file.
  include  lib
  owner@ubuntu:/mnt/e/cmake/cJSON-1.7.18/build$ ls /mnt/e/cmake/cJSON-1.7.18/lib
  cmake  libcjson.so  libcjson.so.1  libcjson.so.1.7.18  pkgconfig
  ```
6. The installation is successful, and source code of cJSON third-party libraries is successfully compiled.

#### Third-Party Libraries Integrated in Applications

For details, see [Integrating a Third-Party Dynamic Link Library](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/integrate-third-party-dlls).

---
title: "How do I resolve the 'A 'undefined symbol' error has occurred' error during C++ compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-116
fileName: faqs-compiling-and-building-116
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:40"
---
# How do I resolve the "A 'undefined symbol' error has occurred" error during C++ compilation?

**Symptom**

The error message "A 'undefined symbol' error has occurred" is displayed during compilation of a HarmonyOS C++ project.

**Solution**

The "undefined symbol" error typically indicates that the linker cannot find the definition of a specific symbol. This issue often occurs when source files are not compiled or linked correctly, or when the necessary library files are missing. To locate and rectify this issue, perform the following steps:

1. Make sure all source files are included in the CMake build.

Check your **CMakeLists.txt** file to ensure that all relevant source files are included in the project.

Example **CMakeLists.txt**:

```
cmake_minimum_required(VERSION 3.10)
project(MyProject)
set(CMAKE_CXX_STANDARD 17)
include_directories(${CMAKE_CURRENT_SOURCE_DIR}
                    ${CMAKE_CURRENT_SOURCE_DIR}/include)
# Add all source files
add_library(myProgram SHARED main.cpp myLibrary.cpp)
```

2. Confirm the symbol definitions in the source files.

Make sure symbols are correctly defined in all relevant source files. For example, check whether **myLibrary.cpp** includes the definition of **myFunction**.

**myLibrary.cpp**

```
#include "myLibrary.h" 
void myFunction() {     
// Function implementation
}
```

**myLibrary.h**

```
#ifndef MY_LIBRARY_H
#define MY_LIBRARY_H 
void myFunction();  
#endif
```

3. Check the compilation and linking order.

Make sure all source files and library files are compiled and linked in the correct order. CMake and Ninja usually handle this order issue, but problems may arise during manual compilation.

4. Clean and regenerate build files.

Sometimes, build files may become corrupted or symbol definitions may be lost. Try cleaning the build directory and regenerating the build files:

```
hvigorw clean 1
```

Alternatively, manually delete the .cxx directory from the module.

5. Check library paths and linker flags.

If using third-party libraries, make sure the library paths and linker flags are correctly configured in the **CMakeLists.txt** file. Sample code:

```
cmake_minimum_required(VERSION 3.10)
project(MyProject)
set(CMAKE_CXX_STANDARD 17)
# Ensure the addition of the header file for the third-party library
include_directories(${PATH_TO_EXTERNAL_LIBRARY}
                    ${PATH_TO_EXTERNAL_LIBRARY}/include)
# Add source files
add_library(myProgram SHARED main.cpp myLibrary.cpp)
# Link to third-party libraries
target_link_libraries(myProgram PUBLIC /path/to/external/library)
```

6. Enable verbose compilation and linking output.

To understand the detailed compilation and linking process, you can enable more verbose output. Add the following to the **CMakeLists.txt** file:

```
set(CMAKE_VERBOSE_MAKEFILE ON)
```

7. Check the Ninja output logs.

By default, Ninja generates a **.ninja_log** file containing detailed information about the build process. You can check this log file to identify issues that occur during the build process.

```
cat {module}/.cxx/default/default/arm64-v8a/.ninja_log
```

Check the log file for the source file or header file containing the symbols.

8. Use the nm tool to check symbols.

Inspect the symbols in the target file and library file to ensure that the symbol definitions exist.

You can do so with the nm tool in the SDK: **sdk/default/openharmony/native/llvm/bin/llvm-nm**.

Check the target file.

```
nm myLibrary.o | grep myFunction
```

Check the third-party library file.

```
nm /path/to/external/library | grep myFunction
```

**Conclusion**

By following the above steps, you can locate and resolve the "error: undefined symbol" issue. When compiling a C++ project with CMake, Ninja, and LLVM, ensure that all source files and library files are correctly included in the project and that the compilation and linking options are correctly configured. If the issue persists, consult the compilation and linking output logs for clues to help you identify the specific cause.

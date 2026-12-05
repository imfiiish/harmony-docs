---
title: "ArkTS Coding Specifications for NDK Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-coding-standard-ndk-arkts
fileName: bpta-stability-coding-standard-ndk-arkts
lang: en
section: "Best practices > Application Quality > Stability  > Stability Optimization > Stability Coding Specifications"
updated: "2026-11-23 13:53:33"
---
# ArkTS Coding Specifications for NDK Development

ArkTS calls the Native method by referencing the compiled .so file. To avoid running exceptions and reduce troubleshooting costs caused by non-standard references, you should follow the standard outlined in this document.

For details about how to create an NDK project and the directory structure, see [Creating an NDK Project](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-with-ndk).

#### Import the .so file of the module.

**Configuring dependencies**:

Module root directory > **oh-package.json5**

```
{
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "",
  "author": "",
  "license": "",
  "dependencies": {
    // Dependency .so file
    "libentry.so": "file:./src/main/cpp/types/libentry"
  }
}
```

The .so file name in the dependency file must be the same as the module name in the **CMakeLists.txt** file.

Module root directory > **src** > **main** > **cpp** > **CMakeLists.txt**

```
# the minimum version of CMake.
cmake_minimum_required(VERSION 3.4.1)
project(MyApplication14)
set(NATIVERENDER_ROOT_PATH ${CMAKE_CURRENT_SOURCE_DIR})
if(DEFINED PACKAGE_FIND_FILE)
    include(${PACKAGE_FIND_FILE})
endif()
include_directories(${NATIVERENDER_ROOT_PATH}
                    ${NATIVERENDER_ROOT_PATH}/include)

# Declare the product libentry.so. SHARED indicates that the product is a dynamic library, and napi_init.cpp indicates the source code of the product.
add_library(entry SHARED napi_init.cpp)

# Declare the third-party library libace_napi.z.so required for linking to the product entry.
target_link_libraries(entry PUBLIC libace_napi.z.so)
```

**Referencing Native methods**:

The name of the referenced .so file must be the same as that defined in the **oh-package.json5** file.

```
import { hilog } from '@kit.PerformanceAnalysisKit';
// import rely on so
import testNapi from 'libentry.so';

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';
  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            // call native
            hilog.info(0x0000, 'testTag', 'Test NAPI 2 + 3 = %{public}d', testNapi.add(2, 3));
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

The name of the method to be called must be the same as that exported in the .d.ts file.

Module root directory > **src** > **main** > **cpp** > **types** > **libentry** > **index.d.ts**

```
export const add: (a: number, b: number) => number;
```

#### Importing the .so Files of Other Modules

You can write common .so files in the HAR/HSP for other modules to call.

#### Referenced Module

**Local dependency**:

Module root directory > **oh-package.json5**

```
{
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "",
  "author": "",
  "license": "",
  "dependencies": {
    // Dependency on other modules in the current project
    "library": "file:../library"
  }
}
```

**Remote dependency**:

Running command

```
ohpm install library --registry http://localhost:8088/repos/ohpm
```

The dependency is automatically configured in the project root directory >

oh-package.json5

file.

```
{
  "name": "depend_othermodule_so",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "",
  "author": "",
  "license": "",
  "dependencies": {
    // The name must be the same as that of the remote module.
    "library": "^2.0.0"
  },
  "devDependencies": {
    "@ohos/hypium": "1.0.17",
    "@ohos/hamock": "1.0.1-rc2"
  }
}
```

Referencing Native methods

:

```
import { hilog } from '@kit.PerformanceAnalysisKit';
// Reference napi in dependent modules
import { testNapi } from 'library';

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';
  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            // Call methods in Napi
            hilog.info(0x0000, 'testTag', 'Test NAPI 2 + 3 = %{public}d', testNapi.add(1, 2));
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### Exporting Module

Export N-API functions through a unified entry point.

Module root directory > **index.ets**

```
import testNapi from 'liblibrary.so';
export {testNapi}
```

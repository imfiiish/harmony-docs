---
title: "NDK开发ArkTS侧编码规范"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-coding-standard-ndk-arkts
fileName: bpta-stability-coding-standard-ndk-arkts
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性优化 > 稳定性编码规范"
updated: "2026-11-30 08:03:29"
---
# NDK开发ArkTS侧编码规范

ArkTS通过引用编译好的so文件来调用native方法。为避免不规范引用导致的运行时异常和故障排查成本，开发者应按照本文的标准进行引用。

NDK工程创建步骤及目录结构可参考：[创建NDK工程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/create-with-ndk)。

#### import本模块的so

**配置依赖**：

模块根目录 > oh-package.json5

```
{
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "",
  "author": "",
  "license": "",
  "dependencies": {
    // Dependent shared libraries
    "libentry.so": "file:./src/main/cpp/types/libentry"
  }
}
```

依赖文件中引用的so名称，要与CMakeLists.txt文件中定义的模块名称保持一致。

模块根目录 > src > main > cpp > CMakeLists.txt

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

# Declare a shared library artifact named libentry.so, where SHARED indicates that the artifact is a dynamic library, and napi_init.cpp is the source code for the artifact.              
add_library(entry SHARED napi_init.cpp)

# Declare the third-party library libace_napi.z.so required for linking the artifact entry
target_link_libraries(entry PUBLIC libace_napi.z.so)
```

**引用native方法**：

引用的so文件名称必须与oh-package.json5中定义的一致。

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

调用的方法名称必须与.d.ts文件中导出的方法名一致。

模块根目录 > src > main > cpp > types > libentry > index.d.ts

```
export const add: (a: number, b: number) => number;
```

#### import其它模块的so

开发者可以在har/hsp中编写公共的so，供其他模块调用。

#### 引用方模块

**本地依赖**：

模块根目录 > oh-package.json5

```
{
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "",
  "author": "",
  "license": "",
  "dependencies": {
    // Depend on other modules within the current project
    "library": "file:../library"
  }
}
```

**远程依赖**：

运行命令

```
ohpm install library --registry http://localhost:8088/repos/ohpm
```

工程根目录 > oh-package.json5 中会自动配置依赖。

```
{
  "name": "depend_othermodule_so",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "",
  "author": "",
  "license": "",
  "dependencies": {
    // The name must match the remote module name
    "library": "^2.0.0"
  },
  "devDependencies": {
    "@ohos/hypium": "1.0.17",
    "@ohos/hamock": "1.0.1-rc2"
  }
}
```

引用native方法

：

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

#### 导出方模块

通过统一出口将napi导出。

模块根目录 > index.ets

```
import testNapi from 'liblibrary.so';
export {testNapi}
```

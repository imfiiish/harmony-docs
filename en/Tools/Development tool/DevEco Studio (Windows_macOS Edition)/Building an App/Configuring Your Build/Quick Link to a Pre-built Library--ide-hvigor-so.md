---
title: "Quick Link to a Pre-built Library"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-so
fileName: ide-hvigor-so
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Configuring Your Build"
updated: "2026-12-03 06:51:10"
---
# Quick Link to a Pre-built Library

Hvigor provides the quick link feature for you to use the native-related .so library and .h or .hpp interface file in a dependent module in your project.

#### Header Files

- For a shared package:
  If an interface file such as .h file exists in the **include** directory of the shared package, Hvigor automatically adds the directory to the CMake interface directory.
- For a local dependent module:
  If an interface file such as .h file exists in the local dependent module, you can specify the interface file directory in under
  buildOption/nativeLib/headerPath
  in the
  build-profile.json5
  file.
  ```
  "buildOption": {
    "nativeLib": {
      "headerPath": "src/main/cpp/include"
    }
  }
  ```

#### Pre-built Library

If the .so library in a shared package or local dependent module is referenced in your project, Hvigor will generate CMake [config-file packages](https://cmake.org/cmake/help/latest/manual/cmake-packages.7.html#config-file-packages) during compilation and automatically import the .so library through CMake [find_package](https://cmake.org/cmake/help/latest/command/find_package.html#find-package). You only need to declare the library link in ${*moduleName*::*soName*} format in the **CMakeLists.txt** script, where *moduleName* indicates the dependent module name and *soName* indicates the .so library name.

For example, in the **oh-package.json5** file, add the dependency on the **curl** shared package that contains **libcurl.so**:

```
// oh-package.json5
"dependencies": { 
  "curl": "1.0.0" 
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/zmWf74JjSAu8TXheb4uTbQ/en-us_image_0000002792863076.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=988C294AFEB4D4BC6FB2404BA4502BCE2CDBE6D0BA516164B01184D5D92E0810)

Declare the link in the **CMakeLists.txt script** of the project:

```
// CMakeLists.txt
add_library(entry SHARED napi_init.cpp)
# ${moduleName::soName}.
target_link_libraries(entry PUBLIC curl::curl)
```

For a local module, an HAR exposes only the .so libraries built by the module, while an HSP exposes not only the .so libraries built by the module but also those on which the module depends.

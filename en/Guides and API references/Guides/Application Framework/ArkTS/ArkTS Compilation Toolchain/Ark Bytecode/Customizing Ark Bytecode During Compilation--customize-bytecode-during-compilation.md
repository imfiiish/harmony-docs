---
title: "Customizing Ark Bytecode During Compilation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/customize-bytecode-during-compilation
fileName: customize-bytecode-during-compilation
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Compilation Toolchain > Ark Bytecode"
updated: "2026-12-02 11:50:55"
---
# Customizing Ark Bytecode During Compilation

You can modify Ark bytecode files using the customization capabilities provided by the ArkTS compilation toolchain.

#### Configuration

Develop a dynamic library file to manipulate Ark bytecode files. In the **build-profile.json5** file of the project, add the [transformLib option](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkoptions-guide#transformlib) and set its value to the path of the dynamic library. The compiler loads the dynamic library at the specified time and executes the **Transform** method in the library.

#### Execution

If **transformLib** is configured and the dynamic library file is successfully loaded, the compiler generates an Ark bytecode file to the default location. It then calls the **Transform** method in the dynamic library, passing the path of the Ark bytecode file as a parameter. The **Transform** method, which includes developer-defined modification logic, is used to regenerate the Ark bytecode file. The operation of updating the bytecode file to disk is executed by the user.

Below is a template for a dynamic library, which you can use to implement the specific logic for the **Transform** method as required.

#### How to Develop

1. Create the source code for the dynamic library.
  example.cpp:
  ```
  /**
   * @brief Entry method for modifying the Ark bytecode file.
   * @param abc_path Path for storing the Ark bytecode file to be processed.
   */
  extern "C" int Transform(const char *abc_path)
  {
      // You can read the Ark bytecode file corresponding to abc_path, modify related data based on the Ark bytecode format, and generate a new Ark bytecode file.
      return 0;
  }
  ```
2. Use a C language compiler (g++) to compile the dynamic library.
  Windows:
  ```
  g++ --shared -o example.dll example.cpp
  ```
  Linux:
  ```
  g++ --shared -o example.so example.cpp
  ```
  macOS:
  ```
  g++ --shared -o example.so example.cpp
  ```
3. In DevEco Studio, configure the **transformLib** option in the **build-profile.json5** file. (The following uses the Windows environment as an example.)
  Set the option to the path of the link library file generated in step 2. In this example, the path is in the **dll** directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/udOYcMO3QoyPJlugEloyug/en-us_image_0000002800268626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=825B95199E7EAF3228EFDC1C5651AB806F676A121293A50EF33FECFCBA6FDC0A)
4. Recompile the project to customize the Ark bytecode.

---
title: "Analyzing Exception Stack Traces"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle
fileName: ide-exception-stack-parsing-principle
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:33"
---
# Analyzing Exception Stack Traces

#### Introduction to Build Products

#### ArkTS Debug Product: sourceMaps.map

**sourceMaps.map** is a build product in release mode, stored in **{ProjectPath}/{ModuleName}/build/{product}/cache/default/default@CompileArkTS/esmodule/release/sourceMaps.map**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/-KElDWV3TC-DxCm7I--Gvw/en-us_image_0000002793022726.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C47B12424A77911C9F82765A49CB821FEF1BA7EE977776899E3F5CE1429BD133)

#### C++ Debug Product: Debug .so Files

The .so files with debugging information are stored in **{ProjectPath}/{ModuleName}/build/{product}/intermediates/libs**.

For details, see [Retaining Debugging Information with .so Files in Release Builds](#section5147812132).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/IdHOMzjWS52HiSShmkcwOw/en-us_image_0000002821822661.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE797350134F7D1D0EE2CAA5174E3CF70287D94B35E57AF57927AC9D72ACDA05)

#### Code Obfuscation Product: nameCache.json

**nameCache.json** is an obfuscation mapping table, a build product in release mode, stored in **{ProjectPath}/{ModuleName}/build/{product}/cache/default/default@CompileArkTS/esmodule/release/obfuscation**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/nqKEgCoYQJurM2GlbT_pPQ/en-us_image_0000002793022720.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=694CB695F9B6A6B1E22EBC4A9193E14A42E15609B3EAF700C8487C468F8CA4E3)

#### C++ Stack Trace Analysis Principles

#### Build Option Differences

- Debug: No code optimization is performed, and debugging information is attached. This option is recommended if the issue can be consistently reproduced.
- Release: Maximizes code optimization, without debugging information attached.
- RelWithDebInfo: Similar to the Release mode, this mode optimizes code while retaining some debugging information. By default, the O2 optimization is used for code optimization, which may result in the inability to parse specific code lines. If this issue occurs, add the following configuration to the CMakeLists.txt file, replacing crash.cpp with the .cpp file where the exception occurred.
  ```
  set_source_files_properties(crash.cpp PROPERTIES COMPILE_FLAGS "-O0 -g -DNDEBUG")
  ```

#### Retaining Debugging Information with .so Files in Release Builds

Typically, symbol tables and debugging information are stripped from .so files in release builds.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/wb816Rz-Qme2X_hQFkIgRw/en-us_image_0000002821822651.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E9A52C23BAFCD6C48CC7D067102AAC5D182E79F60053371E6AF1F359568C069)

To retain the symbol table and debugging information in the .so file, configure the following under **buildOption/externalNativeOptions** in the **build-profile.json5** file: **"arguments": "-DCMAKE_BUILD_TYPE=RelWithDebInfo"**.

```
{
  "apiType": "stageMode",
  "buildOption": {
    "externalNativeOptions": {
      "path": "./src/main/cpp/CMakeLists.txt",
      "arguments": "-DCMAKE_BUILD_TYPE=RelWithDebInfo",
      "cppFlags": "",
    }
  },
}
```

The compilation yields two .so outputs:

- libs: .so files with debugging information.
- stripped_native_libs: .so files stripped of debugging information and other redundant data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/hylQR0xFRWmi2irmf9lu3A/en-us_image_0000002821742667.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=221EDAF2C6E2937DC9110972743D9EA5748F2A340D009149F8EBDE0EFB56ABED)

#### C++ Stack Trace Analysis Process

llvm-addr2line (stored in **sdk/default/openharmony/native/llvm/bin** under the DevEco Studio installation directory) is a tool that resolves function addresses to file names and line numbers.

Given an address in an executable file or an offset address in a relocatable object, the tool uses debugging information to find the associated file name and line number.

The table below lists common parameters.

| Name | Description |
| --- | --- |
| -a | Displays the address in hexadecimal notation. |
| -C | Decodes symbolic names to user-level names. |
| -e | Sets the name of the executable file whose address needs to be converted. |
| -f | Displays the file name, line number, and function name. |
| -F | Displays the function name and file line number. |
| -j | Reads the offset of the specified part instead of the absolute address. |
| -p | Configures each address information to appear on a separate line. |

Examples:

View the file name, line number, and function name.

```
llvm-addr2line -f -e File.so
```

Find the code location corresponding to a specific address.

```
llvm-addr2line 0x00000000004005e7 -e test -f -C -s
```

Sample code:

```
llvm-addr2line -e libapplication.so 00003714 -f -C
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/mwIpsyDfR2OIwJr7_GgWHA/en-us_image_0000002821822669.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E15172E0FAF25D1A171FB4082FD5A83910CBC8F6F8E0DA593A4D3DCCA6C9B00)

ASan stack trace analysis

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/zs3peAEHTPuhtnt1dYgQKw/en-us_image_0000002821822663.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB0FE580D1980FB762D2972D37F404EBF907A5EE4436AAFE1824041902EF6A64)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/FKTZ_a34QAC0SPkLLowC7Q/en-us_image_0000002821742659.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BC2E0DA0803FF08C9B3837BC04479C8952B9F4B4190B635AB94019E46360BAF)

#### ArkTS Stack Trace Analysis Principles

#### sourceMap Format

**Figure 1**Source code 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/2yKXPKVrRgWWwzppgrqLqQ/en-us_image_0000002792862750.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CF9D0A8CEBA583BFCE8B57467A9E2BFD9AA381C659F95DE9BC398F472E057E5)

**Figure 2**Build product 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/h59Glg_pRFm1edBrXx9MHg/en-us_image_0000002793022722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=83199B55BD9287465A9EA0C7ED8200A9F637AA6348ED9596510A4E32B3E8D37B)

**Actual code line mapping:**

70->29

71->30

72->31

73->32

**sourceMap structure**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/HfUzMOr-QEGHKsAS5QsP9w/en-us_image_0000002821742653.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B5B7697405737F0D2CB62C25664B7BCE89631025BA208A5D62CF0B30380FAC6)

The **sourceMaps.map** file, as an individual module build product, is a merged file that contains the mapping relationships of all the files in that module. Each JSON has a key that serves as the primary key for the unique path of the build product. The running program's .abc file retains the corresponding key information. When an exception occurs during runtime and the code is attributed to this file, the output information is the key in the file. **sources** is the actual source code file information used for stack trace decompression; **mappings** is an encoded line and column number mapping table, with each file having an independent mapping relationship.

- key: For details, see sourceMap Parsing Process.
- version: sourcemap standard version. Currently, it is 3.
- file: name of the generated file.
- sources: list of source file URLs.
- names: all variable and property names before conversion.
- mappings: string that records location information.
- sourceRoot: directory address of the source file, which can be used to reposition the source files on the server.
- entry-package-info:"entry|1.0.0": name and version from the module's oh-package.json file, used to associate with the resources of the de-obfuscation nameCache-specified version.
- package-info: "har1|1.0.0": name and version of any other module specified in the dependencies field of the oh-package.json file. This information is useful for secondary parsing of sourceMap for third-party libraries.

#### sourceMap Parsing Process

The following figure illustrates the structured parsing process for each key in the source map. Taking **entry|har1|1.0.0|src/main/ets/pages/w.ts** as an example, the fields are separated by the "|" delimiter and have the following meanings:

**entry** is the name of the module defined in the **oh-package.json5** file, **har1|1.0.0** is the name and version of the dependent HAR package defined in the **oh-package.json5** file (or the module's own name and version if there is no dependent package), and **src/main/ets/pages/w.ts** is the path to the referenced source file.

**Figure 3**Structured key processing in the sourceMap 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/fkkKNczKR7miFRTsPbNVTA/en-us_image_0000002792862748.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=38DC44FF044FBF5038C31AC8F3E78EC97DD06AF1224BFF252D9EE9A7221E1D67)

#### De-obfuscation Analysis Principles

For details about code obfuscation configuration, see [Code Obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-obfuscation).

#### Introduction to the Code Obfuscation Product

The code obfuscation product is in effect an obfuscation mapping table: **$ProjectPath\$ModuleName\build\$product\cache\default\default@CompileArkTS\esmodule\release\obfuscation\nameCache.json**.

```
{
  "home/src/main/ets/homeability/HomeAbility.ets": {
    "IdentifierCache": {
      "#AbilityConstant": "AbilityConstant",
      "#hilog": "hilog",
      "#UIAbility": "UIAbility",
      "#Want": "Want",
      "#window": "window",
      "HomeAbility#onWindowStageCreate#__function": "i"
    },
    "MemberMethodCache": {
      "onCreate:10:16": "onCreate",
      "onDestroy:18:20": "onDestroy",
      "onWindowStageCreate:22:33": "onWindowStageCreate",
      "onWindowStageDestroy:35:38": "onWindowStageDestroy",
      "onForeground:40:43": "onForeground",
      "onBackground:45:48": "onBackground"
    },
    "obfName": "home/src/main/ets/homeability/HomeAbility.ets"
  },
  "compileSdkVersion": "5.0.0.25",
  "entryPackageInfo": "home|1.0.0",
  "PropertyCache": {
    "integratedHsp": "i",
    "asanClick": "j",
    "Index_Params": "m",
    "testNapi": "o",
    "Index": "t",
    "testObfuscation": "g2"
  }
}
```

- originalfieldname: This field represents the original file path and name of each file, such as home/src/main/ets/homeability/HomeAbility.ets in the preceding example.

- ObfName: This field's key is fixed, and its value is the obfuscated name of each file, which is paired with the original field name.
  ```
  "obfName": "home/src/main/ets/pages/a.ts"
  ```
- IdentifierCache: The value of this field corresponds to the mapping relationship between the variable names before and after obfuscation in the file.
  Variables are classified as common variables and class method variables.
  The format of the mapping relationship for common variables is as follows:
  ```
  originalvariablename :  obfuscatedvariablename
  ```
  - originalvariablename: original variable name.
  - obfuscatedvariablename: obfuscated variable name.
  The format of the mapping relationship for class method variables is as follows:
  ```
  /*--------------------------key----------------------------------  :  -----------value----------*/
  originalmethodname: originalmethodstartline: originalmethodendline :  obfuscatedmethodname
  ```
  - originalmethodname: original method name.
  - [: originalmethodstartline: originalmethodendline]: start line number and end line number of the original method. The left and right ends are both closed intervals.
  - obfuscatedmethodname: obfuscated method name.
- MemberMethodCache: The value of this field corresponds to the mapping relationship between the member method names before and after obfuscation in the file.
  When property obfuscation is enabled, the format of the member method mapping relationship is as follows:
  ```
  /*--------------------------key---------------------------------  :  -----------value----------*/
  originalmethodname:originalmethodstartline:originalmethodendline  :  obfuscatedmethodname
  ```
  When property obfuscation is not enabled, the format of the member method mapping relationship is as follows:
  ```
  /*--------------------------key-------------------------------------  :  -----------value----------*/
  originalmethodname : originalmethodstartline : originalmethodendline  :  originalmethodname
  ```
  - originalmethodname: original member method name.
  - [: originalmethodstartline: originalmethodendline]: start line number and end line number of the original member method. The left and right ends are both closed intervals.
  - obfuscatedmethodname: obfuscated member method name.
- PropertyCache: The value of this field is the mapping relationship between all global property names before and after obfuscation. This field has a value only when property obfuscation is enabled.
  The format of the property name mapping relationship is as follows:
  ```
  /*--------key-------  :  -----------value----------*/ 
  originalpropertyname  :  obfuscatedmethodname
  ```
  - originalpropertyname: original property name.
  - obfuscatedmethodname: obfuscated property name.

#### Code Obfuscation Analysis Process

The exception stack is as follows:

```
Pid:58348
Uid:20020156
Reason:RangeError
Error name:RangeError
Error message:The number cannot be converted to a BigInt because it is not an integer
Stacktrace:
Cannot get SourceMap info, dump raw stack:
    at g2 (home|home|1.0.0|src/main/ets/pages/a.ts:6:6)
    at getVersion (home|home|1.0.0|src/main/ets/pages/a.ts:2:2)
    at anonymous (home|home|1.0.0|src/main/ets/pages/Index.ts:61:61)
```

1. After transcoding via sourceMap, the stack trace is as follows:
  ```
  at g2 (home/src/main/ets/pages/tool.ts:7:27)
  at getVersion (home/src/main/ets/pages/tool.ts:2:30)
  at anonymous (home/src/main/ets/pages/Index.ets:23:40)
  ```
  **a.ts** is restored to **tool.ts** via sourceMap.
  ```
  "home|home|1.0.0|src/main/ets/pages/a.ts": {
      "version": 3,
      "file": "tool.ts",
      "sources": [
        "home/src/main/ets/pages/tool.ts"
      ],
      "names": [],
      "mappings": "AAAA,MAAM,CAAC,OAAO,UAAU,UAAU,IAAI,MAAM;IAC1C,IAAI,KAAM,IAAiB,CAAA;IAC3B,UAAW;AACb,CAAC;AAED,eAA2B,MAAM;IAC/B,IAAI,GAAG,GAAG,MAAM,CAAC,MAAM,CAAC,CAAA;IACxB,OAAO,GAAG,CAAC;AACb,CAAC",
      "sourceRoot": "",
      "entry-package-info": "home|1.0.0"
    }
  ```
2. Conduct function-level file name mapping.
  Check the obfuscation mapping table **$ProjectPath\$ModuleName\build\$product\cache\default\default@CompileArkTS\esmodule\release\obfuscation\nameCache.json**.
  ```
  "home/src/main/ets/pages/tool.ts": {
      "IdentifierCache": {
        "getVersion#res": "h2",
        "#testObfuscation:6:9": "g2"
      },
      "MemberMethodCache": {},
      "obfName": "home/src/main/ets/pages/a.ts"
    }
  ```
  The **IdentifierCache** and **MemberMethodCache** fields save the mapping relationship between the method names before and after obfuscation, in the following format: "source code method name:start line:end line":"obfuscated method name".
  The "source code method name" in the source code represents the parent-child relationship. Therefore, you can use the number sign (#) to retain the last name after mapping.
  The first stack has the obfuscated method name **g2**. If there are multiple **g2** entries, you need to filter them by line number range. Therefore, use the above fields to restore this method name:
  1. Find the mapping table based on key(home/src/main/ets/pages/tool.ts).
  2. Find all entries in the above field where the obfuscated method name is g2. The entry found is:
    ```
    "#testObfuscation:6:9": "g2"
    ```
  3. Find the entry whose line number range includes the line number restored in step 1. The line number obtained in step 1 is 7, which is included in 6–9. Therefore, the corresponding source code method name is #testObfuscation, and the result after string processing is testObfuscation.
    ```
    at testObfuscation (home/src/main/ets/pages/tool.ts:7:27)
    at getVersion (home/src/main/ets/pages/tool.ts:2:30)
    at anonymous (home/src/main/ets/pages/Index.ets:23:40)
    ```

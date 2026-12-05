---
title: "异常堆栈解析原理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle
fileName: ide-exception-stack-parsing-principle
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:34:00"
---
# 异常堆栈解析原理

#### 构建产物介绍

#### ArkTS调试产物sourceMap

release模式编译产物，产物位置：{ProjectPath}/{ModuleName}/build/{product}/cache/default/default@CompileArkTS/esmodule/release/sourceMaps.map

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/erXBl08vRrqbjH7jYV7P3A/zh-cn_image_0000002793022726.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=82D482933C5665454E39701B83CB362781CD6342C674C9B7D03A54957F65EEF3)

#### C++调试产物debug so

带调试信息的so数据，产物位置：{ProjectPath}/{ModuleName}/build/{product}/intermediates/libs

配置方式请参考[release编译带调试信息的so](#section5147812132)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/RYOVVw9TSNGZB0X4xAG8XQ/zh-cn_image_0000002821822661.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=70A1B36C67E9AA90F37CDE7119EE82933988E40B775745A4A6946823DF1AAF51)

#### 代码混淆产物nameCache

反混淆映射表，release模式编译产物，产物位置：{ProjectPath}/{ModuleName}/build/{product}/cache/default/default@CompileArkTS/esmodule/release/obfuscation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/b43-9K_0SeCZ4ynh7Lq9CQ/zh-cn_image_0000002793022720.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6A55926358343B0A5D2ECD90429C3562051926814372D85BF3CA317EF930395)

#### C++堆栈解析原理

#### 编译选项差异

- Debug：不优化代码，附加调试信息，如果能够稳定复现，建议优先使用该选项。
- Release：最大化优化代码，但不包含调试信息。
- RelWithDebInfo：近似于Release模式，既进行了代码优化，同时保留部分调试信息；代码优化默认采用O2的优化，该优化可能会导致无法解析到具体代码行，出现该问题可在CMakeLists.txt中增加以下配置，其中crash.cpp需要替换为产生异常的cpp文件。
  ```
  set_source_files_properties(crash.cpp PROPERTIES COMPILE_FLAGS "-O0 -g -DNDEBUG")
  ```

#### release编译带调试信息的so

通常release的so中的符号表、调试信息会被移除。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/FhzWYcX6QjWBZxMz2fMpeQ/zh-cn_image_0000002821822651.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F40550F757A250731C27CF2947C1E7784945948016D181248B0142F7D3E1EBF0)

若需要保留so文件中的符号表、调试信息，需要在build-profile.json5的buildOption/externalNativeOptions中配置参数："arguments": "-DCMAKE_BUILD_TYPE=RelWithDebInfo"。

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

编译后会生成2份so产物：

- libs：带调试信息的so。
- stripped_native_libs：移除调试信息等冗余数据后的so。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/KIrpBnUZTRa1ppRr232icw/zh-cn_image_0000002821742667.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=08304EAAEEF42C561872DADFF8924933C60293912145CA88156DCE23E244FB1E)

#### C++堆栈解析流程

llvm-addr2line（在DevEco Studio安装目录的sdk/default/openharmony/native/llvm/bin目录下）是将函数地址解析成文件名或行号的工具。

给出一个可执行文件中的地址或一个可重定位对象中的偏移部分的地址，使用调试信息来找出与之相关的文件名和行号。

常用参数：

| 参数 | 用途 |
| --- | --- |
| -a | 以十六进制形式显示地址 |
| -C | 将符号名解码为用户级别的名字 |
| -e | 设置需要转换地址的可执行文件名 |
| -f | 显示文件名、行号和函数名信息 |
| -F | 显示函数名及文件行号 |
| -j | 读取指定部分的偏移量，而不是绝对地址 |
| -p | 每个地址信息单独占一行 |

参考示例：

查看文件名、行号和函数名相关信息：

```
llvm-addr2line -f -e File.so
```

查找指定的地址所对应的代码位置：

```
llvm-addr2line 0x00000000004005e7 -e test -f -C -s
```

例如：

```
llvm-addr2line -e libapplication.so 00003714 -f -C
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/83aPJQEJREi7zyJmyUp-SQ/zh-cn_image_0000002821822669.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4D44DCFA159DECE8F5D60FC163C3779CD6917D30BB3279649A8007061A43A01)

ASan堆栈解析：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/eyNh3TNISM2df-X4vlR22w/zh-cn_image_0000002821822663.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E16E990A34C8310C5D659B27384ECE5ACBF3E42D9563C58B9D358A71FA8D6CE)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/TEqG3XgNRNygGb3p6BlP5Q/zh-cn_image_0000002821742659.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=93D77F0D3790B4EC7B895F50A018DAC8AF80B20C69E889DE68525ECF0AF6EB67)

#### ArkTS堆栈解析原理

#### sourceMap格式

**图1**源码 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/yE0xZI9MSX6DluPexdWUvQ/zh-cn_image_0000002792862750.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=86E5AFB1475C7900E9BCF00ECE27BD1C27D092206DF63477AAB762555524F085)

**图2**编译后产物 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/TgvG5XtyR32bFHim8BOrWQ/zh-cn_image_0000002793022722.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=4419962315DA21A362B2FF7EFF5D834937B117EF7701F77453BCC0AD4C21FE70)

**实际代码行映射关系：**

70->29

71->30

72->31

73->32

**sourceMap结构：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/_dHSLr27SSO-T5WSzmnrLQ/zh-cn_image_0000002821742653.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=691842E8334EB7064ACB8BF6EC5621FBF6BB5752517673E119B469BED2EF50E1)

单个module构建产物sourceMaps.map为merge文件，实际包含该模块的所有文件的映射关系；每个json中key以编译构建产物的唯一路径作为主键，运行程序的abc中保留了对应的key信息，当运行时异常代码归属到该文件时输出信息为该key，sources为实际源码文件信息，用于异常堆栈还原源码；mappings为编码后的行列号映射表，每个文件有独立的映射关系。

- key：参考sourceMap解析流程。
- version：目前source map标准的版本为3。
- file：生成的文件名。
- sources：源文件地址列表。
- names：转换前的所有变量名和属性名。
- mappings：记录位置信息的字符串。
- sourceRoot：源文件目录地址，可以用于重新定位服务器上的源文件。
- entry-package-info："entry|1.0.0" 对应模块本身的oh-package.json中的name及version，用于关联反混淆nameCache资源版本。
- package-info: "har1|1.0.0" 对应非模块本身的oh-package.json中的name及version，即dependencies引用的代码，可用于引用三方库二次解析sourceMap。

#### sourceMap解析流程

下图是sourceMap中每个json的key的结构化处理过程，以“entry|har1|1.0.0|src/main/ets/pages/w.ts”为例，各字段含义如下。

以“|”为分隔符，entry是本模块oh-package.json5中的name，har1|1.0.0是依赖的har1包的oh-package.json5中的name和version（如果没有依赖包，则是本模块oh-package.json5中的name和version），src/main/ets/pages/w.ts是引用的源码文件路径。

**图3**sourceMap中的key结构化处理 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/ehmsR_lWR9y8WBwcokzGtA/zh-cn_image_0000002792862748.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=775BBEFCD70529F143899BE0214A40A3E2FB6A53954A06D5CF6BBAF51C92C410)

#### 反混淆解析原理

代码混淆配置请参考[代码混淆](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-build-obfuscation)。

#### 代码混淆产物介绍

混淆映射表：$ProjectPath\$ModuleName\build\$product\cache\default\default@CompileArkTS\esmodule\release\obfuscation\nameCache.json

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

- originalfieldname：该字段为每个文件的原始文件路径及名称，例如以上的"home/src/main/ets/homeability/HomeAbility.ets"。

- ObfName：key为固定字段，value为每个文件混淆后的名称，与originalfieldname配对。
  ```
  "obfName": "home/src/main/ets/pages/a.ts"
  ```
- IdentifierCache：该字段对应的值为该文件下的变量名混淆前后的映射关系。
  变量名分为两类：普通变量、类方法变量。
  普通变量映射关系的格式如下：
  ```
  originalvariablename :  obfuscatedvariablename
  ```
  - originalvariablename 表示原始的变量名称。
  - obfuscatedvariablename 表示混淆后的变量名称。
  类方法变量映射关系的格式如下：
  ```
  /*--------------------------key----------------------------------  :  -----------value----------*/
  originalmethodname: originalmethodstartline: originalmethodendline :  obfuscatedmethodname
  ```
  - originalmethodname 表示原始的方法名称。
  - [:originalmethodstartline:originalmethodendline] 表示原始的方法起始行数与结束行数，左右都是闭区间。
  - obfuscatedmethodname 表示混淆后的方法名称。
- MemberMethodCache：该字段对应的值为该文件下的成员方法名混淆前后的映射关系。
  开启属性混淆时，成员方法映射关系的格式如下：
  ```
  /*--------------------------key---------------------------------  :  -----------value----------*/
  originalmethodname:originalmethodstartline:originalmethodendline  :  obfuscatedmethodname
  ```
  未开启属性混淆时，成员方法映射关系的格式如下：
  ```
  /*--------------------------key-------------------------------------  :  -----------value----------*/
  originalmethodname : originalmethodstartline : originalmethodendline  :  originalmethodname
  ```
  - originalmethodname 表示原始的成员方法名称。
  - [:originalmethodstartline :originalmethodendline] 表示原始的成员方法起始行数与结束行数，左右都是闭区间。
  - obfuscatedmethodname 表示混淆后的成员方法名称。
- PropertyCache：该字段对应的值为全局所有属性名混淆前后的映射关系，只有在开启属性混淆时才会有值。
  属性名映射关系格式如下：
  ```
  /*--------key-------  :  -----------value----------*/ 
  originalpropertyname  :  obfuscatedmethodname
  ```
  - originalpropertyname 表示原始的属性名称。
  - obfuscatedmethodname 表示混淆后的属性名称。

#### 代码混淆解析

异常堆栈如下：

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

1. 经过sourceMap映射转码堆栈如下：
  ```
  at g2 (home/src/main/ets/pages/tool.ts:7:27)
  at getVersion (home/src/main/ets/pages/tool.ts:2:30)
  at anonymous (home/src/main/ets/pages/Index.ets:23:40)
  ```
  a.ts通过sourceMap还原为tool.ts。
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
2. 函数级文件名映射。
  查看混淆映射表：$ProjectPath\$ModuleName\build\$product\cache\default\default@CompileArkTS\esmodule\release\obfuscation\nameCache.json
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
  该字段的IdentifierCache与MemberMethodCache中保存了方法名混淆前后的映射关系，对应格式为："源码方法名:该方法起始行号:该方法结束行号":"混淆后方法名"。
  源码方法名中的"源码方法名"代表上下级关系，故匹配后可以通过"#"保留最后名称。
  第一条堆栈混淆后的方法名为"g2"，若存在多个"g2"则需要通过行号范围过滤，故利用上述字段对该方法名进行还原：
  1. 通过key(home/src/main/ets/pages/tool.ts)查找到映射表。
  2. 在上述字段中找出所有混淆后方法名为"g2"的条目，该条目为：
    ```
    "#testObfuscation:6:9": "g2"
    ```
  3. 找到行号范围包含步骤一中还原后行号的条目，步骤一中得到的行号为7包含在6-9之内，因此可以得到源码对应方法名为"#testObfuscation"，经过字符串处理结果为"testObfuscation"。
    ```
    at testObfuscation (home/src/main/ets/pages/tool.ts:7:27)
    at getVersion (home/src/main/ets/pages/tool.ts:2:30)
    at anonymous (home/src/main/ets/pages/Index.ets:23:40)
    ```

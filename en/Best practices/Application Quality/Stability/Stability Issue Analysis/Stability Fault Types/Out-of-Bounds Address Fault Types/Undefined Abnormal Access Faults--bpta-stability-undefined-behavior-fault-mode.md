---
title: "Undefined Abnormal Access Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-undefined-behavior-fault-mode
fileName: bpta-stability-undefined-behavior-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Out-of-Bounds Address Fault Types"
updated: "2026-11-23 13:54:04"
---
# Undefined Abnormal Access Faults

During program running, some operations may pass compilation but violate the behavior constraints specified by the program language criterion, potentially leading to undefined behavior. Such problems are usually caused by incorrect use of memory access, data operation, and type conversion rules in the program. After an undefined behavior occurs, the program execution result is unpredictable, which may cause data exceptions, program crashes, or security risks. After [enabling UBSan](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ubsan#section19738384313), the system can check potential undefined behaviors of apps during runtime and output the exception location and specific cause to help you locate and fix the problem. Based on typical cases, this topic describes the log characteristics and locating methods of such problems, including:

- Unaligned Variable Pointer Access
- Unaligned Member Pointer Access
- Data Type Conversion Exception
- Integer Overflow Operation
- Floating-point Number Conversion Overflow
- Division by Zero

#### Unaligned Variable Pointer Access

#### Root Cause

During pointer type conversion or address offset, the program does not ensure that the converted or offset address meets the alignment rule of the target type. As a result, an exception is triggered when data is accessed subsequently. Different data types have different memory alignment requirements. An invalidly constructed pointer may cause the processor to fail to correctly access the target data. After [enabling UBSan](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ubsan#section19738384313), the app checks the alignment of the pointer access address during runtime and reports such undefined behavior.

#### Problem Analysis

The possible causes of unaligned access to variable pointers are as follows:

1. The pointer address is not aligned due to offset.
2. The variable address is not aligned due to incorrect manual calculation.
3. The pointer address is not aligned due to pointer increment.
4. The variable address is not aligned because the variable address is obtained in non-criterion mode.

Analysis process:

1. Check the key fields in the UBSan log to determine the fault type. Based on the store/load to misaligned address keyword, it is preliminarily determined that the fault is caused by unaligned pointers.
2. Based on the call stack information output by UBSan, analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the source of the abnormal pointer based on the specific code. Check whether pointer offset, incorrect type conversion, or manual address calculation or memory management exists.

#### Keywords

Check whether the fault log contains the following keywords: **store/load to misaligned address**.

#### Case Analysis

**Case:** Incorrect conversion between different types

**Symptom**

UBSan detection is triggered during app running, and UBSan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence: The log shows that the exception type is **store to misaligned address**, indicating that the program writes data to the address that does not meet the alignment requirements.
  ```
  Reason:UBSAN
  D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:75:5: runtime error: store to misaligned address 0x005ac0c94201 for type 'int32_t' (aka 'int'), which requires 4 byte alignment
  0x005ac0c94201: note: pointer points here
  00 00 00  00 00 00 00 00 00 00 00  b9 27 e0 66 81 d5 f9 4c  16 61 62 69 6c 69 74 79  4e 61 6d 65 00
  ^
  #0 0x5bc891245c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xa1245c) (BuildId: e334d0e3b1e503fc1ab1d26b99c1c99b8f842133)
  #1 0x5aa4c8fad0  (/system/lib64/platformsdk/libace_napi.z.so+0x4fad0) (BuildId: 69af531e347ee63c838c4f14d23380da)
  #2 0x7e0f6fd8b8  (/system/lib64/module/arkcompiler/stub.an+0xe948b8)
  #3 0x7e0eceedc0  (/system/lib64/module/arkcompiler/stub.an+0x485dc0)
  
  SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:75:5 in
  ==com.example.dfx_test==25143==Process memory map follows:
  ```
2. Obtain the .so file with symbols and use the llvm-addr2line tool to parse the stack and obtain the detailed code location. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The following figure shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/59Pl8DQxRfyI5l1GZlE0fg/en-us_image_0000002795565026.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=017B6557EB97908DCB18805F49C756E02903B693216AE1DFFAFFA3013F92C17E)
  The code in line 75 of **ubsanTest.cpp** triggers an exception. According to the code, the exception is triggered when **pointer=42** is executed. The abnormal code is parsed line by line as follows:
  1. Line 73: The buffer pointer is forcibly cast to the int8_t* type.
  2. Line 74: The buffer is of the int8_t* type. That is, buffer+1 moves one int8_t (1 byte) backward. Then, reinterpret_cast is used to forcibly cast the pointer to the int32_t* type. However, reinterpret_cast only changes the pointer type interpretation and does not correct the address alignment. Therefore, the pointer points to an unaligned address.
  3. Line 75: The code attempts to write an int32_t value (4 bytes) to an unaligned address. UBSan detects that the target address of the storage operation does not meet the alignment rule of int32_t, and therefore triggers the store to misaligned address error.

**Conclusion and summary**

Unaligned access to a variable pointer means that when a program uses a pointer to access data, the address stored in the pointer does not meet the memory alignment requirements of the target data type. As a result, undefined behavior is triggered when read and write operations are performed using the pointer.

**Handling suggestion**

When accessing an object or converting the pointer type, ensure that the memory address meets the alignment requirements of the target type. Do not directly convert an unaligned memory address to an object pointer and access its members. In scenarios where raw memory data is parsed, use a secure data copy method (such as **memcpy()**) to copy the data to an object that meets the alignment requirements before accessing it.

#### Unaligned Member Pointer Access

#### Root Cause

The program generates a struct pointer through address offset or incorrect type conversion, but does not ensure that the pointer address meets the memory alignment requirements of the struct and its member types. As a result, when the struct pointer is used to access members, unaligned member access occurs, causing undefined behavior. After [UBSan](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ubsan#section19738384313) detection is enabled, such invalid alignment access can be detected during struct member access and an exception can be reported.

#### Problem Analysis

The possible causes of unaligned access to member pointers are as follows:

1. The struct pointer address is used after offset.
2. The address is manually calculated to generate a struct pointer.
3. The dynamic memory address is used as the struct address after secondary offset.
4. A non-struct storage area is forcibly converted into a struct pointer.

Analysis process:

1. Check the key error fields in the UBSan log to determine the fault type. Use the keyword **member access within misaligned address** and the **for type 'struct x'** field to obtain the type of the accessed object. In this field, **x** indicates the name of the struct where unaligned access occurs. It is preliminarily determined that the member pointer is not aligned.
2. Analyze the error stack based on the call stack information output by UBSan to determine the location where the exception is triggered. Use parsing tools such as llvm-addr2line to locate the code that triggers the exception and analyze the source of the object pointer. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).

#### Keywords

Check whether the fault log contains the keyword **member access within misaligned address**.

#### Case Analysis

**Case:** Unaligned access to struct members

**Symptom**

UBSan detection is triggered during app running, and UBSan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence: The log clearly indicates that the exception type is **member access within misaligned address**, which means that the program accesses struct members at an address that does not meet alignment requirements.
  ```
  Reason:UBSAN
  D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:351:14: runtime error: member access within misaligned address 0x005b9f5fbca1 for type 'struct IllegalOperandA', which requires 8 byte alignment
  0x005b9f5fbca1: note: pointer points here
   03 00 00  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  70 4a 55 9f 5b 00 00 00  01 80 6a 9f 00
                ^ 
      #0 0x5b93d525dc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xa125dc) (BuildId: d0cdf7247670257d496b145c8cc6daf67dbe496f)
      #1 0x5a75c71c80  (/system/lib64/platformsdk/libace_napi.z.so+0x71c80) (BuildId: 450a6d44bdb4f26d59104e95c83ef40c)
      #2 0x7f493aeb98  (/system/lib64/module/arkcompiler/stub.an+0xe86b98)
      #3 0x7f49251818  (/system/lib64/module/arkcompiler/stub.an+0xd29818)
  
  SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:351:14 in 
  ==com.example.dfx_test==58600==Process memory map follows:
  ```
2. Obtain the .so file with symbols and use the llvm-addr2line tool to parse the stack to obtain the symbol of call stack #0. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The following figure shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/XyRi7w-bQcaIaJ-PhlA_BQ/en-us_image_0000002795405086.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9A5A8841AA5C3E14AD26F526E8F6333F9C4EF1F24340B947898BE107A688F6B)
  The code in line 109 of **ubsanTest.cpp** triggers an exception. According to the code, the exception is triggered when **pointer->i32=7** is executed. The abnormal code is parsed line by line as follows:
  1. Lines 101 to 104: Define the struct IllegalOperandA, which contains multiple member variables of different types. Different member types have different alignment requirements. Therefore, the address of the struct object must meet the overall alignment rule.
  2. Line 107: The buffer obtains a continuous original memory space.
  3. Line 108: The address of the original memory space is offset. The address is converted into a struct pointer through type conversion.
  4. Line 109: The member is accessed through the struct pointer. In this case, the program calculates the position of the i32 member in the struct based on the memory layout of IllegalOperandA and writes data to the corresponding address. However, the address of the pointer is not a valid address that meets the struct access requirements. Therefore, when the struct member is accessed through this address, the actual access address does not meet the data alignment requirements of the member variable. As a result, UBSan detects an exception.

**Conclusion and summary**

During memory operations, the program does not ensure that the object address meets the alignment requirements of the corresponding type. Instead, it accesses the unaligned address as a valid object address. As a result, address misalignment occurs during object member access, leading to undefined behavior risks.

**Handling suggestion**

When accessing an object or converting a pointer type, ensure that the memory address meets the alignment requirements of the target type. Avoid directly converting a memory address that does not meet the alignment requirements into an object pointer and accessing struct members. In scenarios where raw memory data is parsed, avoid directly accessing unaligned data through type casting. Instead, use a secure data copy method (such as **memcpy()**) to copy the data to a target object that meets the alignment requirements, and then perform subsequent access.

#### Data Type Conversion Exception

#### Root Cause

When performing data type conversion, the program does not fully verify the compatibility between the source data and the target type, including differences in the data representation range and type storage rules. Instead, it directly converts or interprets data that does not meet the requirements of the target type as the target type. As a result, the target type cannot correctly represent or access the converted data, leading to undefined behavior. After [UBSan](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ubsan#section19738384313) is enabled, such invalid conversion can be detected during type conversion and subsequent data access, and an exception can be reported.

#### Problem Analysis

The possible causes of data type conversion exceptions are as follows:

1. Data that does not fall within the representation range of the target type is converted.
2. An invalid value is converted to the target type.
3. Forced conversions are performed between incompatible types.
4. Data is accessed after the pointer type is incorrectly converted.

Analysis process:

1. Check the key error fields in the UBSan log to determine the fault type. Based on the keyword **load of value x, which is not a valid value for type 'x'**, it is preliminarily determined that the fault type is a data type conversion exception.
2. Based on the call stack information output by UBSan, analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the pointer source, check whether there is an incorrect type conversion, and analyze whether the actual stored data matches the access type.

#### Keywords

Check whether the fault log contains the keyword **load of value**.

#### Case Analysis

**Case**: Invalid object access caused by invalid type conversion

**Symptom**

UBSan detection is triggered during app running, and UBSan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log clearly indicates that the exception is **load of value 2, which is not a valid value for type 'bool'**. (The read value is **2**, which is not a valid value for the bool type.)
  ```
  Module name:xxxx
  Version:1.0.1
  Pid:25400
  Uid:20020227
  Reason:UBSAN
  D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:58:9: runtime error: load of value 2, which is not a valid value for type 'bool'
      #0 0x5b375522ac  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xa122ac) (BuildId: 62aa1e682f1635fc5f284729dce3729f3df95231)
      #1 0x5a187cfad0  (/system/lib64/platformsdk/libace_napi.z.so+0x4fad0) (BuildId: 69af531e347ee63c838c4f14d23380da)
      #2 0x7e0883d8b8  (/system/lib64/module/arkcompiler/stub.an+0xe948b8)
      #3 0x7e07e2edc0  (/system/lib64/module/arkcompiler/stub.an+0x485dc0)
  
  SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:58:9 in 
  ==com.example.dfx_test==25400==Process memory map follows:
  ```
2. Obtain the .so file with symbols and use the llvm-addr2line tool to parse the stack to obtain the symbol of call stack #0. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The following figure shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/kL1aVKBDT-mtC8sVofREKw/en-us_image_0000002795405090.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADDF2C0CDD7706B618A78E9C9B22236FE7797A95EED179B97BB2B03A7530A15B)
  The code in line 58 of **ubsanTest.cpp** triggers an exception. According to the code, the exception is triggered when **res+=2** is executed. The abnormal code is parsed line by line as follows:
  1. Line 55: An int variable res is created.
  2. Line 56: The address pointing to the int object is forcibly processed as a bool pointer, but the object in the memory does not change.
  3. Line 57: When the conditional judgment statement is executed, a memory read operation is performed and the data is interpreted as a bool type. However, the bool type has only two valid states: 0 and 1.
  4. Line 58: The code accesses an object of the int type using a bool* pointer. As a result, the object type does not match the access type, leading to invalid type interpretation and undefined behavior.

**Conclusion and summary**

The program changes the access type of the object through type casting. As a result, the memory is accessed using an incorrect data type, and an invalid bool value is read.

**Handling suggestion**

Specify the data type to avoid unsafe implicit type conversion. Check the data range before conversion to avoid value overflow. Avoid mixed operations between signed and unsigned types. Avoid bypassing type safety checks through type casting.

#### Integer Overflow Operation

#### Root Cause

During the integer operation, the program does not fully consider the operand range and the calculation result may exceed the representation range of the target integer type. As a result, the calculation result exceeds the representation range of the current data type. Since signed integer overflow is an undefined behavior, the calculation result may be abnormal or the program behavior may be unpredictable. After [UBSan](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ubsan#section19738384313) is enabled, overflow operations that exceed the representation range of the type can be detected during integer operation execution and exceptions can be reported.

#### Problem Analysis

The possible causes of integer overflow are as follows:

1. The signed integer addition exceeds the representation range.
2. The signed integer subtraction is lower than the representation range.
3. The intermediate result of the calculation expression overflows.
4. The loop count variable increases, causing an overflow.

Analysis process:

1. Check the key error fields in the UBSan log to determine the fault type. The keyword **integer overflow** indicates that the fault type is integer overflow.
2. Analyze the error stack based on the call stack information output by UBSan, locate the position where the exception is triggered, use parsing tools such as llvm-addr2line to locate the specific code line, and analyze the data types and value ranges involved in the variable calculation. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).

#### Keywords

Check whether the fault log contains the keyword **signed integer overflow**.

#### Case Analysis

**Case**: Integer overflow occurs during abnormal calculation, triggering an exception.

**Symptom**

UBSan detection is triggered during app running, and UBSan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log clearly indicates that the exception is **signed integer overflow**.
  ```
  Module name:xxxx
  Version:1.0.1
  Pid:33206
  Uid:20020227
  Reason:UBSAN
  D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:48:24: runtime error: signed integer overflow: 2147483647 + 1 cannot be represented in type 'int'
      #0 0x5c82f121c4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xa121c4) (BuildId: c352a4edab7061cee3f10c7db08f275a4e5cec7f)
      #1 0x5b5cc8fad0  (/system/lib64/platformsdk/libace_napi.z.so+0x4fad0) (BuildId: 69af531e347ee63c838c4f14d23380da)
      #2 0x7f80efb8b8  (/system/lib64/module/arkcompiler/stub.an+0xe948b8)
      #3 0x7f804ecdc0  (/system/lib64/module/arkcompiler/stub.an+0x485dc0)
  
  SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:48:24 in 
  ==com.example.dfx_test==33206==Process memory map follows:
  ```
2. Obtain the .so file with symbols and use the llvm-addr2line tool to parse the stack to obtain the symbol of call stack #0. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The following figure shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/xBFkRndRTUK2dQZJ7A8vfw/en-us_image_0000002824005055.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D551FB240B5EE406BD6FF652957A8C614D419F86119188E9EB5AEFE91EF59FA0)
  The exception is triggered by the code in line 48 of **ubsanTest.cpp**. According to the code, the exception is triggered when **int32_t result=a+b** is executed. The abnormal code is parsed line by line as follows:
  1. Line 46: The variable a of the int32_t type has reached the maximum value (2147483647).
  2. Line 48: After the operand reaches the maximum value of the type, the value continues to be accumulated (2147483647+1 > INT32_MAX). As a result, the integer operation result exceeds the range that can be represented by the type.

**Conclusion and summary**

When performing signed integer operations, the program does not fully consider the data range of variables. As a result, the calculation result exceeds the value range that can be represented by the variable type, and the signed integer overflow undefined behavior is triggered. This problem may cause abnormal calculation results, affecting the correctness of the program logic.

**Handling suggestion**

Select a proper data type based on the actual value range of the variable to avoid using an integer type with an insufficient range to store the calculation result. In addition, add boundary checks before performing operations such as addition, subtraction, and multiplication to ensure that the calculation result does not exceed the value range that can be represented by the data type, thereby preventing integer overflow.

#### Floating-point Number Conversion Overflow

#### Root Cause

When converting the floating-point data type, the program does not effectively verify the value range of the source floating-point data. Instead, it directly converts the floating-point data that exceeds the value range of the target type into the target type. Because the target type cannot accurately represent the source data, the conversion result is invalid, causing an undefined behavior of floating-point number conversion overflow. After [UBSan](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ubsan#section19738384313) is enabled, conversion operations that exceed the value range of the target type can be detected during floating-point conversion, and an exception can be reported.

#### Problem Analysis

The possible causes of floating-point number conversion overflow are as follows:

1. The floating-point number exceeds the value range of the integer type when being converted to an integer.
2. The floating-point number is converted to an integer type with a smaller value range.
3. The floating-point calculation result is too large before conversion.

Analysis process:

1. Check the key error fields in the UBSan log to determine the fault type. If the log contains **xxx is outside the range of representable values of type 'x'**, where **xxx** indicates the actual value involved in the conversion and **type 'x'** indicates the target data type, the data to be converted exceeds the value range of the target type. This indicates a conversion overflow exception.
2. Analyze the error stack based on the call stack information output by UBSan, determine the location where the exception is triggered, and use parsing tools such as llvm-addr2line to locate the specific code line and analyze the existing type conversion. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).

#### Keywords

Check whether the fault log contains the keyword **outside the range**.

#### Case Analysis

**Case:** Floating-point conversion overflow

**Symptom**

UBSan detection is triggered during app running, and UBSan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log clearly indicates that the exception is **outside the range**.
  ```
  Module name:com.example.dfx_test
  Version:1.0.1
  Pid:43896
  Uid:20020227
  Reason:UBSAN
  D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:39:30: runtime error: 1e+51 is outside the range of representable values of type 'int'
      #0 0x5bb04d20fc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xa120fc) (BuildId: 34c5b8971bd527fc753fc7de411e5e022390de79)
      #1 0x5a9164fad0  (/system/lib64/platformsdk/libace_napi.z.so+0x4fad0) (BuildId: 69af531e347ee63c838c4f14d23380da)
      #2 0x7e483ee8b8  (/system/lib64/module/arkcompiler/stub.an+0xe948b8)
      #3 0x7e479dfdc0  (/system/lib64/module/arkcompiler/stub.an+0x485dc0)
  
  SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:39:30 in 
  ==com.example.dfx_test==43896==Process memory map follows:
  ```
2. Obtain the .so file with symbols and use the llvm-addr2line tool to parse the stack to obtain the symbol of call stack #0. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The following figure shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/tDbG0lOmSYOP2sqA7gYT0A/en-us_image_0000002824005057.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=141F6956971B4FB076ED06EF1FFB047F921F1DFA7420F6AF9A41F08056F8A0FF)
  The code in line 39 of **ubsanTest.cpp** triggers an exception. According to the code, the exception is triggered when **int m=static_cast<int>(n)** is executed. The abnormal code is parsed line by line as follows:
  1. Line 38: The variable n is set, and the stored value is 1e+51.
  2. Line 39: The value range of the int type is –2147483648 to 2147483647, but 1e+51 is far beyond this range. An exception is triggered when 1e+51 is converted to the int type.

**Conclusion and summary**

During the running of the program, when a floating-point number that exceeds the representation range of the target type is converted to the target type, UBSan detects the conversion exception.

**Handling suggestion**

Check the source data range before type conversion to ensure that the converted value falls within the representation range of the target type. The program should avoid unverified type casting and select an appropriate data type based on service requirements. In addition, for external floating-point data, validity check should be added to avoid conversion exceptions caused by invalid values.

#### Division by Zero

#### Root Cause

When performing a division operation, the program does not check the validity of the divisor. As a result, the divisor may be zero and still be used in the calculation. The divisor is zero, which does not meet the requirements of the division operation. As a result, the program performs an illegal division operation, causing undefined behavior. After [UBSan](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ubsan#section19738384313) is enabled, zero divisors can be detected during the execution of division operations and exceptions can be reported.

#### Problem Analysis

The possible causes of division by zero are as follows:

1. The constant 0 is directly used as the divisor.
2. The divisor is 0 due to missing condition judgment.
3. The divisor changes to 0 during the cyclic calculation.
4. The divisor is abnormal due to external input.
5. A zero divisor is generated during algorithm calculation.

Analysis process:

1. Check the key error fields in the UBSan log to determine the fault type. If the log contains the information **division by zero**, it can be preliminarily determined that a division by zero exception occurs.
2. Based on the call stack information output by UBSan, analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Check the division expression and analyze the cause of the divisor being 0.

#### Keywords

Check whether the fault log contains the keyword **division by zero**.

#### Case Analysis

**Case:** Division by zero occurs during abnormal calculation, and the loop condition is incorrect, triggering an exception.

**Symptom**

UBSan detection is triggered during app running, and UBSan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log clearly indicates that the exception is **division by zero**.
  ```
  Module name:xxxx
  Version:1.0.1
  Pid:24901
  Uid:20020227
  Reason:UBSAN
  D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:17:13: runtime error: division by zero
      #0 0x5ca7111fd8  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xa11fd8) (BuildId: c352a4edab7061cee3f10c7db08f275a4e5cec7f)
      #1 0x5b7f4cfad0  (/system/lib64/platformsdk/libace_napi.z.so+0x4fad0) (BuildId: 69af531e347ee63c838c4f14d23380da)
      #2 0x7fae6ee8b8  (/system/lib64/module/arkcompiler/stub.an+0xe948b8)
      #3 0x7fadcdfdc0  (/system/lib64/module/arkcompiler/stub.an+0x485dc0)
  
  SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior D:/dfx_test/entry/src/main/cpp/common/xsan/ubsanTest.cpp:17:13 in 
  ==com.example.dfx_test==24901==Process memory map follows:
  ```
2. Obtain the .so file with symbols and use the llvm-addr2line tool to parse the stack to obtain the symbol of call stack #0. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The following figure shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/K6g7bKx6TMOEEBxvMWp1Xw/en-us_image_0000002823965075.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=77EA1CF22C39F467365AC5E6DAAD1BF9BB293FEFDD7C80999A23FACA6DC99766)
  The code in line 17 of **ubsanTest.cpp** triggers an exception. According to the code, the exception is triggered when **sum/=i** is executed. The abnormal code is parsed line by line as follows:
  1. Line 16: In the loop condition, the initial value of variable i is set to 0.
  2. Line 17: The divisor variable is 0, causing a division by zero operation.

**Conclusion and summary**

The validity of the divisor is not checked before the division operation, and the divisor is not ensured to be non-zero. As a result, an invalid operation is triggered.

**Handling suggestion**

Add divisor verification before the division operation, and perform boundary check on the input parameters and calculation results that may be 0 to avoid division by zero.

---
title: "Tiling Implementation on the Host"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-tiling-implementation-on-the-host
fileName: cannkit-tiling-implementation-on-the-host
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C Operator Implementation > Ascend C Operator Project Development > Implementating an Ascend C Operator Project"
updated: "2026-12-02 11:46:52"
---
# Tiling Implementation on the Host

Tiling implementation on the host has been described in the [Operator Implementation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-operator-implementation-overview) section. This section focuses on the programming mode and API usage when the DDK framework is accessed.

In most cases, the local memory cannot completely store the operator input and output. Therefore, you need to move some inputs for computation multiple times until the complete final result is obtained. This process of data tiling and block computation is called tiling. Tiling implementation is a compute program that determines parameters related to the data tiling algorithm (such as the block size to be moved each time and the total number of cycles) based on information such as the shape of an operator.

After tiling is implemented, the obtained parameters related to the tiling algorithm are passed to the kernel to guide parallel data tiling. The AI Core is not good at scalar computation in the tiling implementation. Therefore, the AI Core is executed on the host CPU independently.

**Figure 1** Input and output of tiling implementation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/33WiSL4vSsCZUJqIS038Wg/en-us_image_0000002800110720.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=07192B02D77BFBADA02BEEC18A024B832F3FC400993D35BE8EAEFC040FB5FAD3)

As shown in the preceding figure, tiling implementation is a process of determining parameters related to the tiling algorithm based on information such as the operator shape. The information such as the operator shape can be considered as the input of tiling implementation, and the parameters related to the tiling algorithm can be considered as the output of tiling implementation. The input and output are carried by the parameters (TilingContext context* structure) of the tiling function. You can obtain the input of tiling implementation: input, output, and attribute information of the operator from the context structure. After tiling, you can obtain the output of the tiling implementation: TilingData structure (parameters related to the tiling algorithm), **BlockDim** variable, TilingKey that is used to select different kernel implementation branches, and operator workspace, and then set the output to the context structure.

#### Basic Concepts

The concepts of **TilingData**, **BlockDim**, **TilingKey**, and workspace are described as follows:

#### TilingData

Parameter related to the tiling algorithm, such as the block size passed each time and the total number of cycles. This parameter is stored in a structure and designed by developers.

The **TilingData** structure can be defined in a single structure or nested structures.

- Single-structure definition method, which is defined in tile mode.
  ```
  namespace optiling {
   BEGIN_TILING_DATA_DEF(MyAddTilingData) // Declare the name of the tiling structure.
     TILING_DATA_FIELD_DEF(uint32_t, field1); // Types and names of structure members.
     TILING_DATA_FIELD_DEF(uint32_t, field2);
     TILING_DATA_FIELD_DEF(uint32_t, field3);
   END_TILING_DATA_DEF;
     
   REGISTER_TILING_DATA_CLASS(MyAdd, MyAddTilingData) // Register the tiling structure with the operator.
   }
  ```
- Structure nesting is supported.
  ```
  namespace optiling {
   TILING_DATA_FIELD_DEF_STRUCT(MyStruct1) // Declare the name of structure 1.
     TILING_DATA_FIELD_DEF(uint32_t, field1); // Types and names of structure members.
     TILING_DATA_FIELD_DEF(uint32_t, field2); // Types and names of structure members.
   END_TILING_DATA_DEF;
   REGISTER_TILING_DATA_CLASS(MyStruct1Op, MyStruct1) // Register the structure with <op_type>Op.
    
   TILING_DATA_FIELD_DEF_STRUCT(MyStruct2) // Declare the name of structure 2.
     TILING_DATA_FIELD_DEF(uint32_t, field3); // Types and names of structure members.
     TILING_DATA_FIELD_DEF(uint32_t, field4); // Types and names of structure members.
   END_TILING_DATA_DEF;
   REGISTER_TILING_DATA_CLASS(MyStruct2Op, MyStruct2) // Register the structure with <op_type>Op.
    
   BEGIN_TILING_DATA_DEF(MyAddTilingData) // Declare the name of the tiling structure.
     TILING_DATA_FIELD_DEF_STRUCT(MyStruct1, st1); // Reference structure of the structure member.
     TILING_DATA_FIELD_DEF_STRUCT(MyStruct2, st2); // Reference structure of the structure member.
   END_TILING_DATA_DEF;
   REGISTER_TILING_DATA_CLASS(MyAdd, MyAddTilingData) // Register the tiling structure with the operator.
   }
  ```
  The method of assigning values to tiling structure members in the tiling implementation function is as follows:
  ```
  MyAddTilingData myTiling;
  myTiling.st1.set_field1(1);
  myTiling.st1.set_field2(2);
  myTiling.st2.set_field3(3);
  myTiling.st2.set_field4(4);
  ```

#### BlockDim

Specifies the number of cores on which a kernel function will be executed. For example, if 8 MB data needs to be computed and 1 MB data needs to be computed on each core, **BlockDim** is set to 8. However, to make full use of hardware resources, **BlockDim** is generally set to the number of cores of the hardware platform, and data is split based on the number of cores.

BlockDim is a logical core concept, and its value range is [1, 65535]. To fully utilize hardware resources, set this parameter to the number of physical cores or a multiple of the number of physical cores. For the coupled architecture and decoupled architecture, the meanings and setting rules of BlockDim at runtime are different. The specifics are as follows:

- Coupled architecture: Because the vector and cube units are integrated, BlockDim is used to initiate multiple AI Core instances, without distinguishing between vectors and cubes. The number of AI Cores can be obtained by calling [GetCoreNumAic](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) or [GetCoreNumAiv](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md).
- Decoupled architecture
  - For operators that solely involve vector computations, BlockDim is used to set the number of vector (AIV) instances to be initialized. For example, if an AI processor has 40 vector cores, you are advised to set BlockDim to 40.
  - For operators that solely involve cube computations, BlockDim is used to set the number of cube (AIC) instances to be initialized. For example, if an AI processor has 20 cube cores, you are advised to set BlockDim to 20.
  - Operators for Vector/Cube fusion computing are started by groups of AIVs and AICs. **BlockDim** is used to set the number of groups to be started. For example, if an AI Processor has 40 Vector cores and 20 Cube cores, a group consists of two Vector cores and one Cube core. Set the number of groups to **20**. In this case, 20 groups are started, including 40 Vector cores and 20 Cube cores.
    In this scenario, the value of **BlockDim** (logical cores) cannot exceed the number of physical cores (a physical core contains two Vector cores and one Cube core).
  - The number of AIC and AIV cores can be obtained through the [GetCoreNumAic](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) and [GetCoreNumAiv](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) APIs, respectively.
  - For Kirin 9020, Kirin 9030, and Kirin X90, **BlockDim** can be set to **1** only.

#### (Optional) TilingKey

TilingKey is a method used within an operator to distinguish different implementations by tiling the kernel code. This method helps optimize the performance of a single kernel call and reduces unnecessary instruction cache (iCache) misses and scalar processing time, similar to the template mechanism in C++. Different kernel implementation branches can be identified by the tiling key. After the tiling key is set on the host, the corresponding branch can be selected. For example, an operator has different algorithm logics in different shapes. The kernel can use the tiling key to select a specific algorithm logic. However, the tiling algorithms on the host can be different, so the host and kernel can use the same tiling key for association.

Assume that the following kernel code exists:

```
if (condition) {
   ProcessA();
 } else {
   ProcessB();
 }
```

If ProcessA and ProcessB are large functions, the preceding code will be larger after compilation. However, only one selection is chosen each time the kernel runs. The condition judgment and jump are as large as 16 KB to 32 KB, which varies with chips. Then, iCache miss occurs. You can use TilingKey to set different TilingKey 1 and TilingKey 2 for the processing functions of the two kernels.

```
if (TILING_KEY_IS(1)) {
   ProcessA();
 } else if (TILING_KEY_IS(2)) {
   ProcessB();
 }
```

In this way, the device kernel automatically identifies two TilingKeys during compilation, compiles two kernel entrypoint functions, and folds constants for condition judgment. In addition, this function needs to work with the host tiling function to set TilingKey to **1** for the scenario where ProcessA is used and set TilingKey to **2** for the scenario where ProcessB is used.

```
static ge::graphStatus TilingFunc(gert::TilingContext* context)
 {
     Perform related operations.
     if (condition) {
         context->SetTilingKey(1);
     } else {
         context->SetTilingKey(2);
     }
     return ge::GRAPH_SUCCESS;
 }
```

#### (Optional) WorkspaceSize

A workspace is a memory block in global memory on the device. You can set the workspace size in the Tiling function. The framework allocates the global memory of the corresponding size on the device for the workspace. The workspace memory can be used when the operator is implemented on the kernel.

The workspace memory consists of two parts: workspace memory required by Ascend C APIs and workspace memory used by operator implementation (on-demand).

- Workspace memory needs to be reserved for Ascend C APIs.
  During API compute, some workspace memory is required as the cache. Therefore, an operator Tiling function needs to reserve workspace memory for the API. The reserved memory size can be obtained by calling [GetLibApiWorkSpaceSize](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md).
- Workspace memory used for operator implementation (on-demand)
  The memory needs to be allocated only when extra device memory is required for data exchange or caching in the operator. The memory is allocated based on the space computed by the operator.

The overall workspace memory is the sum of the preceding two parts. To set the workspace memory in the tiling function, perform the following steps:

```
auto workspaceSizes = context->GetWorkspaceSizes(1); // Use only one workspace.
workspaceSizes[0] = sysWorkspaceSize + usrWorkspaceSize;
```

#### Basic Process of Tiling

The following figure shows the development process of tiling.

**Figure 2** Tiling development process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/S0K_7bamSHGqaz3moIin7A/en-us_image_0000002828550613.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6DDAEA8CB1CD7D8DCE996FE5AB6C2C212B7F23D69612DBC3FA63E59DBB8992D)

The following uses a simple Add operator as an example to describe the implementation process of tiling. In this sample, the shape size of the data to be processed can be evenly allocated to each core and aligned to the size of a data block (32 bytes).

Compile the header file for defining the TilingData structure of the operator. The file is named operator name_tiling.h and stored in the **op_host** directory of the operator project. The example code is as follows:

```
#ifndef ADD_CUSTOM_TILING_H
#define ADD_CUSTOM_TILING_H
#include "register/tilingdata_base.h"
 
namespace optiling {
BEGIN_TILING_DATA_DEF(TilingData)  // Register a tiling class and use the tiling name as the input parameter.
  TILING_DATA_FIELD_DEF(uint32_t, totalLength); // Add the tiling field to compute the total data volume.
  TILING_DATA_FIELD_DEF(uint32_t, tileNum); // Add the tiling field that specifies the total number of data blocks to be computed on each core.
END_TILING_DATA_DEF;
// Register the operator TilingData class with the corresponding AddCustom operator.
REGISTER_TILING_DATA_CLASS(AddCustom, TilingData)
}
#endif // ADD_CUSTOM_TILING_H
```

The procedure is as follows:

1. Compile the code framework, add the judgment condition of **#ifndef...** to prevent repeated inclusion of header files, and include the **register/tilingdata_base.h** header file. Multiple macros for TilingData registration are defined in **tilingdata_base.h**. The sample code is as follows:
  ```
  #ifndef ADD_CUSTOM_TILING_H
  #define ADD_CUSTOM_TILING_H
  #include "register/tilingdata_base.h"
   
  namespace optiling {
  // Tiling structure definition and registration code
  // ...
  }
  #endif // ADD_CUSTOM_TILING_H
  ```
2. Design TilingData parameters, which are essentially related to parallel data tiling. In this example, the operator uses two tiling parameters: **totalLength** and **tileNum**. **totalLength** indicates the amount of data to be computed, and **tileNum** indicates the total number of computed data blocks on each core. For example, after **totalLength** is transferred to the kernel, the compute amount of each core can be obtained by dividing **totalLength** by the number of cores involved in the compute. In this way, multi-core data is tiled.
3. Define the TilingData structure. Define a TilingData class by calling **BEGIN_TILING_DATA_DEF**, add the **totalLength** and **tileNum** fields by calling **TILING_DATA_FIELD_DEF**, and end the TilingData definition by calling **END_TILING_DATA_DEF**. For details about related APIs, see [TilingData Structure Definition](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md).
  ```
  BEGIN_TILING_DATA_DEF(TilingData)  // Register a tiling class and use the tiling name as the input parameter.
    TILING_DATA_FIELD_DEF(uint32_t, totalLength); // Add the tiling field to compute the total data volume.
    TILING_DATA_FIELD_DEF(uint32_t, tileNum); // Add the tiling field that specifies the total number of data blocks to be computed on each core.
  END_TILING_DATA_DEF;
  ```
4. Register the TilingData structure, call **REGISTER_TILING_DATA_CLASS** to register the TilingData class, and associate the TilingData class with the custom operator. The first parameter of **REGISTER_TILING_DATA_CLASS** is **op_type** (operator type). In this example, AddCustom is transferred, and the second parameter is the class name of TilingData. For details about the **REGISTER_TILING_DATA_CLASS** API, see [Registering the TilingData Structure](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md).
  ```
  // Register the operator TilingData class with the corresponding AddCustom operator.
  REGISTER_TILING_DATA_CLASS(AddCustom, TilingData)
  ```

Implement the tiling function in the .cpp file of the operator host. The file is named **Operator name.cpp** and stored in the **op_host** directory of the operator project. The example code is as follows:

```
namespace optiling {
const uint32_t BLOCK_DIM = 1;
const uint32_t TILE_NUM = 8;
static ge::graphStatus TilingFunc(gert::TilingContext *context)
{
    TilingData tiling;
    uint32_t totalLength = context->GetInputShape(0)->GetOriginShape().GetShapeSize();
    context->SetBlockDim(BLOCK_DIM);
    tiling.set_totalLength(totalLength);
    tiling.set_tileNum(TILE_NUM);
    tiling.SaveToBuffer(context->GetRawTilingData()->GetData(), context->GetRawTilingData()->GetCapacity());
    context->GetRawTilingData()->SetDataSize(tiling.GetDataSize());
    size_t *currentWorkspace = context->GetWorkspaceSizes(1);
    currentWorkspace[0] = 0;
    return ge::GRAPH_SUCCESS;
}
} // namespace optiling
```

The procedure is as follows:

1. Obtain TilingContext, that is, the input parameter gert::TilingContext context* of the tiling function.
2. Set TilingData. In the preceding step 3, the TilingData class is defined. In this case, you can use the TilingData class to define a specific instance and call the **set_+field_name** API of the TilingData class to set the field value of the TilingData class, the **SaveToBuffer** API of the TilingData class is called to serialize and save TilingData.
  1. Obtain the input and output shape information based on the context. In this example, the GetInputShape API of TilingContext is used to obtain the input shape size.
    ```
    // Obtain the input shape information.
    uint32_t totalLength = context->GetInputShape(0)->GetOriginShape().GetShapeSize();
    ```
  2. Set TilingData. Call the set_*{field_name}* method to set the field value of TilingData.
    ```
    // Use TilingData to define a specific instance.
    TilingData tiling;
    // Set TilingData.
    tiling.set_totalLength(totalLength);
    tiling.set_tileNum(TILE_NUM);
    ```
  3. Call SaveToBuffer of the TilingData class to complete serialization and save the serialization to TilingContext. The first parameter of SaveToBuffer is the start address of the storage buffer, and the second parameter is the length of the buffer. Call GetRawTilingData to obtain the address of the untyped TilingData, and then call GetData to obtain the data pointer as the start address of the buffer. Call GetRawTilingData to obtain the address of the untyped TilingData, and then call GetCapacity to obtain the length of the TilingData as the buffer length. After the SaveToBuffer operation is complete, you need to set the length of TilingData by calling SetDataSize. The length can be obtained by calling the GetDataSize API of the TilingData class.
    ```
    // Serialize and save the file.
    tiling.SaveToBuffer(context->GetRawTilingData()->GetData(), context->GetRawTilingData()->GetCapacity());
    context->GetRawTilingData()->SetDataSize(tiling.GetDataSize());
    ```
3. Set **BlockDim** by calling the [SetBlockDim](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) API.
  ```
  context->SetBlockDim(BLOCK_DIM);
  ```
4. (Optional) Set **TilingKey** by calling [SetTilingKey](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md).
  ```
  context->SetTilingKey(1);
  ```
5. (Optional) Obtain the workspace size pointer by calling [GetWorkspaceSizes](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) and set the size. The following is only an example, where the size of workspace is set to **0**:
  ```
  size_t *currentWorkspace = context->GetWorkspaceSizes(1);
  currentWorkspace[0] = 0;
  ```

#### More Examples of Tiling Parameter Design - Passing Attribute Information Through TilingData

If an operator contains attribute information, the attribute information can be passed to the kernel through TilingData to participate in the compute of the operator kernel function in the kernel. The ReduceMaxCustom operator is used as an example. This operator is used to return the maximum value of the input data by dim and return the index. The ReduceMaxCustom operator has two attributes: **reduceDim** and **isKeepDim**. **reduceDim** indicates the dimension based on which the reduce operation is performed. **isKeepDim** indicates whether to keep the output dimension the same as the input dimension. In this sample, the reduce operation can be performed only on the last dimension, and the input data type is half.

1. The definition of **TilingData** for the **ReduceMaxCustom** operator is as follows: Here, we focus on **reduceAxisLen**. The **reduceAxisLen** parameter indicates the length of the **reduceDim** axis, that is, the length of the last dimension. This parameter will be passed to the kernel through TilingData for computation.
  ```
  #ifndef REDUCE_MAX_CUSTOM_TILING_H
  #define REDUCE_MAX_CUSTOM_TILING_H
  #include "register/tilingdata_base.h"
  namespace optiling {
  BEGIN_TILING_DATA_DEF(ReduceMaxTilingData)
    TILING_DATA_FIELD_DEF(uint32_t, reduceAxisLen); // Add the tiling field to specify the length of the reduceDim axis.
    // Definitions of other TilingData parameters.
    // ...
  END_TILING_DATA_DEF;
  // Register the operator TilingData class with the corresponding ReduceMaxCustom operator.
  REGISTER_TILING_DATA_CLASS(ReduceMaxCustom, ReduceMaxTilingData)
  }
  #endif // REDUCE_MAX_CUSTOM_TILING_H
  ```
2. Tiling of the ReduceMaxCustom operator is implemented as follows: The process of transferring attribute information through TilingData is as follows: Obtain the **reduceDim** attribute value from **attr** through TilingContext, obtain the **reduceDim** axis length based on the **reduceDim** attribute value, and set the length to TilingData.
  ```
  namespace optiling {
  static ge::graphStatus TilingFunc(gert::TilingContext *context)
  {
      ReduceMaxTilingData tiling;
      // Obtain the reduceDim attribute value from attr. Because reduceDim is the first attribute, the index value passed by GetAttrPointer is the length of the reduceDim axis.
      const gert::StorageShape *xShapePtr = context->GetInputShape(0);
      const gert::Shape &xShape = xShapePtr->GetStorageShape();
      const uint32_t reduceAxisLen = xShape.GetDim(*reduceDim);
      // Compute the values of member variables except **reduceAxisLen** in TilingData.
      // ...
      // Set reduceAxisLen to the tiling structure and transfer it to the kernel function.
      tiling.set_reduceAxisLen(reduceAxisLen);
      // Set the values of member variables except reduceAxisLen in TilingData.
      // ...
      // Serialize and save TilingData.
      tiling.SaveToBuffer(context->GetRawTilingData()->GetData(), context->GetRawTilingData()->GetCapacity());
      context->GetRawTilingData()->SetDataSize(tiling.GetDataSize());
      // ...
      return ge::GRAPH_SUCCESS;
  }
  }  // namespace optiling
  ```

#### More Examples of Tiling Parameter Design - Matching Tiling When Using High-Level APIs

1. Define the tiling structure.
  ```
  namespace optiling {
  BEGIN_TILING_DATA_DEF(MyAddTilingData) // Declare the name of the tiling structure.
    TILING_DATA_FIELD_DEF_STRUCT(TCubeTiling, cubeTilingData); // Reference to the tiling structure of the high-level API.
    TILING_DATA_FIELD_DEF(uint32_t, field); // Reference structure of the structure member.
  END_TILING_DATA_DEF;
  REGISTER_TILING_DATA_CLASS(MyAdd, MyAddTilingData) // Register the tiling structure with the operator.
  }
  ```
2. Use the tiling function of the high-level API to initialize the tiling structure.
  ```
  static ge::graphStatus TilingFunc(gert::TilingContext* context) {
       int32_t M = 1024;
       int32_t N = 640;
       int32_t K = 256;
       int32_t baseM = 128;
       int32_t baseN = 128;
       auto ascendcPlatform = platform_ascendc::PlatformAscendC(context->GetPlatformInfo());
       MultiCoreMatmulTiling cubeTiling(ascendcPlatform);
       cubeTiling.SetDim(2);
       cubeTiling.SetAType(TPosition::GM, CubeFormat::ND, matmul_tiling::DataType::DT_FLOAT16);
       cubeTiling.SetBType(TPosition::GM, CubeFormat::ND, matmul_tiling::DataType::DT_FLOAT16);
       cubeTiling.SetCType(TPosition::LCM, CubeFormat::ND, matmul_tiling::DataType::DT_FLOAT);
       cubeTiling.SetBiasType(TPosition::GM, CubeFormat::ND, matmul_tiling::DataType::DT_FLOAT);
       cubeTiling.SetShape(M, N, K);
       cubeTiling.SetOrgShape(M, N, K);
       cubeTiling.SetFixSplit(baseM, baseN, -1);
       cubeTiling.SetBias(true);
       cubeTiling.SetBufferSpace(-1, -1, -1);
       MyAddTilingData tiling;
       if (cubeTiling.GetTiling(tiling.cubeTilingData) == -1){
           return ge::GRAPH_FAILED;
       }
       Perform related operations.
   }
  ```

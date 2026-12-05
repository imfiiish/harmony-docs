---
title: "Kernel Function"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-kernel-function
fileName: cannkit-kernel-function
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Programming Model"
updated: "2026-12-02 11:46:49"
---
# Kernel Function

A kernel function is a C/C++ function that is executed in parallel on a device. It is called by the host code and instantiated into multiple parallel copies when called. These copies are then scheduled to run on multiple AI Cores (each AI Core is abstracted as a block). These blocks leverage the computing power of AI Cores to collaboratively compute an operator.

Kirin 9050, Kirin 9020, Kirin 9030, and Kirin X90 series processors do not support kernel function calls using <<<>>>.

#### Kernel Function Definition

```
extern "C" __global__ __aicore__ void add_custom(__gm__ uint8_t* x, __gm__ uint8_t* y, __gm__ uint8_t* z)
```

The preceding is an example of kernel function declaration. Comply with the following rules when writing kernel functions:

- **Using function type qualifiers**
  In addition to defining kernel functions in C/C++ function declaration mode, you need to add additional function type qualifiers, including **global** and **aicore**, to kernel functions.
  Use the **global** function type qualifier to identify a kernel function that can be called by <<<>>>. Use the **aicore** function type qualifier to identify a kernel function that is executed on the AI Core of the device: __global__ __aicore__ void kernel_name(argument list).
  Functions used in programming can be classified into three types: kernel functions (executed on the device), host functions, and device functions (except kernel functions). The following figure shows the calling relationship between the three types of functions.
  - Host functions can call host functions of the same type, similar to function calling in general C/C++ programming. Kernel functions can also be called by <<<>>>.
  - Device functions (except kernel functions) can call device functions of the same type.
  - Kernel functions can call device functions (except kernel functions).
  **Figure 1** Calling relationships between kernel functions (executed on the device), host functions, and device functions (except kernel functions)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/oVLN3V1IT1Oj4-_k5zOMJQ/en-us_image_0000002800270638.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0F7778CC670F3088FD10B4C33EA446A1892218E8D4FD766D7414F78B12A639C)
- **Using variable type qualifiers**
  The variable type qualifier **gm** needs to be added to the pointer input parameter variable, indicating that the pointer variable points to a memory address in the global memory.
- **Other rules or suggestions**
  - Rule 1: The kernel function must have the void return type.
  - Rule 2: The input parameter must be a pointer or C/C++ built-in data type (primitive data types), for example, **half* s0**, **float* s1**, and **int32_t c**.
  - Suggestion: To unify the expression, you are advised to use the **GM_ADDR** macro to modify the input parameter. The definition of the **GM_ADDR** macro is as follows:
    ```
    #define GM_ADDR __gm__ uint8_t*
    ```
    An example of using **GM_ADDR** to modify the input parameter is as follows:
    ```
    extern "C" __global__ __aicore__ void add_custom(GM_ADDR x, GM_ADDR y, GM_ADDR z)
    ```
    The pointer of the **uint8_t** type is used as an example. In subsequent use, the pointer needs to be converted into the actual pointer type.

#### Kernel Function Call

The call statement of the kernel function is an extension of the C/C++ function call statement. This section describes only the basic calling method. During actual operator development, you can call operators using this method or by connecting to the Ascend C framework. For details, see [Project-based Operator Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overview-of-engineering-operator).

The common function calling mode is as follows:

```
function_name(argument list);
```

The kernel function uses the kernel launch symbol **<<<...>>>** to specify the execution configuration of the kernel function.

```
kernel_name<<<blockDim, l2ctrl, stream>>>(argument list);
```

The kernel launch symbol can be called only when performing compilation on the NPU. It cannot be identified by compilation on the CPU.

The execution configuration is determined by the following **blockDim**, **l2ctrl**, and **stream** parameters:

#### blockDim

Specifies the number of cores on which a kernel function will be executed. Each core that executes a kernel function is assigned a logical ID, which is **block_idx**. You can call [GetBlockIdx](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/tool_interface/system_resources_and_variables/GetBlockIdx.md) to obtain **block_idx** when implementing a kernel function.

**blockDim** is a concept about logical cores, and its value range is [1, 65535]. To fully utilize hardware resources, set this parameter to the number of physical cores or a multiple of the number of physical cores.

#### l2ctrl

Reserved parameter and can be ignored. This parameter is fixed at **nullptr**.

#### stream

**aclrtStream** type. Streams preserve the order of some asynchronous operations being executed on the device.

#### Calling Example

The following kernel function **add_custom** is used to add two vectors. The following is a calling sample:

```
// If blockDim is set to 8, the add_custom kernel function is called on eight cores. Each core independently executes the kernel function in parallel. The argument lists of the kernel function are x, y, and z.
add_custom<<<8, nullptr, stream>>>(x, y, z);
```

The kernel function is called asynchronously. After the kernel function is called, the control right is returned to the host immediately. You can call the **aclrtSynchronizeStream** function to force the host program to wait until all kernel functions are executed.

```
aclError aclrtSynchronizeStream(aclrtStream stream);
```

#### Kernel Function Sample

The following provides sample code snippets for implementing kernel functions. For details about the complete sample, see [Vector Programming](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-vector-programming).

```
// Implement the kernel function.
extern "C" __global__ __aicore__ void add_custom(GM_ADDR x, GM_ADDR y, GM_ADDR z)
{
    // Initialize the operator class. The operator class provides methods such as operator initialization and core processing.
    KernelAdd op;
    // Initialization function, which is used to obtain the input and output addresses to be processed by the kernel function and initialize the memory.
    op.Init(x, y, z);
    // Core processing function, which is used to complete core logic such as data movement and computation of operators.
    op.Process();
}
```

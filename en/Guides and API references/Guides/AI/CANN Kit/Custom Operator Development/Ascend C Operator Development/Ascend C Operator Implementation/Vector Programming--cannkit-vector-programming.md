---
title: "Vector Programming"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-vector-programming
fileName: cannkit-vector-programming
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C Operator Implementation"
updated: "2026-12-02 11:46:45"
---
# Vector Programming

#### Overview of the Operator Implementation Process

Figure 1 shows the process of implementing a vector operator based on Ascend C.

**Figure 1** Implementation process of vector operators

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/NDEaCu02RHiwjZNdkoKudg/en-us_image_0000002800270648.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=67FCC8EEA0235ABBC97A77FCF0760EAC86F1EA6552263517AD8CFC70088F4661)

- Analyze the operator: Analyze the mathematical expression, input, output, and compute logic implementation of the operator, and specify the Ascend C APIs to be called.
- Define the kernel function: Define the entrypoint function of the Ascend C operator.
- Implement the operator class according to the vector programming paradigm: Complete the internal implementation of the kernel function.

The following uses the ElemWise(Add) operator as an example to describe the steps in detail. For details about the complete code of the operator described in this sample, see [add_custom.cpp](https://gitcode.com/HarmonyOS_Samples/cannkit_samplecode_add_custom_cpp/blob/master/FrameworkLaunch/AddCustom/op_kernel/add_custom.cpp).

#### Operator Analysis

Before developing the operator code, analyze the mathematical expression, input, output, and compute logic implementation of the operator, and specify the Ascend C APIs to be called.

1. Specify the mathematical expression and compute logic of the operator.
  The Add operator is used as an example.
  ```
  z = x + y
  ```
  Computation logic: The operation elements of the [vector computation](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/memory_vector_compute/Vector_logical_arch/vector_logic_architecture.md) APIs provided by Ascend C are all LocalTensors. The input data needs to be moved to the on-chip storage, and then the computation API is called to add the two input parameters to obtain the final result. Then, the final result is moved to the external storage. The following figure shows the computation logic of the Ascend C Add operator.
  **Figure 2** Operator computation logic
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/bDY2A20QT5ex3iViExyvTA/en-us_image_0000002800110712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DB94C3A2996D8F52E542DA34AEAF4BA12A2E3FA56B5B6D9C4CC6573260CCF22)
2. Specify the input and output.
  - The Add operator has two inputs, x and y, and outputs the result z.
  - The supported input data type is half (float16), and so is the output data type.
  - The operator supported input shape is (8, 2048), and so is the output shape.
  - The supported operator input format is ND.
3. Define the kernel function name and parameters.
  - You can customize the kernel function name. In this sample, the kernel function is named add_custom.
  - Based on the analysis of the operator input and output, the kernel function has three parameters: x, y, and z. x and y indicate the memory address of the input in the global memory, and z indicates the memory address of the output in the global memory.
4. Specify the APIs required for operator implementation.
  - Move data between the local memory and global memory. For details about the data movement API, see the Ascend C API reference. Call DataCopy to move data.
  - This example involves only the addition operation of vector computation. According to the Vector Computation API description in the Ascend C API Reference, the binocular instruction Add API can be used to implement x + y.
  - The tensor data structure used in computation is managed using queues, and APIs such as EnQue and DeQue are used.
  Based on the preceding analysis, the design specifications of the Ascend C Add operator are as follows.
  - Operator type (OpType): Add
  - Operator inputs and output:
    - name: x (input), y (input), and z (output)
    - shape: (8, 2048)
    - data type: half
    - format: ND
  - Kernel function name: add_custom
  - Main APIs: DataCopy: data movement API; Add: vector binary instruction API; EnQue and DeQue: queue management APIs.
  - Operator implementation file: add_custom.cpp

#### Kernel Function Definition

Define kernel functions based on the rules described in [Kernel Function Definition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-kernel-function#kernel-function-definition).

1. Function prototype definition
  In this sample, the function name is **add_custom** (the kernel function name can be customized). Based on the analysis of the operator input and output in [Operator Analysis](#operator-analysis), there are three parameters **x**, **y**, and **z**, where **x** and **y** indicate the input memory and **z** indicates the output memory. According to the kernel function rules described in [Kernel Function Definition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-kernel-function#kernel-function-definition), the function prototype is defined as follows: The **global** function type qualifier is used to identify a kernel function. The **aicore** function type qualifier is used to identify that the kernel function is executed on the AI Core on the device. For convenience, the **GM_ADDR** macro is used to modify the input parameters. For details about the definition of the **GM_ADDR** macro, see [Kernel Function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-kernel-function).
  ```
  extern "C" __global__ __aicore__ void add_custom(GM_ADDR x, GM_ADDR y, GM_ADDR z)
  {
  }
  ```
2. Call the **Init** and **Process** functions of the operator class.
  The **Init** function of the operator class completes memory initialization, and the **Process** function completes the core logic of operator implementation. For details, see [Operator Class Implementation](#operator-class-implementation).
  ```
  extern "C" __global__ __aicore__ void add_custom(GM_ADDR x, GM_ADDR y, GM_ADDR z)
  {
      KernelAdd op;
      op.Init(x, y, z);
      op.Process();
  }
  ```

#### Operator Class Implementation

The kernel function calls the **Init** and **Process** functions of the operator class. This section describes how to implement the operator class based on the programming paradigm.

The following describes how to design the **Add** operator based on the vector programming paradigm. For details about the vector programming paradigm, see [Vector Programming Paradigm](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-programming-paradigm#vector-programming-paradigm). For details about the implementation process of the Add operator, see Figure 3.

- The implementation process of the Add operator consists of three basic tasks: CopyIn, Compute, and CopyOut. The CopyIn task transfers the input tensors **xGm** and **yGm** from the global memory to the local memory and stores them in **xLocal** and **yLocal**, respectively. The Compute task performs the addition operation on **xLocal** and **yLocal**, and stores the computation result in **zLocal**. The CopyOut task transfers the output data from **zLocal** to the output tensor **zGm** in the global memory.
- CopyIn and Compute tasks communicate and synchronize with each other through the VECIN queues **inQueueX** and **inQueueY**. Compute and CopyOut tasks communicate and synchronize with each other through the VECOUT queue **outQueueZ**.
- The memory used for interaction between tasks and the memory used by temporary variables are managed by the pipe memory management object.

**Figure 3** Implementation process of the Add operator

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/KqHj4o1mStauaxAF8Dm4ng/en-us_image_0000002828550605.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B47706FD67BD626A97B723E1946915220DF094AD556B61CBEE0AEF03B2F6B9D)

The workflow is mainly implemented by the operator class, including the initialization function **Init** and core processing function **Process**. The **Process** function calls the three basic tasks. Some private members used in operator implementation are also included, such as the GlobalTensor and VECIN and VECOUT queues. Members of the **KernelAdd** operator class are as follows:

```
class KernelAdd {
public:
    __aicore__ inline KernelAdd() {}
    // Initialization function, which is used to initialize the memory.
    __aicore__ inline void Init(GM_ADDR x, GM_ADDR y, GM_ADDR z){}
    // Core processing function, which implements the operator logic and calls the private member functions CopyIn, Compute, and CopyOut to complete the three-stage pipelined execution of the vector operator.
    __aicore__ inline void Process(){}
  
private:
    // CopyIn function, which is called by the Process function to complete the processing in the CopyIn stage.
    __aicore__ inline void CopyIn(int32_t progress){}
    // Compute function, which is called by the Process function to complete the processing in the Compute stage.
    __aicore__ inline void Compute(int32_t progress){}
    // CopyOut function, which is called by the Process function to complete the processing in the CopyOut stage.
    __aicore__ inline void CopyOut(int32_t progress){}
 
private:
    AscendC::TPipe pipe; // TPipe object
    AscendC::TQue<AscendC::QuePosition::VECIN, 1> inQueueX, inQueueY; // input data queue management object, with the queue position VECIN.
    AscendC::TQue<AscendC::QuePosition::VECOUT, 1> outQueueZ; // output data queue management object, with the queue position VECOUT.
    AscendC::GlobalTensor<half> xGm; // input and output global memory address management object. xGm and yGm are input, and zGm is output.
    AscendC::GlobalTensor<half> yGm;
    AscendC::GlobalTensor<half> zGm;
};
```

The initialization function performs the following operations:

- Sets the global memory address of the input and output Global Tensors.
  In this sample, multi-core parallel computation is used. Data is tiled and allocated to multiple cores for processing. An Ascend C kernel function is a processing function on a core. Only part of the data is processed. You need to obtain the memory offset address of the input and output to be processed by the kernel function in the global memory from the initialization function and set the offset address in the GlobalTensor.
  For example, to obtain the memory offset address of input **x** in the global memory, run the following command:
  ```
  xGm.SetGlobalBuffer((__gm__ half*)x + BLOCK_LENGTH * GetBlockIdx(), BLOCK_LENGTH);
  ```
  The allocation scheme in this sample is as follows: The total data length **TOTAL_LENGTH** is 8 x 2048. The Kirin 9020, Kirin 9030, and Kirin X90 series processors support only one core (the Kirin 9050 series processors support four cores). One core is actually used. The size (**BLOCK_LENGTH**) of data processed by each core is 16384 bytes (TOTAL_LENGTH/USE_CORE_NUM). **x + BLOCK_LENGTH * GetBlockIdx()** is the memory offset address of x in the global memory in the single-core processing program. After obtaining the offset address, use the [GlobalTensor](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/data_structures/GlobalTensor/globaltensor_introduction.md) class API to set the start address and length of the global memory on the core. For details, see Figure 4.
  **Figure 4** Multi-core parallel processing
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/hbkYSkLrSIWozrOCaFyXew/en-us_image_0000002828670537.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F569A7D85EAFF0666F61A9092F1CE2BEF7CAD355CF16245A62A099381C4E99D)
- Allocate memory for the input and output queues through Pipe.
  For example, allocating memory for the queue of input **x** can be implemented by using the following code snippet:
  ```
  pipe.InitBuffer(inQueueX, BUFFER_NUM, TILE_LENGTH * sizeof(half))
  ```
  For data processed on a single core, data tiling is applicable. In this sample, data is tiled into eight blocks. This number of blocks is for reference only, which does not mean the optimal performance. Each data block can be tiled into two sub-blocks. That is, to enable double buffer for parallel processing between pipelines.
  In this way, the data (2048 elements) on a single core is partitioned into 16 tiles, each with **TILE_LENGTH** = 128. The preceding code indicates that the pipe allocates two memory blocks whose size is **TILE_LENGTH x sizeof(half)** bytes to **inQueueX**. Each memory block can contain TILE_LENGTH (128) half-type data. Figure 5 shows the data tiling.
  **Figure 5** Single-core data tiling
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/sL94fGYyQjWZmW5Qdb5A_A/en-us_image_0000002800270650.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=171AA9EE6214A061A1FCB8FE121F459A064ACEEB2C04DC7F18AA021E1E172E7E)

Kirin 9020, Kirin 9030, and Kirin X90 series processors support only one core (Kirin 9050 series processors support four cores). The initialization function code is as follows:

```
constexpr int32_t TOTAL_LENGTH = 8 * 2048; // Total data length.
constexpr int32_t USE_CORE_NUM = 1; // Number of used cores.
constexpr int32_t BLOCK_LENGTH = TOTAL_LENGTH / USE_CORE_NUM; // Length of data computed by each core.
constexpr int32_t TILE_NUM = 8; // Split the data into eight tiles for each core to process.
constexpr int32_t BUFFER_NUM = 2; // Number of tensors in each queue (for double buffering).
constexpr int32_t TILE_LENGTH = BLOCK_LENGTH / TILE_NUM / BUFFER_NUM; // Length of each tile (split into two parts due to the double buffering mechanism).
__aicore__ inline void Init(GM_ADDR x, GM_ADDR y, GM_ADDR z)
{
    // Obtain the start index of the current core for core parallel computing.
    xGm.SetGlobalBuffer((__gm__ half*)x + BLOCK_LENGTH * AscendC::GetBlockIdx(), BLOCK_LENGTH);
    yGm.SetGlobalBuffer((__gm__ half*)y + BLOCK_LENGTH * AscendC::GetBlockIdx(), BLOCK_LENGTH);
    zGm.SetGlobalBuffer((__gm__ half*)z + BLOCK_LENGTH * AscendC::GetBlockIdx(), BLOCK_LENGTH);
    // Initialize the pipe buffer to the queue, in bytes.
    pipe.InitBuffer(inQueueX, BUFFER_NUM, TILE_LENGTH * sizeof(half));
    pipe.InitBuffer(inQueueY, BUFFER_NUM, TILE_LENGTH * sizeof(half));
    pipe.InitBuffer(outQueueZ, BUFFER_NUM, TILE_LENGTH * sizeof(half));
}
```

Based on the vector programming paradigm, the implementation of kernel functions is divided into three basic tasks: CopyIn, Compute, and CopyOut. The three functions are called in the **Process** function as follows:

```
    __aicore__ inline void Process()
    {
        // Because dual buffers are used, the number of iterations needs to be doubled.
        constexpr int32_t loopCount = TILE_NUM * BUFFER_NUM;
        // Tiling policy and parallel pipelines
        for (int32_t i = 0; i < loopCount; i++) {
            CopyIn(i);
            Compute(i);
            CopyOut(i);
        }
    }
```

Based on the algorithm analysis of the programming paradigm, the entire computation is divided into three stages. You need to compile the code of each stage separately. For details about the process, see Figure 3.

1. Implement the **CopyIn** function.
  1. Use the DataCopy API to copy the GlobalTensor data to the LocalTensor.
  2. Use EnQue to place the LocalTensor into the queue of VecIn.
  ```
  __aicore__ inline void CopyIn(int32_t progress)
      {
          // Allocate tensors from the queue memory.
          AscendC::LocalTensor<half> xLocal = inQueueX.AllocTensor<half>();
          AscendC::LocalTensor<half> yLocal = inQueueY.AllocTensor<half>();
          // Copy the progress_th tile from the global tensor to the local tensor.
          AscendC::DataCopy(xLocal, xGm[progress * TILE_LENGTH], TILE_LENGTH);
          AscendC::DataCopy(yLocal, yGm[progress * TILE_LENGTH], TILE_LENGTH);
          // Enqueue the input tensor to the VECIN queue.
          inQueueX.EnQue(xLocal);
          inQueueY.EnQue(yLocal);
      }
  ```
2. Implement the **Compute** function.
  1. Use DeQue to obtain the LocalTensor from VecIn.
  2. Use Add to complete vector computation.
  3. Use EnQue to place the LocalTensor of the computation result into the queue of VecOut.
  4. Use FreeTensor to release the LocalTensor that is no longer used.
  ```
  __aicore__ inline void Compute(int32_t progress)
  {
      // Obtain the input tensor from the VECIN queue.
      AscendC::LocalTensor<half> xLocal = inQueueX.DeQue<half>();
      AscendC::LocalTensor<half> yLocal = inQueueY.DeQue<half>();
      AscendC::LocalTensor<half> zLocal = outQueueZ.AllocTensor<half>();
      // Call the Add instruction to perform computation.
      AscendC::Add(zLocal, xLocal, yLocal, TILE_LENGTH);
      // Add the output tensor to the VECOUT queue.
      outQueueZ.EnQue<half>(zLocal);
      // Free input tensor, which can be reused
      inQueueX.FreeTensor(xLocal);
      inQueueY.FreeTensor(yLocal);
  }
  ```
3. Implement the **CopyOut** function.
  1. Use DeQue to obtain the LocalTensor from the queue of VecOut.
  2. Use DataCopy to copy the LocalTensor to the GlobalTensor.
  3. Use FreeTensor to reclaim the LocalTensor that is no longer used.
  ```
   __aicore__ inline void CopyOut(int32_t progress)
  {
      // Obtain the output tensor from the VECOUT queue.
      AscendC::LocalTensor<half> zLocal = outQueueZ.DeQue<half>();
      // Copy the progress_th block from the local tensor to the global tensor.
      AscendC::DataCopy(zGm[progress * TILE_LENGTH], zLocal, TILE_LENGTH);
      // The tensor can be freely output for reuse.
      outQueueZ.FreeTensor(zLocal);
  }
  ```

#### Running and Verification

After the kernel function (operator kernel program) is developed, you can compile the kernel function calling program on the host to call the operator from the application on the host, and verify its running.

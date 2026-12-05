---
title: "Programming Paradigm"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-programming-paradigm
fileName: cannkit-programming-paradigm
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Programming Model"
updated: "2026-12-02 11:46:51"
---
# Programming Paradigm

The programming paradigm describes the fixed process of operator implementation. Programming based on the paradigm can quickly set up the code framework for operator implementation.

According to the [Hardware Architecture Abstraction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-hardware-architecture-abstraction), the execution units in the AI Core asynchronously execute the received instructions in parallel. As shown in the following figure, tasks in three phases (T1, T2, and T3) need to be processed from input data to output data. Multiple execution units process data in parallel. Each execution unit focuses on only one task to process all data slices. It can be seen that pipeline parallelism is similar to a pipeline in industrial production. Each execution unit can be considered as a node on the pipeline, improving computing efficiency by pipeline parallelism. After processing a data slice, the execution unit 1 adds the data slice to the communication queue. When the execution unit 2 is idle, the execution unit 2 fetches data from the queue for further processing. This is analogous with the situation where a worker in the production line completes only one fixed process, and then the next worker continues to handle the remaining process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/fkXeA5ObQ8GTC-NpY0dsdg/en-us_image_0000002828550595.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=2417BAF9FD14660F0BD3220AF824C6F152CF3C44258509AF8511BE367C3AC89E)

The Ascend C programming paradigm is a pipeline programming paradigm. It divides the processing program in the operator core into multiple pipeline tasks, completes inter-task communication and synchronization through queues, and manages resources such as memories and events through a unified resource management module (Pipe).

#### Vector Programming Paradigm

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/B6ta7M93R9WZdYDEfnY5qQ/en-us_image_0000002828670527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=C11840C330E79B9BC206E74A4C88E5C6571D7B7F8BA7A16B249DB625F161C09D)

As shown in the above figure, the vector programming paradigm divides the operator implementation process into three basic tasks: **CopyIn**, **Compute**, and **CopyOut**.

- **CopyIn** tasks move the input data from the global memory to the local memory (VECIN indicates the storage position of the data to be moved for vector computation). The data is enqueued after being completely moved.
- **Compute** tasks compute vectors based on instructions. After the data is dequeued, the **Compute** task obtains data from the local memory and performs computation. The data is enqueued after being completely computed.
- **CopyOut** tasks move the computation result from local memory to global memory after the data is dequeued (VECOUT indicates the storage position of the copy-out data after vector computation).

VECIN and VECOUT mentioned above are the concepts of TPosition. When managing physical memories at different levels, Ascend C uses an abstract logical position (TPosition) to express storage at each level, replacing on-chip physical storage and hiding the hardware architecture. In addition to VECIN and VECOUT, VECCALC is also used in vector programming. Generally, this position is used when temporary variables are defined. The following table lists the mapping between TPosition and physical memories.

**Table 1** Mapping between TPosition and physical memories

| TPosition | Physical Memory |
| --- | --- |
| GM | Global Memory |
| VECIN | Unified Buffer |
| VECOUT | Unified Buffer |
| VECCALC | Unified Buffer |

The following figure illustrates the process (see the pseudo-code below) from the perspective of programming.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/XvfQPVeWR0WH2oL76y6J3A/en-us_image_0000002800270640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=951E5F4EEEC07D8A27FB2EDC7945EB9BEEDE88DFEF484CA9C36EFF40FE295121)

```
AscendC::TPipe pipe; // Create global resource management.
AscendC::TQue<AscendC::QuePosition::VECIN, 1> queIn; // Create a CopyIn queue.
AscendC::TQue<AscendC::QuePosition::VECOUT, 1> queOut; // Create a CopyOut queue.
// Initialization phase:
pipe.InitBuffer(queIn, 2, 1024);  // Enable double buffering to divide the data to be processed into two parts for pipeline parallelism.
for-loop {
    // CopyIn stage{
    auto tensor = queIn.AllocTensor<half>(); // Allocate resources from the queue, with the length of 1024 bytes.
    AscendC::DataCopy(tensor, gm, len); // Copy data from the global memory to VECIN.
    queIn.EnQue(tensor);
    // }
    // Compute phase {
    auto tensor = queIn.DeQue<half>();
    auto tensorOut = queOut.AllocTensor<half>();
    AscendC::Abs(tensorOut, tensor, 1024);
    queIn.FreeTensor(tensor);
    queOut.EnQue(tensorOut);
    // }
    // CopyOut phase {
    auto tensor = queOut.DeQue<half>();
    AscendC::DataCopy(gmOut, tensor, 1024);
    queOut.FreeTensor(tensor);
    // }
}
```

Resources, such as memory and events, used for data copy between tasks are managed by the Pipe module. As shown in the following figure, TPipe provides the queue memory initialization function through the [InitBuffer](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/resource_management/InitBuffer.md) API. You can call this API to allocate memory for a specified queue.

After the memory initialization of the queue is complete, you can call [AllocTensor](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/resource_management/TQue/AllocTensor.md) to allocate memory for the LocalTensor. When the created LocalTensor is no longer needed after related computation is complete, call [FreeTensor](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/resource_management/TQue/FreeTensor.md) to free the memory of the LocalTensor.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/heuVIUPGSECuAGQOi2X-zA/en-us_image_0000002800110704.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=42501E3D219945CE09028212B73F98DD71A0C5927B81BB61A5B661C06B98D987)

The temporary variable memory used during programming is also managed by Pipe. Temporary variables can use the TBuf data structure to allocate memory space on a specified TPosition. The memory space allocated by using TBuf can only be used for computation and cannot be used for data enqueuing or dequeuing. For details about how to use the APIs, see [TBuf](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/resource_management/TBuf/TBuf_intro.md).

Parallel processing of data on a single core can be implemented by programming based on this paradigm. The data to be processed is divided into n slices. Each parallel task (stage 1, stage 2, and stage 3) needs to process n data slices in sequence. Arrows between stages indicate the dependency between data. For example, stage 2 (Compute) can process the first data slice only after stage 1 (CopyIn) has processed it.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/cIAFAKxiQyWjiTSDRZuAHA/en-us_image_0000002828550597.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=978BB0AD23430C4798F124925D1E712EA7888338522A001572DEF46C06CDC240)

The following diagram shows the running of the pipeline task. Progress 1, 2, and 3 indicate the data slices to be processed. As shown in the diagram, for the same data slice, Stage1, Stage2, and Stage3 processes depend on each other and need to be processed in serial mode. For different data slices, multiple tasks can be processed in parallel, achieving task parallelism and improving performance.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/Dfj-HJavS-6NCVGbNzJUZQ/en-us_image_0000002828670529.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D69A1D9FAAC6ECDD7A2C673C234E7846B975DC301C43C2D475F74F8F95CB07A)

#### Cube Programming Paradigm

The following figure shows the typical data flow of cube compute.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/CE3uNYNYQkWhLRcx-lxstA/en-us_image_0000002800270642.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=3689DB75874B6FA90831B91A84A14DCB2CD51DE68AD27D378ED0A5B5460F96ED)

Similar to the vector programming paradigm, the logical position (TPosition) is also used to express data streams. The logical position used in the cube programming paradigm is defined as follows:

- Storage location of the copy-in data: A1, used to store the entire matrix A, which is similar to the level-2 cache in the multi-level cache of the CPU.
- Storage location of the copy-in data: B1, used to store the entire matrix B, which is similar to the level-2 cache in the multi-level cache of the CPU.
- Storage location of the copy-in data: A2, used to store the split smaller matrix A, which is similar to the level-1 cache in the multi-level cache of the CPU.
- Storage location of the copy-in data: B2, used to store the split smaller matrix B, which is similar to the level-1 cache in the multi-level cache of the CPU.
- Storage location of the result data: CO1, used to store the smaller result matrix C, which can be considered as Cube Out.
- Storage location of the result data: CO2, used to store the entire result matrix C, which can be considered as Cube Out.
- Storage location of the copy-in data: VECIN, used for vector computation. This position is used when data is copied in to the Vector Unit.
- Storage location of the copy-in data: VECCALC, used for vector computation. This position is used when temporary variables are required for the computation.
- Storage location of the copy-out data: VECOUT, used for vector computation. This position is used when the result is copied out from the Vector Unit.

The mapping between TPosition and physical memories is as follows.

**Table 2** Mapping between TPosition and physical memories

| TPosition | Physical Memory |
| --- | --- |
| GM | Global Memory |
| VECIN | Unified Buffer |
| VECCALC | Unified Buffer |
| VECOUT | Unified Buffer |
| A1 | L1 Buffer |
| A2 | L0A buffer. For Kirin 9050 series products, this is the L1 buffer. |
| B1 | L1 Buffer |
| B2 | L0B Buffer |
| C1 | L1 Buffer |
| C2 | BT Buffer |
| CO1 | L0C buffer. For Kirin 9050 series products, this is the L1 buffer. |
| CO2 | Global Memory |

The Cube compute process also contains the CopyIn, Compute, and CopyOut phases. Because the process is complex, the encapsulated MatMul high-level APIs are provided. The programming paradigm is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/BfKAH88qTAKOR-9qCNv_qQ/en-us_image_0000002800110706.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=4024D714A64B9565F48527383E701987C182C3DD5CB5D2A0E72F572D9EE720FF)

The lines in the figure indicate the data flow.

For details, see the following example:

```
// During Matmul object creation, input the type information of parameters **A**, **B**, **C**, and **Bias**. The type information is defined by **MatmulType**, including the logical memory location, data format, and data type.
typedef MatmulType<TPosition::GM, CubeFormat::ND, half> aType;
typedef MatmulType<TPosition::GM, CubeFormat::ND, half> bType;
typedef MatmulType<TPosition::GM, CubeFormat::ND, float> cType;
typedef MatmulType<TPosition::GM, CubeFormat::ND, float> biasType;
Matmul<aType, bType, cType, biasType> mm;
 
REGIST_MATMUL_OBJ(&pipe, GetSysWorkSpacePtr(), mm, &tiling); // Initialization
// CopyIn stage: Move data from the global memory to the local memory.
mm.SetTensorA(gm_a); // Set the left cube A.
mm.SetTensorB(gm_b); // Set the right cube B.
mm.SetBias(gm_bias); // Set the bias.
// Compute phase: Complete cube multiplication computation.
while (mm.Iterate()) {
    // CopyOut phase: Copy data from the local memory to the global memory.
    mm.GetTensorC(gm_c);
}
// End the cube multiplication operation.
mm.End();
```

#### Fused Operator Programming Paradigm

An operator that supports hybrid compute of vectors and cubes is called a fused operator. Ascend C provides fused operator programming paradigm so that you can express the data flow of the fused operator based on the paradigm and quickly implement your own fused operator.

The fused operator data flow refers to the flow direction of the input and output of the fused operator between storage locations. Take a typical fused operator for the cube and vector computation as an example. The following figure shows the data flows between logical locations. (To simplify the description, bias is not listed.)

- The output of the cube computation can be used as the input of the vector computation: CO2 -> VECIN.
- The output of the vector computation can be used as the input of the cube computation: VECOUT -> A1 -> A2 or VECOUT -> B1 -> B2.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/CixpP1R3Ql6WqeLyAA0riA/en-us_image_0000002828550599.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=44B0252017171223D3EDDA33067658DCBE69D84AF72B91A39217CDBBBD546DFB)

Based on the fused operator programming paradigm of the Matmul high-level API, the preceding data flow is simplified as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/zdPQghfWQwmmrXK_REixjQ/en-us_image_0000002828670531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=B884BBA04BE55547610C08EF78E33A5EFCBAB651A95C6D778CF2E08276714A70)

1. Initialize a Matmul object and move the input data from the global memory to the Cube Core.
2. Perform the internal Matmul compute.
3. Move the Matmul compute result to the Vector Core.
4. Perform the vector compute.
5. Copy the output to the global memory.

The sample code (pseudocode) of the entire process is as follows:

```
template<typename aType, typename bType, typename cType, typename biasType> 
__aicore__ inline void MatmulLeakyKernel<aType, bType, cType, biasType>::Process()
{
    // Step 1: Initialize a Matmul object and copy the input data from the global memory to the Cube Core.
    REGIST_MATMUL_OBJ(&pipe, GetSysWorkSpacePtr(), matmulObj);
    matmulObj.Init(&tiling);
    matmulObj.SetTensorA(aGlobal);
    matmulObj.SetTensorB(bGlobal);
    matmulObj.SetBias(biasGlobal);
     
    while (matmulObj.template Iterate<true>()) { // Step 2: Perform the internal Matmul compute.
        // Step 3: Move the Matmul compute result to the Vector Core.
        reluOutLocal = reluOutQueue_.AllocTensor<cType>();
        matmulObj.template GetTensorC<true>(reluOutLocal, false, true);
       // Step 4: Perform the vector compute.
        AscendC::LeakyRelu(reluOutLocal, reluOutLocal, (cType)alpha, tiling.baseM * tiling.baseN);
        reluOutQueue_.EnQue(reluOutLocal);
        // Step 5: Move the output to the global memory.
        reluOutQueue_.DeQue<cType>();
        // ...
        AscendC::DataCopy(cGlobal[startOffset], reluOutLocal, copyParam);
        reluOutQueue_.FreeTensor(reluOutLocal);
    }
    matmulObj.End();
}
```

#### The Mystery Behind the Programming Model

As mentioned above, the key elements of the parallel programming paradigm of Ascend C are: task parallel computing, queue management for communication and synchronization, and custom task resource scheduling. This section describes the implementation principles of the programming model, helping you better understand the design and advantages of the programming model and facilitating subsequent in-depth development.

The programming paradigm of each parallel task stage is as follows:

1. Obtain the local memory. Call [AllocTensor](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/resource_management/TQue/AllocTensor.md) to apply for memory, or call [dequeue](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/resource_management/TQue/DeQue.md) a memory data block from the upstream queue.
2. Complete computation or data movement.
3. Call [EnQue](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/resource_management/TQue/EnQue.md) to enqueue the data processed in the previous step.
4. Call [FreeTensor](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/resource_management/TQue/FreeTensor.md) to free the memory that is no longer needed.

Take the simplest vector programming paradigm as an example. When the preceding APIs are called, some instructions are actually delivered to each execution unit, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/wEPN2pHLSzOlI8mLjJy70w/en-us_image_0000002800270644.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=411BFE0A7C089BF9D79FF4CF3203726625E78FCF75D426525986EBE0BBDD96E7)

#### EnQue/DeQue Processing Flow

1. The Scalar Unit reads the operator instruction sequence.
2. These instructions are sent to the instruction queue of the corresponding execution unit.
3. Execution units execute these instructions in parallel.
4. **EnQue**/**DeQue** solves the read-after-write problem of the memory.
  - When EnQue is called, the synchronization instruction set is sent, and a signal is sent to activate wait.
  - When DeQue is called, the synchronization instruction wait is sent to wait until the data write is finished.
  - The wait instruction can be executed only after the set signal is received. Otherwise, the instruction is blocked.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/0rRqASVmTMO972rJbTWdlQ/en-us_image_0000002800110708.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C9B7BF8B2CB58A5147C809DBCE40FCA275A72240D28ACA0049B7F4621FEE414)

**EnQue**/**DeQue** mainly solves the problem of synchronous control of read-after-write of parallel execution units when data dependency exists.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/nm_9ROI0QYuawcASwqs4gA/en-us_image_0000002828550601.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F0A67DE81C290C236E0E1112CA58C22455888EDE1788267E098D86AD923FF37)

#### AllocTensor/FreeTensor Processing Flow

1. The Scalar Unit reads the operator instruction sequence.
2. These instructions are sent to the instruction queue of the corresponding execution unit.
3. Execution units execute these instructions in parallel.
4. **AllocTensor**/**FreeTensor** solves the write-after-read problem of the memory.
  - When AllocTensor is called, the synchronization instruction wait is sent to wait until the memory is read completely.
  - When FreeTensor is called, the synchronization instruction set is sent to notify the system to free the memory for rewrite.
  - The wait instruction can be executed only after the set signal is received. Otherwise, the instruction is blocked.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/bQZS0GskT7WdubVlPyIbaA/en-us_image_0000002828670533.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=6246E0FE0A742895C9A1874A2295CEE996512089758D049D6E72BDF9EF4172F2)

**AllocTensor**/**FreeTensor** mainly solves the problem of synchronous control of write-after-read of parallel execution units when data dependency exists.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/YK4zYncGTOe9o_4JUSLvyg/en-us_image_0000002800270646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=7212377E3ACD4DC2A0005D6A96BA3E03A9E82FBE559B3432FFD04598D448996A)

In conclusion, complex synchronization control needs to be considered for asynchronous parallel programs. The Ascend C programming model encapsulates these processes and uses **EnQue**/**DeQue**/**AllocTensor**/**FreeTensor** to simplify programming for external APIs and facilitate understanding.

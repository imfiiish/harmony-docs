---
title: "Compute Units"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-computing-unit
fileName: cannkit-computing-unit
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Hardware Architecture"
updated: "2026-12-02 11:46:49"
---
# Compute Units

The compute units are the core of powerful compute capabilities of the AI Core, including the Cube Unit, Vector Unit, and Scalar Unit. These three units process different types of data in the AI Core.

#### Scalar

Performs scalar computation and controls the program flow. It can be regarded as a mini CPU, which implements iteration control, selection judgment, address and parameter computations of Cube/Vector instructions, and basic arithmetic operations for a program. In addition, the execution pipeline of other functional units in the AI Core can be controlled by inserting a synchronization code into the event synchronization module. Compared with the host CPU, Scalar has a weaker computing capability and is mainly used to send instructions. You are advised to minimize the **if/else** statement and variable computation during performance optimization.

As shown in the following figure, Scalar executes scalar operation instructions through the standard arithmetic logic unit (ALU).

**Figure 1** Scalar accessing instructions and data

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/I5Wz37qGRDWlRnThHbiyCg/en-us_image_0000002828550591.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=782C38641931DF16DB05E1E4AC0C8E9CBB4F12084861CBD40F4AF92DE07CA1D6)

The code snippet and data segment (stack space) required by the ALU are from the GM. I-cache is used to cache code segments, and the cache size is related to hardware specifications. If the size is 16 KB or 32 KB, the code segment is loaded in the unit of 2 KB. D-cache is used to cache data segments, and the cache size is related to hardware specifications. If the size is 16 KB, the data segment is loaded in the unit of cache lines (64 bytes).

Considering that access inside the core is most efficient, ensure that code segments and data segments are cached in the iCache and dCache to avoid access outside the core. In addition, based on the data loading unit, you can adjust the size of data to be loaded at a time during programming to improve the loading efficiency. For example, when data is loaded to the dCache and the start address of the data memory is aligned with the cache lines (64 bytes), the loading efficiency is the highest.

#### Vector

The Vector Unit performs vector computation. It executes vector instructions, which are similar to conventional single instruction multiple data (SIMD) instructions. Each vector instruction can complete the same type of operation for a plurality of operands. As shown in the following figure, the Vector Unit can quickly add or multiply two FP16 vectors. Vector instructions support multiple repeats and direct computation of vectors with intervals.

**Figure 2** Vector operation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/Wd929VfMQGCo-YEuhAqDaw/en-us_image_0000002828670523.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F942D2DAE0DCB502C88D75BCCB8B953E551579AEB3957EB8307A6E4178D75F6)

All the computed source data and target data of the vector must be stored in the Unified Buffer. The start address and operation length of vector instructions must be 32-byte aligned. For details, see [API Constraints](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/memory_vector_compute/data_move/DataCopy_GMAndUB_continuous.md).

#### Cube

The Cube Unit performs matrix operations. Matrix multiplication of matrix A (M x K) and matrix B (K x N) that can be completed by the Cube Unit at a time. As shown in the following figure, the red dotted box shows the Cube Unit and its accessed storage units. The left matrix A is from L0A, the right matrix B is from L0B, and L0C stores the matrix multiplication result and intermediate result.

**Figure 3** Matrix operation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/TOhu0PlvRUmjG-s4hiIs6g/en-us_image_0000002800270636.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=149A314A0F00A7EB9BFDD7E9ED0A66FAEFF9774CFC457FB6711D4732396DD51A)

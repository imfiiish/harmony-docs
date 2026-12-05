---
title: "Hardware Architecture Abstraction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-hardware-architecture-abstraction
fileName: cannkit-hardware-architecture-abstraction
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Programming Model"
updated: "2026-12-02 11:46:50"
---
# Hardware Architecture Abstraction

Ascend C is programmed based on the hardware architecture abstraction to shield the differences between different hardware.

**Figure 1** Hardware architecture abstraction

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/1wmBkaHXTRqgXgQ4BqCTdA/en-us_image_0000002800110702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=A81006C04F01BC4F54446B79A9CE8372C0B84606323867CCA6113E60A7C4CBC1)

An AI Core consists of core components such as the **compute unit, storage unit, and direct memory access (DMA) unit**.

- A compute unit includes three types of basic computing resources: Cube Unit, Vector Unit, and Scalar Unit.
- A storage unit includes the local memory and global memory.
  - The local memory refers to the internal storage of an AI Core, and corresponds to the LocalTensor data type. Due to varying hardware resources of the AI processors, the local memory may include UB, L1, L0A, L0B, etc.
  - The global memory refers to the external memory that can be accessed by an AI Core, and corresponds to the data type GlobalTensor.
- A DMA unit moves data between the global memory and local memory.

The following table describes the internal core components of an AI Core and their functions.

**Table 1** Core components of an AI Core

| Category | Component Name | Component Function |
| --- | --- | --- |
| Compute unit | Scalar | Performs scalar computations such as address computation and loop control, and issues instructions of vector computation, matrix computation, data transfer, and synchronization to corresponding units for execution. |
| Compute unit | Vector | Performs vector operations. |
| Compute unit | Cube | Performs matrix operations. |
| Storage unit | Local Memory | Internal storage of an AI Core. |
| DMA unit | DMA(Direct Memory Access) | Transfers data between the global memory and the local memory, including the memory transfer engine 2 (MTE2) for data move-in and MTE3 for data move-out. |

Based on the understanding of hardware architecture abstraction, you need to note the following three processes: **asynchronous instruction stream, synchronous signal stream, and computing data stream**.

- Asynchronous parallel computing process of an AI Core: The Scalar unit reads instruction sequences and issues the vector computation, matrix computation, and data movement instructions to the instruction queues of the corresponding execution units. The vector unit, cube unit, and DMA unit asynchronously execute the received instructions in parallel. See the instruction streams shown in blue arrows in Figure 1.
- Different instructions may depend on each other. To ensure that instructions in different instruction queues are executed based on the correct logic, the Scalar Unit also issues synchronization instructions to the corresponding execution units. For details about the synchronization process between units, see the synchronization signal streams shown in green arrows in Figure 1.
- The internal data processing of an AI Core is as follows: The DMA move-in unit moves data to the local memory. The Vector or Cube unit completes data computation and writes the computation result back to the local memory. The DMA move-out unit moves the processed data back to the global memory. For details, see the red data flows in Figure 1.

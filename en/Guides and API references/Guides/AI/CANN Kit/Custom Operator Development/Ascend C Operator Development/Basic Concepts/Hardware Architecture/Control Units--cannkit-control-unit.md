---
title: "Control Units"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-control-unit
fileName: cannkit-control-unit
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Hardware Architecture"
updated: "2026-12-02 11:46:50"
---
# Control Units

The control units provide instruction control for the entire computing process and are responsible for running the entire AI Core. Figure 1 shows the control units of an AI Core. For details about each module, see Table 1.

**Figure 1** Control units

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/MpqQkT96Siu4m0ldHIiVTA/en-us_image_0000002800110700.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=3122B869F4058C3564A9F73ABEC9D8AE8B6CDFAEF3011374275CB798E479BA69)

**Table 1** Control units and related instruction queues (pipes)

| Control Unit/Instruction Queue | Description |
| --- | --- |
| Scalar Unit | Scalar compute unit. |
| Cube Queue | Cube instruction queue. Instructions in the same queue are executed in sequence, and instructions in different queues can be executed in parallel. |
| Vector Queue | Vector instruction queue. Instructions in the same queue are executed in sequence, and instructions in different queues can be executed in parallel. |
| MTE Queue | MTE instruction queue. Instructions in the same queue are executed in sequence, and instructions in different queues can be executed in parallel. |
| Event Sync | A module used to control the dependency and synchronization between instructions across queues. |

Multiple instructions enter the instruction cache module of the AI Core from the system memory through the bus. Based on the instruction type, there are two kinds of subsequent instruction execution processes:

- For a scalar instruction, it will be executed immediately by the Scalar Unit.
- For other instructions, they are scheduled to five independent queues (Vector Queue, Cube Queue, and MTE1/MTE2/MTE3 Queues), and then allocated to an execution unit for execution.

Instructions in the same queue are executed according to their enqueue sequence, and instructions in different queues can be executed in parallel. Such parallelism improves overall execution efficiency. For data dependency that may occur during parallel execution, the Event Sync module inserts synchronization instructions to control pipeline synchronization. The **PipeBarrier** and **SetFlag**/**WaitFlag** instructions are provided to ensure that the instructions inside a queue and across queues are executed based on the logical relationship.

- **PipeBarrier** synchronizes the instructions in the same queue. Instructions after the barrier cannot issue until all instructions before the barrier are committed.
- **SetFlag** and **WaitFlag** are a pair of inter-queue synchronization instructions.
  - SetFlag: The current instruction starts to be executed after all read and write operations of the current instruction are completed and the corresponding flag bit in hardware is set to 1.
  - WaitFlag: When this instruction is executed, if the corresponding flag bit is 0, the subsequent instructions in the queue are blocked; if the corresponding flag bit is 1, the subsequent instructions are executed after this bit is changed to 0.

Ascend C provides synchronization control APIs. You can control synchronization by yourself. However, it is recommended that you use the programming model and paradigm described in [Programming Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-spmd-model) for development. Synchronization control has been automatically completed, and you do not need to follow synchronization. Self-service synchronization control may make programming complex.

We hope that you can understand the basic principles of synchronization to better understand and design parallel computing programs. In a few cases, you need to manually insert synchronization. For details, see [When Do I Need to Manually Insert Synchronization](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/sync_control/intra_core_sync/intra_core_synchronization_capability_overview.md).

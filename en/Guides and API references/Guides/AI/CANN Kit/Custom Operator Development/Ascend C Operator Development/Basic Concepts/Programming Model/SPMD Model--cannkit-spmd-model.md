---
title: "SPMD Model"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-spmd-model
fileName: cannkit-spmd-model
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Programming Model"
updated: "2026-12-02 11:46:48"
---
# SPMD Model

Ascend C operator programming is SPMD (Single-Program Multiple-Data) programming, which is a common parallel computing method and an effective means to improve the computing speed.

Assume that data needs to be processed through three phases (T1, T2, and T3) from input to output. As shown in the following figure, in SPMD mode, the system starts a group of processes to concurrently process data. First, the data is divided into a plurality of data slices, and the data slices are then distributed to different processes for processing. Each process receives one or more data slices, and independently performs tasks of three phases on these slices.

**Figure 1** SPMD parallelism

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/jPx5ScIPTzyCbs4RQIFy1Q/en-us_image_0000002828550593.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=894709FCD2C4802A2D573BCBAE0777D43A002D29966DEF157A78252862FC3280)

Specifically, an application in the Ascend C programming model is to split data that needs to be processed and run on multiple compute cores (similar to multiple processes) at the same time, to obtain higher performance. Multiple AI cores share the same instruction code. The only difference between running instances on each core is that **block_idx** is different. Each core identifies itself through different **block_idx**. Block is similar to the process described above. **block_idx** is the process ID that uniquely identifies a process. The following figure shows the parallel compute process.

**Figure 2** SPMD parallel computing

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/X2FXSrK0REyfuD3W_H_1mQ/en-us_image_0000002828670525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=226ED0DEF1F7FE7E38101A7A10CD0F327AAC3830A4047CDEED021BDAE0CF251D)

The following code snippet is from the implementation code of the Ascend C Add operator. When the operator is called, all compute cores execute the same implementation code, and input parameters of the entrypoint function are the same for all cores. The address of the data processed on each core needs to be obtained by adding an offset of [GetBlockIdx](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) x BLOCK_LENGTH (length of the data processed in each block) to the start address. In this way, multi-core parallel computation is made possible.

```
class KernelAdd {
public:
    __aicore__ inline KernelAdd() {}
    __aicore__ inline void Init(GM_ADDR x, GM_ADDR y, GM_ADDR z)
    {
        // Obtain the start index of the current core for core parallel computing.
        xGm.SetGlobalBuffer((__gm__ half*)x + BLOCK_LENGTH * GetBlockIdx(), BLOCK_LENGTH);
        yGm.SetGlobalBuffer((__gm__ half*)y + BLOCK_LENGTH * GetBlockIdx(), BLOCK_LENGTH);
        zGm.SetGlobalBuffer((__gm__ half*)z + BLOCK_LENGTH * GetBlockIdx(), BLOCK_LENGTH);
        // Transfer the allocated memory to the queue through a pipe. The unit is byte.
        pipe.InitBuffer(inQueueX, BUFFER_NUM, TILE_LENGTH * sizeof(half));
        pipe.InitBuffer(inQueueY, BUFFER_NUM, TILE_LENGTH * sizeof(half));
        pipe.InitBuffer(outQueueZ, BUFFER_NUM, TILE_LENGTH * sizeof(half));
    }
    // ...
}
 
 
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

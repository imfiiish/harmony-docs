---
title: "fast_solver_rect_partition.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-solver-rect-partition-8h
fileName: fast-kit-fast-solver-rect-partition-8h
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 12:02:43"
---
# fast_solver_rect_partition.h

#### Overview

This file defines data structures and functions related to the Rectangular Partition Solver.

**File to include:** <FASTKit/fast_solver_rect_partition.h>

**Library:** libfast_solver.so

**System capability:** SystemCapability.FAST.Core

**Since:** 6.0.2(22)

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [FAST_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-rect) | Defines the data structure of a rectangle. (Coordinate system: The X axis increases from left to right, and the Y axis increases from top to bottom.) |

#### Types

| Name | Description |
| --- | --- |
| typedef struct [FAST_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-rect) [FAST_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rect) | Data structure of a rectangle. |
| typedef struct [FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) [FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) | Opaque configuration of the Rectangular Partition Solver. |

#### Functions

| Name | Description |
| --- | --- |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_RectPartition_CreateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_createconfig) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) **config) | Creates the opaque configuration of the Rectangular Partition Solver. |
| FAST_EXPORT void [HMS_FAST_RectPartition_DestroyConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_destroyconfig) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) *config) | Destroys the opaque configuration of the Rectangular Partition Solver. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_RectPartition_SetAlgo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_setalgo) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) *config, const char *name) | Sets the algorithm used by the Rectangular Partition Solver. Currently, only the SweepLineAlgo scanline algorithm is supported. It outputs a set of non-overlapping rectangles with as few rectangles as possible (without guaranteeing optimality). The time complexity is ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/k_gQBFf1Q6G1cYqgtALX2Q/en-us_image_0000002828551897.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=E12A902E77166227F69014A66CF17DB6C8788D20E79AC0FECE268EB44B2EA7FA). |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_RectPartition_Solve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_solve) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) *config, size_t size, const [FAST_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-rect) *origin, [FAST_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-rect) *result, size_t *resultSize) | Solves the rectangular partition problem under the specified opaque configuration. The function takes a set of non-overlapping rectangles as input and computes a rectangular partitioning scheme to generate a minimum number of rectangles that cover the same total area. **Note:** 1. The input rectangles must be pairwise non-overlapping (that is, for any two rectangles, at least one of the following conditions must be satisfied: ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/ZHhwOgnHQzC4mgwDBi_aIg/en-us_image_0000002828671833.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDE9BBCAA01658CEB3248E9CCDB2C72CF7B3AE1EBB7714DF9710365F1303FD2D), ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/jlgwc9dLS-aolLBunbcf6A/en-us_image_0000002800271946.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=9078DB3BFE4A94C3095B42C96AFD89D99B6EC7324813AFFB51B98161FD5AB8D2), ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/TcwNcQffQbWhkt04i4mAeg/en-us_image_0000002800112010.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=03EAAFC724494488395C5B3ADCA666871155A29B6760B4E2A7C16B207322BA47), or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/Rwk9rZ03QyqRjnIUiJuuyA/en-us_image_0000002828551899.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=1628820B343D05F22CADE238AD5804AD948F43B71B5D0452BCE4971C22C2E806). Otherwise, **FAST_ERROR_CODE_ILLEGAL_INPUT** is returned. 2. The function ensures that the number of output rectangles is less than or equal to the number of input rectangles. |

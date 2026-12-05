---
title: "Using RectPartition to Solve the Rectangular Partition Problem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fast-solver-rect-partition
fileName: fast-solver-rect-partition
lang: en
section: "Guides and API references > Guides > System > Basic Functions > FAST Kit > Solver"
updated: "2026-12-02 11:52:59"
---
# Using RectPartition to Solve the Rectangular Partition Problem

The rectangular partition solver is used to solve the rectangular partition problem. It takes a set of non-overlapping rectangles as input (focusing on the union of these areas) and computes a rectangular partitioning scheme to generate a minimum number of rectangles that cover the same total area (but not guaranteed to be optimal). The following is an example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/lDd5J_RxSt-sKEwLnCVJlA/en-us_image_0000002800269826.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7F18A31FBF3FECE9EFC94F6B91048C9A6C1634F9E9E4B283FC42952096F3C77)

The definition is as follows: A rectangle ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/wxhZBn2yQ8Wxr4BT1fz9wA/en-us_image_0000002800109890.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=C05AC46A3D3A32DA57E7ECAEE2061290AB3C64A607BD41729489272F046A93CF) is a set of all unit rectangles whose horizontal and vertical coordinates in a two-dimensional mesh meet the condition ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/xVFjxw4oSlikcaNOMQp2cw/en-us_image_0000002828549785.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3E1F11691B43543196C5D86D50D4519EB2160A1E621140FF1232511B58FA367). (The coordinate system is described as follows: The X axis increases from left to right, and the Y axis increases from top to bottom.) Two rectangles intersect if and only if they share at least one common unit rectangle.

In the rectangular partition problem, given N non-overlapping rectangles, the task is to output M rectangles that satisfy the following conditions:

- All M output rectangles must be mutually non-overlapping.
- The union of the M output rectangles must be identical to the union of the N input rectangles.
- The number of output rectangles, M, should be minimized as much as possible.

The rectangular partition solver has a time complexity of ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/6MQ7SbRPRlqZN-2yhBDpzw/en-us_image_0000002828669713.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6A4A42DBB91320DB2933D8601EC6A089CA68728D5FDA44BFF964CA1844EB8EC), enabling it to efficiently process large-scale input data. In optimization scenarios such as grid data processing and spatial geometry computation, the rectangular partition solver can be used to enhance area processing efficiency and reduce spatial redundancy.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast).

| API | Description |
| --- | --- |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_RectPartition_CreateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_createconfig) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) **config) | Creates the opaque configuration of the rectangular partition solver. |
| FAST_EXPORT void [HMS_FAST_RectPartition_DestroyConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_destroyconfig) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) *config) | Destroys the opaque configuration of the rectangular partition solver. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_RectPartition_SetAlgo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_setalgo) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) *config, const char *name) | Sets the algorithm used by the rectangular partition solver. Currently, only the SweepLineAlgo scanline algorithm is supported. It outputs a set of non-overlapping rectangles with as few rectangles as possible (without guaranteeing optimality). The time complexity is ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/rFZCExLnT5qV-PkQSXpYrw/en-us_image_0000002828669713.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7142513D8954AC6AE85039B9657D3ECF681BECDBB20ED12120764B9E1B4E1B8). |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_RectPartition_Solve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_solve) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) *config, size_t size, const [FAST_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-rect) *origin, [FAST_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-rect) *result, size_t *resultSize) | Solves the rectangular partition problem under the specified opaque configuration. The function takes a set of non-overlapping rectangles as input and computes a rectangular partitioning scheme to generate a minimum number of rectangles that cover the same total area. **NOTE** 1. The input rectangles must be pairwise non-overlapping (that is, for any two rectangles, at least one of the following conditions must be satisfied: ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/QWRPIHlxQZCF0ANkS7egbg/en-us_image_0000002800269828.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD46970215C20F71082C8807AB5A2E30771BA5B56917D1C416684669328A06E8), ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Y80mdeB9TdW3Juili3i1CA/en-us_image_0000002800109892.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C514313B5F0C9EBF22B8A4B43F2B32F555E550ECF31D761678E494099C204E1), ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/nJ_kx9NCQiiV_GXjPy-NFw/en-us_image_0000002828549787.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A5915293B6F255F6EAC5CF73A4F9489AB63721E7B7DF10B55AF5733797D5EA3), or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/UBZ2qJRCTfq7sE4b1A1AZg/en-us_image_0000002828669715.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=215D6B558A664543A0BC6327661BD49BAAD432262E0C8FC00026916C9C7F6FE5). If the input rectangles do not satisfy these conditions, the function returns the **FAST_ERROR_CODE_ILLEGAL_INPUT** error code, indicating that the input parameters are invalid. 2. The function can ensure that the number of output rectangles is less than or equal to the number of input rectangles. |

#### Development Procedure

1. Link the related dynamic library in the CMake script.
  ```
  find_library(
      lib_fast_solver
      NAMES fast_solver
  )
  target_link_libraries(entry PRIVATE ${lib_fast_solver})
  ```
2. Call **HMS_FAST_RectPartition_CreateConfig** to generate the rectangular partition solver configuration instance (**FAST_RectPartitionConfig**).
3. Call **HMS_FAST_RectPartition_SetAlgo** to set the solving algorithm to **SweepLineAlgo**.
4. Call **HMS_FAST_RectPartition_Solve** to compute the rectangular partitioning scheme.
5. Call **HMS_FAST_RectPartition_DestroyConfig** to destroy the rectangular partition solver configuration instance.
  ```
  #include <cstdio>
  #include <cstdlib>
  #include "FASTKit/fast_solver_rect_partition.h"
  
  // Define a function to print rectangles.
  void print_rect(const FAST_Rect* rect) {
      printf("Rect: left=%d, top=%d, right=%d, bottom=%d\n",
             rect->left, rect->top, rect->right, rect->bottom);
  }
  
  FAST_ErrorCode rect_partition_demo() {
      // Define the input rectangles.
      FAST_Rect origin[] = {
          {1, 4, 1, 6},
          {2, 1, 2, 6},
          {3, 1, 3, 3}
      };
      size_t size = sizeof(origin) / sizeof(FAST_Rect);
  
      // Define the output rectangles.
      FAST_Rect* result = (FAST_Rect*)malloc(size * sizeof(FAST_Rect));
      size_t result_size = 0;
  
      FAST_RectPartitionConfig* config = nullptr;
      FAST_ErrorCode ret;
  
      do {
          // Create a configuration instance.
          ret = HMS_FAST_RectPartition_CreateConfig(&config);
          if (ret != FAST_ERROR_CODE_SUCCESS) {
              printf("Failed to create config: %d\n", ret);
              break;
          }
  
          // Set the algorithm.
          ret = HMS_FAST_RectPartition_SetAlgo(config, "SweepLineAlgo");
          if (ret != FAST_ERROR_CODE_SUCCESS) {
              printf("Failed to set algorithm: %d\n", ret);
              break;
          }
  
          // Compute the rectangular partitioning scheme.
          ret = HMS_FAST_RectPartition_Solve(config, size, origin, result, &result_size);
          if (ret != FAST_ERROR_CODE_SUCCESS) {
              printf("Failed to solve: %d\n", ret);
              break;
          }
  
          // Print the result.
          printf("Resulting rectangles(result_size=%ld):\n", result_size);
          for (size_t i = 0; i < result_size; ++i) {
              print_rect(&result[i]);
          }
          /*
              Resulting rectangles(result_size=2):
              Rect: left=1, top=4, right=2, bottom=6
              Rect: left=2, top=1, right=3, bottom=3
           */
  
      } while (0);
  
  
      // Destroy the configuration.
      HMS_FAST_RectPartition_DestroyConfig(config);
  
      // Release the array.
      free(result);
  
      return ret;
  }
  ```

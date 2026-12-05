---
title: "使用RectPartition求解矩形划分"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/fast-solver-rect-partition
fileName: fast-solver-rect-partition
lang: cn
section: "指南与API参考 > 指南 > 系统 > 基础功能 > FAST Kit（算法加速服务） > 规划求解"
updated: "2026-11-30 07:14:24"
---
# 使用RectPartition求解矩形划分

矩形划分求解器（Rectangular Partition Solver）用于解决矩形划分问题。其接收若干个彼此不相交的矩形作为输入（主要关注这些矩形共同定义的区域的并集），计算出覆盖相同区域的矩形划分方案，并使输出的矩形数量尽可能少（但不保证最优）。形如下方示意图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/Jd-Dm8bGSyOxP35DLkaKag/zh-cn_image_0000002826512103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=F927513E051E94A27C029C39B95FF7F13144A97AFD90DAB09AF9FAB2C917E37A)

其相关定义如下：一个矩形![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/-BbSJ4SNSK-kRxEQZk3WDQ/zh-cn_image_0000002798152104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DDDE698C66FB9D59D13F44AC1667356350253E3A942ADA4B457B8C0E44AD80D)为二维网格内横纵坐标满足![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/t32382N8QsaaOnLBUHp7Hw/zh-cn_image_0000002797992178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A43A2AE757962A123A46E6B8451DFEB48722167D2CE1957822C84117AF82E96)的所有单元矩形构成的集合（坐标系说明：X轴从左到右递增，Y轴从上到下递增）。两个矩形相交，当且仅当它们共享至少一个公共的单元矩形。

在矩形划分问题（Rectangular Partition Problem）中，给定N个彼此不相交的矩形，要求输出M个矩形，使其满足如下几点：

- 输出的M个矩形彼此不相交。
- 输出的M个矩形的并集与输入的N个矩形的并集完全相同。
- 输出的矩形数量M尽可能少。

矩形划分求解器运行的时间复杂度为 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/immw5z4FT8WZCFOkktL9cQ/zh-cn_image_0000002826632045.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=A859B2E051E3EFB439A9B8CC78F3B1A924CF92445D043BEBF8DFE25D7DF7C513)，可以高效处理大规模输入数据。在网格数据处理和空间几何计算等优化场景中，可以使用矩形划分求解器提升区域处理效率，减少冗余空间。

#### 接口说明

具体API说明详见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast)。

| 名称 | 描述 |
| --- | --- |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_RectPartition_CreateConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_createconfig) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) **config) | 创建矩形划分求解器的不透明配置。 |
| FAST_EXPORT void [HMS_FAST_RectPartition_DestroyConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_destroyconfig) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) *config) | 销毁矩形划分求解器的不透明配置。 |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_RectPartition_SetAlgo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_setalgo) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) *config, const char *name) | 设置矩形划分求解器使用的算法。目前仅支持扫描线算法“SweepLineAlgo”，输出数量尽可能少（不保证最优性）的不相交矩形集合，复杂度为![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/TRpT3MZITm-_bseSvvuKjg/zh-cn_image_0000002826632045.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=E951A404D00EB25E8E5559D023FCFDEDB5690D0292229492FCB17E649A1CAB0D)。 |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_RectPartition_Solve](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#hms_fast_rectpartition_solve) ([FAST_RectPartitionConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast#fast_rectpartitionconfig) *config, size_t size, const [FAST_Rect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-rect) *origin, [FAST_Rect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-rect) *result, size_t *resultSize) | 在指定不透明配置下解决矩形划分问题。函数接收若干个彼此不相交的矩形作为输入，计算出覆盖相同区域的矩形划分方案，并使输出的矩形数量尽可能少。 **说明**： 1. 输入须保证矩形两两不相交（即任意两个矩形满足：![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/h1e2uHLZTaC2ppbki4pkPQ/zh-cn_image_0000002826512105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=C605964DCFE9A8826D31BF0693259C65A9E72F83446E976758A25F37B8BA3B2E) 或 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/wdGBvnGDSJKLHF1L3L63vw/zh-cn_image_0000002798152106.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=81F75EC490AF2559EFE212B3ED720999E6A14E0B6204B0F68DA0C3C1176E7B7B)或![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/Tni9SiMQTq6lRRNYG9InRw/zh-cn_image_0000002797992180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=3479885B75B3423FC279FCF60598A0F14141519564229BA95B7CBF9F8A4F4353)或 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/pzwneRcgSDyEKrc-8mYioQ/zh-cn_image_0000002826632047.png?HW-CC-KV=V1&HW-CC-Date=20261205T121155Z&HW-CC-Expire=31536000000&HW-CC-Sign=396B2ADC49E65F160ECFE85B43182E2BC5EE66802AA5E8A8D714BCEA5F361BD2)）。若输入的矩形不满足上述条件时，函数返回FAST_ERROR_CODE_ILLEGAL_INPUT错误码，表示输入参数非法。 2. 函数能保证输出矩形的数量小于等于输入矩形的数量。 |

#### 开发步骤

1. 在CMake脚本中链接相关动态库。
  ```
  find_library(
      lib_fast_solver
      NAMES fast_solver
  )
  target_link_libraries(entry PRIVATE ${lib_fast_solver})
  ```
2. 调用HMS_FAST_RectPartition_CreateConfig生成矩形划分求解器配置实例（FAST_RectPartitionConfig）。
3. 调用HMS_FAST_RectPartition_SetAlgo设置求解算法为“SweepLineAlgo”（扫描线算法）。
4. 调用HMS_FAST_RectPartition_Solve计算矩形划分方案。
5. 调用HMS_FAST_RectPartition_DestroyConfig销毁矩形划分求解器配置实例。
  ```
  #include <cstdio>
  #include <cstdlib>
  #include "FASTKit/fast_solver_rect_partition.h"
  
  // 定义一个函数来打印矩形
  void print_rect(const FAST_Rect* rect) {
      printf("Rect: left=%d, top=%d, right=%d, bottom=%d\n",
             rect->left, rect->top, rect->right, rect->bottom);
  }
  
  FAST_ErrorCode rect_partition_demo() {
      // 定义输入矩形
      FAST_Rect origin[] = {
          {1, 4, 1, 6},
          {2, 1, 2, 6},
          {3, 1, 3, 3}
      };
      size_t size = sizeof(origin) / sizeof(FAST_Rect);
  
      // 定义输出矩形
      FAST_Rect* result = (FAST_Rect*)malloc(size * sizeof(FAST_Rect));
      size_t result_size = 0;
  
      FAST_RectPartitionConfig* config = nullptr;
      FAST_ErrorCode ret;
  
      do {
          // 创建配置
          ret = HMS_FAST_RectPartition_CreateConfig(&config);
          if (ret != FAST_ERROR_CODE_SUCCESS) {
              printf("Failed to create config: %d\n", ret);
              break;
          }
  
          // 设置算法
          ret = HMS_FAST_RectPartition_SetAlgo(config, "SweepLineAlgo");
          if (ret != FAST_ERROR_CODE_SUCCESS) {
              printf("Failed to set algorithm: %d\n", ret);
              break;
          }
  
          // 计算矩形划分方案
          ret = HMS_FAST_RectPartition_Solve(config, size, origin, result, &result_size);
          if (ret != FAST_ERROR_CODE_SUCCESS) {
              printf("Failed to solve: %d\n", ret);
              break;
          }
  
          // 打印结果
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
  
  
      // 销毁配置
      HMS_FAST_RectPartition_DestroyConfig(config);
  
      // 释放数组
      free(result);
  
      return ret;
  }
  ```

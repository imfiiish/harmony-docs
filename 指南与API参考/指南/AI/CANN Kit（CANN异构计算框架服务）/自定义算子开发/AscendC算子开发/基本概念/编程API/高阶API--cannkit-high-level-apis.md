---
title: "高阶API"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-high-level-apis
fileName: cannkit-high-level-apis
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 自定义算子开发 > AscendC算子开发 > 基本概念 > 编程API"
updated: "2026-11-30 07:04:32"
---
# 高阶API

高阶API一般是基于单核对常见算法的抽象和封装，用于提高编程开发效率，通常会调用多种基础API实现。高阶API当前仅支持Matmul。

如下图所示，实现一个矩阵乘操作，使用基础API需要的步骤较多，需要关注格式转换、数据切分等逻辑；使用高阶API则无需关注这些逻辑，直接传入输入矩阵，调用接口获取输出即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/y8v_bmx4TImgMY1PbPJIvg/zh-cn_image_0000002798153044.png?HW-CC-KV=V1&HW-CC-Date=20261205T121216Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A979944FE7910CF4B07CD69F9CD86A016C960625DDE4B2F45DB193BED006CB6)

注意，在程序中调用高阶API的Tiling接口或者使用高阶API的Tiling结构体参数时，需要引入依赖的头文件，示例如下。

```
#include "register/tilingdata_base.h"
#include "lib/tiling_api.h"
 
namespace optiling {
BEGIN_TILING_DATA_DEF(MatmulCustomTilingData)
TILING_DATA_FIELD_DEF_STRUCT(TCubeTiling, cubeTilingData);
END_TILING_DATA_DEF;
REGISTER_TILING_DATA_CLASS(MatmulCustom, MatmulCustomTilingData);
} // namespace optiling
```

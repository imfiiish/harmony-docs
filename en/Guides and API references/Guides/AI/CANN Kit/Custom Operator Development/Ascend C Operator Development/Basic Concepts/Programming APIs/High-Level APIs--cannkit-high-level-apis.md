---
title: "High-Level APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-high-level-apis
fileName: cannkit-high-level-apis
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Programming APIs"
updated: "2026-12-02 11:46:50"
---
# High-Level APIs

High-level APIs are abstracted and encapsulated based on common algorithms of a single core to improve programming and development efficiency. Generally, multiple basic APIs are called. Currently, high-level APIs support only Matmul.

As shown in the following figure, to implement a matrix multiplication operation, you need to pay attention to the logic such as format conversion and data tiling when using basic APIs. However, when you use high-level APIs, you do not need to pay attention to the logic. Instead, you can directly pass the input matrix and call APIs to obtain the output.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/qGU6KzCzT0eaKVwvhqqgZw/en-us_image_0000002828670535.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=54FE227C0608E4371766CF5581DFC4D1D8D15208607606A090EF12CDA3509511)

Note that the dependent header file needs to be imported when the **Tiling** API of the high-level APIs is called or the **Tiling** structure parameter of the high-level APIs is used in the program. The following is an example:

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

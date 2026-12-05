---
title: "FAST_Rect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--fast-rect
fileName: fast-kit--fast-rect
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# FAST_Rect

#### Overview

This section the data structure of a rectangle. (Coordinate system: The X axis increases from left to right, and the Y axis increases from top to bottom.)

**System capability:** SystemCapability.FAST.Core

**Since:** 6.0.2(22)

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

**Header file:** [fast_solver_rect_partition.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-solver-rect-partition-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t [left](#left) | Left boundary on the X-axis (![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/X-EDLt9eQnGAypmtwaJsPA/en-us_image_0000002800112012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=A72CBFA28DF450407BCBB9F9F44C82522FDCC332967B246882D33E69903F6921)). |
| int32_t [top](#top) | Upper boundary on the Y-axis (![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/nfOxyXVzR4mAQkPGA0tytQ/en-us_image_0000002828551901.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=655CD56B9E7C26DE633C34A567B3D5E702AA7790905A16E4A45F07A43CAC8AEB)). |
| int32_t [right](#right) | Right boundary on the X-axis (![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/FaLM1aZ6Qf-i6O-TnKO5Dw/en-us_image_0000002800112012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD73C28C1A6EE2C81124B77431FE07EB6121003F7BB5BC3BA9B8F3223F39037B)). |
| int32_t [bottom](#bottom) | Bottom boundary on the Y-axis (![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/AdTRlNwiRkmd65C3tUsksA/en-us_image_0000002828551901.png?HW-CC-KV=V1&HW-CC-Date=20261205T130607Z&HW-CC-Expire=31536000000&HW-CC-Sign=43B141B3ACC72531458C09A0E358F01C8A73AE7E6EC6A675F9B8F556C73E8D49)). |

#### Struct Member Variable Description

#### bottom

```
int32_t FAST_Rect::bottom
```

**Description**

Bottom boundary on the Y-axis.

#### left

```
int32_t FAST_Rect::left
```

**Description**

Left boundary on the X-axis.

#### right

```
int32_t FAST_Rect::right
```

**Description**

Right boundary on the X-axis.

#### top

```
int32_t FAST_Rect::top
```

**Description**

Top boundary on the Y-axis.

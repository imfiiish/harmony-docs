---
title: "FAST_Rect"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit--fast-rect
fileName: fast-kit--fast-rect
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > FAST Kit（算法加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:26:38"
---
# FAST_Rect

#### 概述

定义矩形的数据结构（坐标系说明：X轴从左到右递增，Y轴从上到下递增）。

**系统能力：** SystemCapability.FAST.Core

**起始版本：** 6.0.2(22)

**相关模块：** [FAST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast)

**所在头文件：** [fast_solver_rect_partition.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fast-kit-fast-solver-rect-partition-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t [left](#left) | 横坐标左边界（![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/h-EOEBATReGikv0BfzxlUg/zh-cn_image_0000002797994552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121254Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CB7630ECF4C5E5530E28EAE003EAA4E54572B37AAFCFD6D65BCEF2EC354D046)）。 |
| int32_t [top](#top) | 纵坐标上边界（![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/kdq24o71SemZb_9PsntZpw/zh-cn_image_0000002826634421.png?HW-CC-KV=V1&HW-CC-Date=20261205T121254Z&HW-CC-Expire=31536000000&HW-CC-Sign=727F92AE025B1202688D3AA5FC4ABEDFC028BAF9832C615CC505C7CFC17A2C3C)）。 |
| int32_t [right](#right) | 横坐标右边界（![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/l2HtYOupTS2TIq-yAjee0A/zh-cn_image_0000002797994552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121254Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA6C2F5083950A235CF444FAFA48EF56D7607C941D2010A070FA8C0608E45717)）。 |
| int32_t [bottom](#bottom) | 纵坐标下边界（![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/t-83kqLpRfCyLg3E9rG5-A/zh-cn_image_0000002826634421.png?HW-CC-KV=V1&HW-CC-Date=20261205T121254Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF63A185C9B4181C49953390458F3BF49B24DD8563F136929573F49874B1A599)）。 |

#### 结构体成员变量说明

#### bottom

```
int32_t FAST_Rect::bottom
```

**描述**

纵坐标下边界。

#### left

```
int32_t FAST_Rect::left
```

**描述**

横坐标左边界。

#### right

```
int32_t FAST_Rect::right
```

**描述**

横坐标右边界。

#### top

```
int32_t FAST_Rect::top
```

**描述**

纵坐标上边界。

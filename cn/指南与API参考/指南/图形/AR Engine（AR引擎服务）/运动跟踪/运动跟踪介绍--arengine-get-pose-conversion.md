---
title: "运动跟踪介绍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arengine-get-pose-conversion
fileName: arengine-get-pose-conversion
lang: cn
section: "指南与API参考 > 指南 > 图形 > AR Engine（AR引擎服务） > 运动跟踪"
updated: "2026-11-30 07:04:53"
---
# 运动跟踪介绍

AR Engine通过获取终端设备摄像头数据，结合图像特征和惯性传感器（IMU），计算设备位置（沿x、y、z轴方向位移）和姿态（绕x、y、z轴旋转），实现6自由度（6DoF）运动跟踪能力。

设备位姿描述了物体在真实世界中的位置和朝向。通过AR Engine，开发者可以实时获取设备在空间中任意时刻的位姿。

**图1** 6DoF运动跟踪能力示意图（红色线代表设备运动方向）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/BmA331qzSCCo-dQreUsuTQ/zh-cn_image_0000002826632271.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BB2FB283A760C980CB314F9D38F5DD2E9C5B4F64F966D144D9B879A37236252)

#### 世界坐标系与位姿示意

设备位姿一般在世界坐标系下进行表示。世界坐标系描述了真实物理空间中物体的绝对位置，其正方向如图2所示。

**图2** 世界坐标系示意图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/uWkMyZcNQVm8dZHLImCqmg/zh-cn_image_0000002826512331.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=7809D591F1C433D6FA2E6C6C417CF4BB8DB24D07BE151B956913299A7DFC9065)

AR Engine会自动完成世界坐标系初始化。

在AR Engine中，设备位姿由一个7维向量描述，包括旋转量![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/s19rW3cZTD2qtanOaeagIg/zh-cn_image_0000002798152334.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=785E103FDB23F3029AC1A7E322E9538F0B55970F549C1CBFEB4D80EE6A4F6C22)和位移量![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/EYsgGHt0T6mpRHyePA8VLw/zh-cn_image_0000002797992406.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=DADC436149A50485DC9E41A05983D78100B1806253CAB24D24C9AD5D73F7CDDB)。其中旋转量![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/B8EUqsQCQjuulC35Dy-wGQ/zh-cn_image_0000002826632273.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DFA810A2CEF3EAF9230A67D14487BDFA1C1B69991EE026591C4A01DA617581D)是一组四元数，描述了设备相对于坐标原点的旋转状态；位移量![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/SLohYmckTWSAwOPQiF9gIw/zh-cn_image_0000002826512333.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DA38092264148A9371444CA8070CFDC775137AD9E9FF0DE76BD321D656045D1)是一组三维向量，描述了设备相对于坐标原点的平移状态，如下图所示。

**图3** 设备位姿的旋转和平移变化示意图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/FD7_ftBBT1mUAfdpHtWXrA/zh-cn_image_0000002798152336.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABB7369F435D10A7D0DE2AB3DD59DFE1739D8C41C203F5BAFBBF2D8359446C2D)

通过旋转分量和平移分量，可以描述设备在空间中任意时刻的位姿状态。

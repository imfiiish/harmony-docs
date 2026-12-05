---
title: "命中检测介绍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arengine-arworld-conversion
fileName: arengine-arworld-conversion
lang: cn
section: "指南与API参考 > 指南 > 图形 > AR Engine（AR引擎服务） > 命中检测"
updated: "2026-11-30 07:04:53"
---
# 命中检测介绍

AR Engine通过命中检测（Hit Testing）技术，将终端设备屏幕上的兴趣点映射为现实环境中的兴趣点。命中检测以现实环境中的兴趣点为源，发出一条射线连接到摄像头所在位置，返回射线与平面、稀疏点云、Mesh的交点。

用户可以在平面上放置虚拟物体，实现虚拟和现实的融合。

通过命中检测能力，用户可以点击终端设备屏幕，在现实世界中放置虚拟物体，用于虚拟家具试用等，实现虚拟与现实世界融合。

**图1** 命中检测示意图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/Up7DvL6sRcmRO7SiUIw93w/zh-cn_image_0000002826632275.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7DD9EC76D63F67C9524DB2A25AFE55522C41E483765D7BF681EBF6E8B0876E6)

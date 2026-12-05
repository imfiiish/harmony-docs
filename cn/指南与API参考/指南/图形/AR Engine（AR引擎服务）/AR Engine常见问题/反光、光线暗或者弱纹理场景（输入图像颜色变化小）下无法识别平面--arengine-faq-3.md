---
title: "反光、光线暗或者弱纹理场景（输入图像颜色变化小）下无法识别平面"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arengine-faq-3
fileName: arengine-faq-3
lang: cn
section: "指南与API参考 > 指南 > 图形 > AR Engine（AR引擎服务） > AR Engine常见问题"
updated: "2026-11-30 07:04:57"
---
# 反光、光线暗或者弱纹理场景（输入图像颜色变化小）下无法识别平面

#### 现象描述

使用环境跟踪能力时，如果输入图像中有反光、光线暗、有弱纹理（输入图像颜色变化小），识别到的点云数量会变少甚至没有，出平面时间也会变长或无法生成平面。

1. 反光：镜面，光滑的大理石地板等
  **图1** 镜面
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/3D3LgcBLTPWn9Fo-5ve_xg/zh-cn_image_0000002797992414.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF9A3F506744866CB49101C457E9BEE5B6D2F3274A92598178F8E65F7FB574EE)
2. 光线暗：夜晚的路面或摄像头遮挡等。
  **图2** 夜晚的路面
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/7eSkXjt4S66dqU29KKY-VQ/zh-cn_image_0000002826632281.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1C509EDE2FEB4C35CB553009A0EDA94C5C4559BB9DAF69A80F86B3DCD6F0F52)
3. 弱纹理：如单色柜子、单色桌面和墙面等。
  **图3** 墙面
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/Yx8y8HLNQSG9p0Dsx61BXA/zh-cn_image_0000002826512341.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA9047E46614E95646A8E9485597AF32FF6710BBD7B0F1A700BF12BE8FA8D9B2)
  **图4** 纯色的桌面
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/w2kMGsd5Rhyxs7F75zj5JQ/zh-cn_image_0000002798152344.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=38F29614DF0E774D7251F6BF4AD9D42262976710E3514C0AB4FB74B301A06858)

#### 可能原因

AR Engine通过输入的图像数据进行平面上特征点的计算，如果输入图像数据中存在反光、光线暗和弱纹理，AR Engine计算后只能得到很少的点，而平面根据识别到的点云生成，因此会导致平面出现缓慢或无法出现的现象。

#### 处理步骤

建议应用在持续无法获取点云或平面数据时，提示用户移动相机，避免画面中持续出现反光、光线暗或弱纹理。

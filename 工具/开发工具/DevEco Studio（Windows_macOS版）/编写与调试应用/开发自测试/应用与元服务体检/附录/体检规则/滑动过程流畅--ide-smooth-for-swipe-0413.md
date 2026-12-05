---
title: "滑动过程流畅"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-smooth-for-swipe-0413
fileName: ide-smooth-for-swipe-0413
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检 > 附录 > 体检规则"
updated: "2026-11-28 01:34:41"
---
# 滑动过程流畅

#### 规则详情

应用的滑动过程卡顿率≤5ms/s；满帧30FPS的游戏类、地图类和视频类的应用帧率应≥29FPS。

#### 检测逻辑

- 开始时间：以APP_LIST_FLING滑动泳道为例，泳道的起点（如图标记1）。
- 结束时间：以APP_LIST_FLING滑动泳道为例，泳道的终点（如图标记2）。
  其他滑动泳道标记如下：
  H:APP_SWIPER_SCROLL
  H:WEB_LIST_FLING

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/Rwk50e-OS3KvLP98b79SEQ/zh-cn_image_0000002793022476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAB91D89ECCDEC47411CA8A7DE032178B0A6A952E332DABF7B0C4647919FB6FB)

- 查找滑动泳道：H:APP_LIST_FLING，如果是web页面，找H:WEB_LIST_FLING。
- 刷新率：查找关键词H:RSHardwareThread::CommitAndReleaseLayers rate，如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/pORMrEolT8ijca31jzrweQ/zh-cn_image_0000002821742425.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BA06E771422948F7C40C229AA0FFAA4DDCB69A638F2FBFD4779124E33E21629)
- 每帧标准时长(ms)：1000ms/刷新率。
  总时长(s)：在以上泳道时间范围内，总时长 =【最后一个“H:Waiting for Present Fence xxxx” 时间（如图标记2）】 - 【第一个“H:Waiting for Present Fence xxxx” 时间（如图标记1）】。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/w5LACltvQp6pxdBv8gFcYw/zh-cn_image_0000002821822417.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0BD961FF6D3058A9F3D34C24E3B2F5042DC208E15A868079E0AFD75E98DAB6F)
- 实际每帧时长：【下一个H:Waiting for Present Fence xxxx的起始时间（如图标记2）】 - 【当前H:Waiting for Present Fence xxxx的起始时间（如图标记1）】。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/e3BoKWTwTr-WIU_bt7q8og/zh-cn_image_0000002821822419.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3DBEC345776DFAC7DB7E516A29FE13DB9A01EFF8FDD59C6C9C90545D31D690D)
  每帧丢帧时间(ms)：max（【Waiting for Present Fence实际时长(ms)】- 【每帧时长(ms)】 * 1.5 , 0）；即每帧耗时大于标准耗时1.5倍时则判定为丢帧。

#### 计算逻辑

卡顿率(即流畅度) = 【每帧丢帧时间累计总和(ms)】/ 总时长(s)，须小于等于5ms/s。

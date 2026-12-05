---
title: "滑动操作响应快"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-quick-response-for-swipe-0405
fileName: ide-quick-response-for-swipe-0405
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检 > 附录 > 体检规则"
updated: "2026-11-28 01:34:40"
---
# 滑动操作响应快

#### 规则详情

应用内滑动操作响应时延应≤80ms；时间起点：手指滑动；时间终点：界面发生变化。

#### 检测逻辑

- 开始时间：滑动开始点，Y坐标开始变化的第一个点，如图标记1；关键字：H:DispatchTouchEvent，其中type=2。
- 结束时间：滑动泳道H:APP_LIST_FLING的开始点，如图标记2。
  如图展示的是H:APP_LIST_FLING泳道，其他滑动类泳道标记如下：
  H:APP_SWIPER_SCROLL
  H:APP_TABS_SCROLL
  H:WEB_LIST_FLING
- 备注：由于trace的响应时延小于用户实际感知的时延，所以目前滑动类算法会补偿30ms。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/tF521ZcjQfu8xQdE9hwz_g/zh-cn_image_0000002792863948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C9677B2B188B9C0096508DCB5588F4FC0EDE862D74248A629DBB88C22B80D9C)

#### 计算逻辑

时延=结束时间-开始时间，小于等于80ms。

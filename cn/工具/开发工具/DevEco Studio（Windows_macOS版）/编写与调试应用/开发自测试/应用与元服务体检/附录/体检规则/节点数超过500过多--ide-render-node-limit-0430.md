---
title: "节点数超过500过多"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-render-node-limit-0430
fileName: ide-render-node-limit-0430
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检 > 附录 > 体检规则"
updated: "2026-11-28 01:34:47"
---
# 节点数超过500过多

如果使用DevEco Studio 6.0.1 Beta1以下版本，规则名称为：图形渲染服务处理节点数小于500。

#### 规则详情

后端Render Server在每帧数据里处理的节点数不应该超过500，否则会造成CPU使用过高，引发帧时延过高，从而导致丢帧。

#### 检测逻辑

- 打开滑动或者点击操作对应的trace。
  - 滑动场景查找滑动泳道：
    H:APP_LIST_FLING
    H:APP_SWIPER_SCROLL
    H:WEB_LIST_FLING
  - 点击转场场景查找泳道：
    H:ABILITY_OR_PAGE_SWITCH
    H:APP_TRANSITION_FROM_OTHER_APP
    H:APP_TRANSITION_TO_OTHER_APP
    H:APP_SWIPER_NO_ANIMATION_SWITCH
    H:APP_TABS_NO_ANIMATION_SWITCH
    H:APP_TABS_FLING
- 以H:APP_LIST_FLING泳道为例，如下图：
  在泳道时序范围内，每一个RenderFrame为一帧，找到这一帧所有的ProcessedNodes字段，提取节点数累加求和（每一帧可能对应多个ProcessedNodes，所以需要累加求和），即每帧渲染的节点数 = Σ ProcessedNodes。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/fY78vc4xRpa9I3-lVCthkw/zh-cn_image_0000002821743669.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD72DEDFCAF1B41C9EDDA7407CC4AD0A345837CABA1DF02C4272B1E1459DFEA2)

#### 计算逻辑

每帧渲染的节点数小于等于500。

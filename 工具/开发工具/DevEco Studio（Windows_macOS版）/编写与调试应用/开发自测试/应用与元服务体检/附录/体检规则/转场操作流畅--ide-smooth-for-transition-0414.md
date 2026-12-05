---
title: "转场操作流畅"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-smooth-for-transition-0414
fileName: ide-smooth-for-transition-0414
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检 > 附录 > 体检规则"
updated: "2026-11-28 01:34:43"
---
# 转场操作流畅

#### 规则详情

应用内转场过程卡顿率≤0ms/s；滑动过程卡顿率：动效时间内累计丢帧时间/动效时长。

#### 检测逻辑

- 开始时间：以ABILITY_OR_PAGE_SWITCH转场泳道为例，泳道的起点（如图标记1）。
- 结束时间：以ABILITY_OR_PAGE_SWITCH转场泳道为例，泳道的终点（如图标记2）。
  其他转场泳道标记如下：
  H:APP_TRANSITION_FROM_OTHER_APP
  H:APP_TRANSITION_TO_OTHER_APP
  H:APP_SWIPER_NO_ANIMATION_SWITCH
  H:APP_TABS_NO_ANIMATION_SWITCH
  H:APP_TABS_FLING

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/REoYHX05RPqMwFySTs2oOw/zh-cn_image_0000002792863232.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=54BC8C113B523C111F40BE52AAC23BA1EBDA8CC29DFC92E61BF62DCB711C933B)

- 总时长(s)：【最后一个“H:Waiting for Present Fence xxxx” 时间（如图标记2）】 - 【第一个“H:Waiting for Present Fence xxxx” 时间（如图标记1）】。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/7tHZisTXQoKXMbJdosEMCA/zh-cn_image_0000002793023198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E7846BD99AE1415946F815449591A1D8F228F360E0D3D8FC48014F08D2C93AD)

- 每帧时长(ms)：1000ms / 刷新率。
- 刷新率：在泳道范围内查找关键词H:RSHardwareThread::CommitAndReleaseLayers rate，如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/obKB7M95QDuh_bOb2DS_3Q/zh-cn_image_0000002821823143.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=46700C71DF7C75241BD41B90B6B729D8C684DCFD8C10751FF598BA4EDC671E08)

- 每帧渲染实际耗时(ms)：【下一个H:Waiting for Present Fence xxxx的起始时间】 - 【当前H:Waiting for Present Fence xxxx的起始时间】如下图 【标记2 - 标记1】。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/jDmA_pdEQzeacFKuJC2-cQ/zh-cn_image_0000002821823147.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=C94315B15C8331E2A5DECF15C59BE31B5181075BA9A249A9A3FA1B87D351BD56)

- 每帧丢帧时间(ms)：max（【每帧渲染实际耗时(ms)】- 【每帧时长(ms)】 * 1.5, 0）；即每帧耗时大于标准耗时1.5倍时则判定为丢帧。

#### 计算逻辑

卡顿率=所有【每帧丢帧时间(ms)】/ 总时长(s)，卡顿率小于等于0ms/s。

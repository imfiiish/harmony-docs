---
title: "上架预检执行多个小时是否正常"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-quality-test-5
fileName: faqs-quality-test-5
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 上架预检"
updated: "2026-10-27 03:15:28"
---
# 上架预检执行多个小时是否正常

#### 问题现象

DevEco Testing执行上架预检，执行多个小时还没结束，是否正常？

#### 解决方案

上架预检任务模式分为自定义预检和综合预检。

1. 自定义预检：可使用默认配置项，也可以自行配置时长，然后根据选择时长可以估算大概时长。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/wrbG46FNQG2xQxXKpDY_OQ/zh-cn_image_0000002658922471.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=99C3550C5D75B76F775E9E09060F8E8421BE778AC0696B8BE4165A301F8AC0A3)
2. 综合预检：综合预检的测试时长是系统配置好的，会跟随应用市场的推荐策略而更新。各检测项测试时长可参考：上架预检->应用上架预检->测试指南（文档可能会更新，以当前版本为准）。根据测试指南中的各项检测时间估算大概时长。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/M1rYUIzpRvurBWAAh00O6Q/zh-cn_image_0000002658802523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBC4F90B5FA981F8F33557041AD8BE443D054D00627D0CD8F4D7D9CC54AE2190)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/XFVJca1vQkKvdglGt1F38A/zh-cn_image_0000002628403254.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C2F08406681187A27240333C53AB582DB68970F2DF7142DE00511E9AA1D5F15)

综上所述，执行多个小时属于正常情况。

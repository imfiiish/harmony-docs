---
title: "执行二进制优化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-binary-optimization-execution-0000002343110260
fileName: games-binary-optimization-execution-0000002343110260
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 二进制优化服务"
updated: "2026-10-26 08:58:39"
---
# 执行二进制优化

1. 调用获取Token接口。
2. （可选）首次优化，或本次游戏版本较上次版本的改动较大时，调用获取文件上传地址接口获取profile文件的上传地址，并根据上传地址调用上传单个文件接口上传profile文件。
3. 调用提交优化任务接口。
  - 首次优化，或本次游戏版本较上次版本的改动较大
    调用接口携带[提交插桩任务](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-binary-optimization-submit-pile-task-0000002374241876)接口传入的原始so文件，同时上传本次游戏版本重新采集的profile文件。
  - 本次游戏版本较上次版本的改动较小，本次优化将使用最近大版本优化的profile文件，您需要携带如下文件调用接口：
    - 携带原始so文件的objectId。
    - 携带最近大版本优化profile文件的objectId或最近大版本优化调用获取优化结果接口返回的fdata文件的objectId。
4. 调用获取优化结果接口返回本次优化过程中产生的fdata文件和优化后的so文件。
5. 将优化后的so文件替换原始包中的原始so文件，并重新打包和签名，再使用优化后的安装包进行测试及验证收益。

release so经过二进制优化后，部分函数的位置可能发生变化，如果现网出现问题需要定位，您需要进行堆栈恢复，可以对release so对应的debug so进行二进制优化后，再继续问题定位。详情请参见[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-binary-optimization-faq-0000002377194865)。

|  |  |
| --- | --- |
| 首次优化，或本次游戏版本较上次版本的改动较大 | 本次游戏版本较上次版本的改动较小 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/S507xyX2Shy1PjjXtgtdYA/zh-cn_image_0000002374979042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=078AE8D8CBABA408E9310532E8775D17DBC927F405B50BD7C89C7DBD2F3F0AB5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/-BWwwS3uRiuwV4D5hcVMTg/zh-cn_image_0000002374819194.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D1D5CC249F32C830938ADCEB635C0BB19D48DDE031157476D35C4B0B5A9984B) |

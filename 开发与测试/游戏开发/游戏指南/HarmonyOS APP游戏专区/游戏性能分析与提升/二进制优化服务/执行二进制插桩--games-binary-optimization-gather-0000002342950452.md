---
title: "执行二进制插桩"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-binary-optimization-gather-0000002342950452
fileName: games-binary-optimization-gather-0000002342950452
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 二进制优化服务"
updated: "2026-10-26 08:58:35"
---
# 执行二进制插桩

若本次游戏版本较上次版本的改动较小，可跳过二进制插桩及采集profile数据操作 。

#### 前提条件

已[准备原始so文件](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gams-binary-optimization-files-0000002377028341#section10129192418372)。

#### 开发步骤

1. 调用获取Token接口。
2. 调用获取文件上传地址接口获取原始so文件的上传地址，并根据上传地址调用上传单个文件接口上传原始so文件。
3. 调用提交插桩任务接口执行二进制插桩操作。
4. 调用获取插桩结果接口返回插桩so文件。
5. 将插桩so文件替换手机上安装后的原始so文件，替换后还需要重新打包和签名。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/7Rc_aD3sTuuQxX5QD4Y5dg/zh-cn_image_0000002374979038.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=D94016BDE24986509C9267F0426B97297A6C12A929B30C4213A86D40A69861A0)

---
title: "编译报错daemon connections达到上限"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-216
fileName: faqs-compiling-and-building-216
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:16"
---
# 编译报错daemon connections达到上限

#### 问题现象

项目编译构建报错，报错信息如下：

```
hvigor ERROR: hvigor daemon: The number of hvigor daemon connections has reached the upper limit, this socket will be disconnect. Please wait for one of the connections to be disconnected and then try again.
```

#### 背景知识

[守护进程](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-daemon)是在后台持续运行的非交互式程序。Hvigor守护进程是一个持续存在的后台进程，可以减少运行构建所需的时间。

#### 问题定位

根据报错提示，Hvigor守护进程连接数已达到上限，使用hvigorw --status-daemon命令查看开启的Hvigor守护进程数量。

#### 分析结论

正在运行的守护进程同时最多开启8个，处于运行或忙状态的守护进程最多开启6个。如果开启的数量多于上述数量，则会报错守护进程连接数达到上限。

#### 修改建议

取消使用守护进程，在IDE的设置中，点击File > Settings > Build, Execution, Deployment > Build Tools > Hvigor，取消勾选字段Enable the Daemon for tasks。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/5ag6OPGGQHCD0bOrDhOZfQ/zh-cn_image_0000002628409286.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=571A57760273AF70EE54639A3A8B2B5209905B6B19BF7251C7D08A253977BEB0)

#### 常见FAQ

Q：热部署没成功就点击运行，会报如下错误：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/Z2vgIQE-S7efPRkA2HvVMw/zh-cn_image_0000002658808557.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2BB4AB6046122BE79F013A8E9368E0AAD8E55592B4E099597E17EE640436210)

这种报错除了重启IDE还能怎么解决？

A：根据报错内容，正在运行的[守护进程状态](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-daemon#section13943113123411)为busy，上次的构建还未完成。此时可以先用--stop-daemon参数[停止守护进程](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-daemon#section298519112359)，然后用--no-daemon参数在重新运行时[禁用守护进程](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-daemon#section16318421606)。也可以按报错提示直接删除对应文件重新运行。

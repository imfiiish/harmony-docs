---
title: "一键编译打包所有product"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-211
fileName: faqs-compiling-and-building-211
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:16"
---
# 一键编译打包所有product

#### 问题现象

当项目包含多个product时，如何实现一键批量编译打包？目前只能逐个product进行编译打包，效率较低。

#### 背景知识

[hvigorw](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-commandline#section16300629103)作为Hvigor的wrapper包装工具，支持自动安装Hvigor构建工具和相关插件依赖，以及执行Hvigor构建命令。

编译构建参数详情见[编译构建](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-commandline#section9580122622012)。

#### 解决方案

通过hvigorw命令实现一键编译打包所有product。对应的命令行如下（这里的default、default1、default2替换为对应的product，如有更多product，可按相同格式追加命令）：

```
hvigorw -p product=default -p buildMode=release assembleApp; hvigorw -p product=default1 -p buildMode=release assembleApp; hvigorw -p product=default2 -p buildMode=release assembleApp;
```

DevEco Studio配置的详细步骤如下：

1. 编辑配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/CuIF396iQwqW8tDiElVtYA/zh-cn_image_0000002658928501.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=596C48ACD986573B06EACAA7ABC9886960AC7A2130767773F2B2693BD6AED758)
2. 点击加号创建Shell Script。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/KbtnmugPSmajyHiA49B5ew/zh-cn_image_0000002628409282.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACFA02E6A5DABD6AAE3655A71BA885545D501BA5306A5F258F8E026F8B191975)
3. 选择Script text，将命令写入，多个命令用分号隔开。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/5J_5ARE8SBGI1hpmcvXJeA/zh-cn_image_0000002658808553.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D39EEF08BBACDC30014741325B1B92B4934684056789FF02745176ABF6D217A)
4. 切换创建的脚本，执行。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/KGx4HKV-QKC5RYhw2f5fMg/zh-cn_image_0000002628569178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AEA0D2A96C8E7737BFB19032320BDC18934488593365814D495AF18CA2E38D0)

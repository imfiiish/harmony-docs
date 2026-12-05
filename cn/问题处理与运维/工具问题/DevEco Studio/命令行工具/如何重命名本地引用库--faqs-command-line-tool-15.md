---
title: "如何重命名本地引用库"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-command-line-tool-15
fileName: faqs-command-line-tool-15
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 命令行工具"
updated: "2026-10-27 03:14:48"
---
# 如何重命名本地引用库

#### 问题现象

DevEco Studio升级到最新的release版本以后，添加本地的依赖重命名报错，有没有对本地引用库进行重命名的方法。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/BActxGGsSAGbKiFPe_3T8g/zh-cn_image_0000002658928871.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=84651B53ED237AFB6DD05271AEE3109AE165EE5FF5F2169E55F0F503CB1081A6)

#### 背景知识

升级到DevEco Studio Beta1（5.0.3.800）及以上版本，新建工程的工程级build-profile.json5里[strictMode](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section13181758123312)下的useNormalizedOHMUrl字段默认为true，不允许通过相对路径跨模块或绝对路径导入文件，oh-package.json5中依赖的包使用的别名需要和依赖包的oh-package.json5的name保持一致。

#### 解决方案

对本地引用库进行重命名，需确保oh-package.json5中依赖的包使用的别名和依赖包的oh-package.json5的name保持一致，否则编译会报错，具体的适配指导请参考[变更说明](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/ide-changelog-500-release#section1130320228353)。

错误示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/V5zddT-SSd2_v7cf272FRA/zh-cn_image_0000002628409656.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2998096010759B0895A2A2C43058F7C56B3941E8587BAA002CE98BADEAC90336)

图左框选内容为oh-package.json5中依赖的包使用的别名，图右框选内容为依赖包的oh-package.json5的name，两者不一致会有报错，若涉及重命名，需同步修改两处并保持名称一致。

正确示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/bI02TsEXSjqy0zfasHyK-Q/zh-cn_image_0000002658808919.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C79B8F45E7E755C89AB66FCD5197036925626F1A17A4B4489B5397DAF3CB9A93)

对本地引用库进行重命名时，同步修改oh-package.json5中依赖的包使用的别名和依赖包的oh-package.json5的name，使其保持一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/F-6z3UppRBCc2yxUqus-OQ/zh-cn_image_0000002628569548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDE22207F3680C8E1DEFE5863E577F42F01472ACCE87490F7AFD91323C3EC11B)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/mi21BiIBQMyvziJn3MDlvg/zh-cn_image_0000002658928873.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F863F0CC05CBE0372B3BE9429E340A0DF4C7A4BDDB90F6EF270FF81A717C9C1E)

在相关引用处，将导入的库名调整为重命名后的名称。

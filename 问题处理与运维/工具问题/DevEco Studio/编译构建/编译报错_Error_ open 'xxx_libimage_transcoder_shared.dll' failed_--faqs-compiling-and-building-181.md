---
title: "编译报错'Error: open 'xxx\libimage_transcoder_shared.dll' failed'"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-181
fileName: faqs-compiling-and-building-181
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:13"
---
# 编译报错"Error: open 'xxx\libimage_transcoder_shared.dll' failed"

**问题现象**

Windows下编译工程出现错误，提示“Error: open 'xxx\deveco-studio\sdk\default\hms\toolchains\lib\libimage_transcoder_shared.dll' failed”，加载dll失败。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/H3XXRH6CRRKWEEkkZXZhlA/zh-cn_image_0000002624638562.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E222397B678198A96750E92837FFC899A2E63A5B08AE5DEB419D382E100463C)

**可能原因**

1、系统在环境变量中找不到libimage_transcoder_shared.dll及其依赖的第三方库路径。

2、用户环境变量或系统环境变量中的某些路径包含权限受限或损坏的文件，这些文件无法被正常访问。如果这些路径在环境变量中的顺序排在libimage_transcoder_shared.dll之前，系统在加载 DLL 时会按顺序搜索环境变量，并首先访问这些出错的文件。

例如，用户环境变量中包含%USERPROFILE%\AppData\Local\Microsoft\WindowsApps。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/1U6lhuCuRmqGqP8c-ZKEWQ/zh-cn_image_0000002654837967.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=3515C46FBDDF50BEE982AC3BB15DD9C28B1425ABFF3AC7AAB193205193506E1A)

该路径的文件无法访问。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/SOamCwfERhSij7IL4XhleQ/zh-cn_image_0000002624478656.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1788E126F5894216BDC1D741EAA265751D8886893DEF6B3330C460FD4701630)

**解决措施**

1、将报错的路径xxx\deveco-studio\sdk\default\hms\toolchains\lib和xxx\deveco-studio\sdk\default\openharmony\previewer\common\bin手动添加到系统环境变量的最前面。

2、检查用户环境变量和系统环境变量中的所有路径，确保这些路径下的文件均可访问。可以通过尝试修改文件（如覆盖、压缩等）来观察是否有报错。将无法访问的路径从环境变量中删除。

---
title: "数据备份"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-data-backup
fileName: ide-ohpm-repo-data-backup
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 附录"
updated: "2026-11-28 01:34:42"
---
# 数据备份

数据迁移或者版本升级之前请务必进行数据备份，以免重要数据丢失，无法回滚。备份的内容包括**ohpm-repo**中**<deploy_root**>部署根目录内的数据、db元数据以及store三方包数据。

#### 备份deploy_root部署根目录

<deploy_root>：ohpm-repo部署根目录，默认的路径为：

- windows系统：~/AppData/Roaming/Huawei/ohpm-repo
- 其他操作系统：~/ohpm-repo

ohpm-repo在版本1.1.0之前不支持配置<deploy_root>，都采用默认值，若您的ohpm-repo支持且配置了<deploy_root>，请找到对应目录，并使用常用的压缩工具打包备份该目录。

如果配置文件中db，storage，logs和uplink的存储路径可配置，且存储位置不在ohpm-repo部署根目录<deploy_root>中，请找到对应目录进行数据备份。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/gIMQ-YA_TJOYbIb4zFkblg/zh-cn_image_0000002821823517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=58FFAD7F98410A54048CB81C8A58FB212397799EBDBB28844D360564B109DBEF)

#### 备份<包存储目录>和<mysql>

如果您使用的是本地存储（配置文件中db为filedb本地存储，store为fs本地存储），在备份<deploy_root>时已经完成db和store的备份，请忽略该步骤。

- 如果您的配置项db使用了mysql存储，请根据配置的数据库名，备份结构和数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/kkHbpNHSTIG-MjQi28Kh0Q/zh-cn_image_0000002821823513.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=D83A8125FB48FE0ECEEF194205D14E08F52B4351B7A7680A1FD69A76FE220397)

- 如果您的配置项store使用了Sftp存储或自定义存储插件存储，请根据配置的存储目录，进行备份（图片以sftp存储举例）
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/C47yXSdwQVyex035XI1g6A/zh-cn_image_0000002792863596.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=89D7E421B455DACA0614EE14F8F4A6F2A53AA78822E62B9C81542EBEB1B6ADE4)

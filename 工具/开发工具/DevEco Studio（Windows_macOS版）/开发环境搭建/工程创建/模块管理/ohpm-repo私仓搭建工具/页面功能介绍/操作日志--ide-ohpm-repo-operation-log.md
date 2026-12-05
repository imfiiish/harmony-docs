---
title: "操作日志"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-operation-log
fileName: ide-ohpm-repo-operation-log
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 页面功能介绍"
updated: "2026-11-28 01:34:45"
---
# 操作日志

操作日志界面显示用户通过ohpm-repo管理界面进行的所有操作，以及通过ohpm命令行工具执行publish，unpublish和dist-tags等相关命令所记录的日志。操作日志界面分为两个部分：第一部分为筛选条件，第二部分是展示符合筛选条件的数据。

操作日志的数据每隔一天会定时清除，默认保留100天内的操作日志数据，数据保留时间可通过config.yaml中配置项[operation_log_retention](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#li38847353322)设定。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/CdE206xeTq6zXIpz8sO2zQ/zh-cn_image_0000002793023496.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FBFF654ECE9D4C0D7843929190E66830EB213EDD69DC30D3915909BE308A9C7)

数据筛选：操作日志的数据筛选类别有五类，分别为：用户类型，事件类型，操作类型，操作时间区间和操作对象的用户名。

- 用户类型：分为系统管理员用户和普通用户，当选中普通用户时，只会显示普通用户的操作日志信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/CQ4Vn26tSJiLdHkJDp8aaA/zh-cn_image_0000002821823447.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=054C58555393CDF1E5583C05C4A348C1864932ECD055EB7886DB47100EFB325B)
- 事件类型：六种事件类型包括用户管理、仓库管理、包权限管理、认证管理、组织管理、系统设置。通过选择事件类型进行日志的筛选。
  - 例如当事件类型选择用户管理中的新增用户时，操作日志界面仅显示事件类型为新增用户的日志信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/R4NdYlmcRSSXJro1eWAWKg/zh-cn_image_0000002821743431.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=A72E39150B328942266346ABA3DEEBD715EF065FCC29A39E1F42FE097EEBF808)
  - 事件类型具体内容见下表：当选择一级事件类型时，将自动包含所有二级事件类型和三级事件类型；当选择二级事件类型时，自动包含所有三级事件类型。
    | 一级事件类型 | 二级事件类型 | 三级事件类型 |
    | --- | --- | --- |
    | 用户管理 | 新增用户 | - |
    | 编辑用户 |  |  |
    | 删除用户 | - |  |
    | 修改用户角色 | - |  |
    | 重置用户密码 | - |  |
    | 仓库管理 | 管理仓库 | 新增仓库 |
    | 删除仓库 |  |  |
    | 更新代码仓 |  |  |
    | 上架资源包 |  |  |
    | 批量上架资源包 |  |  |
    | 下架资源包 |  |  |
    | 批量下架资源包 |  |  |
    | uplink | 更新Uplink代理 |  |
    | 添加Uplink |  |  |
    | 修改Uplink |  |  |
    | 删除Uplink |  |  |
    | tag | 增加Tag |  |
    | 更新Tag |  |  |
    | 删除Tag |  |  |
    | 权限管理 | 编辑包可见性 |  |
    | 新增包白名单用户 |  |  |
    | 删除包白名单用户 |  |  |
    | 包权限管理 | 新增包所有者 | - |
    | 删除包所有者 | - |  |
    | 转移包所有者 | - |  |
    | 新增包维护者 | - |  |
    | 删除包维护者 | - |  |
    | 认证管理 | 证书认证 | 添加发布公钥 |
    | 删除发布公钥 |  |  |
    | Access Token | 生成Access Token |  |
    | 删除Access Token |  |  |
    | 组织管理 | 组织 | 添加分组 |
    | 修改分组 |  |  |
    | 删除分组 |  |  |
    | 组织成员 | 添加组成员 |  |
    | 删除组成员 |  |  |
    | 组织管理员 | 添加组管理员 |  |
    | 删除组管理员 |  |  |
    | 系统设置 | 更新oh-package.json5检查规则 | - |
    | 重置系统密钥 | - |  |
    | 更新系统安全配置 | - |  |
  - 操作结果：选择成功/失败进行筛选。如操作结果选择失败，操作日志页面结果如下：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/9Zv0dqA9TsiE-Xe125-7lw/zh-cn_image_0000002821743445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C9B19F0B9490656B4340616A77464E6DC6D01792AB2761A42459153AA12952C)
  - 操作时间区间：选中操作时间的区间进行筛选。如区间时间选择在2026.6.27到2026.7.4，操作日志页面结果如下：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/-P2y1rmUT_uGeQnYbSrAgw/zh-cn_image_0000002793023506.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=868E1ADEC89D9978FEDB3D2BEC79979CEC6E60BF0EAF1B32C9DCD34E6A3BCE0A)
  - 操作对象用户名：输入操作对象用户名进行筛选。如输入用户名为user，操作日志页面结果如下：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/Id00fjEdQKisJixMWEYHIg/zh-cn_image_0000002792863524.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=29C41B1586DE1B322806BCB26134423BF2A9371C1AA50AF72BD44CDE527906A5)

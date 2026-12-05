---
title: "包权限管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-package-permission-management
fileName: ide-package-permission-management
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 页面功能介绍"
updated: "2026-11-28 01:34:41"
---
# 包权限管理

ohpm-repo从5.3.0版本开始支持配置包级别的权限管理。系统支持对单个三方包配置精细的权限控制，包含包的所有者、包的维护者和包的查看者。

系统管理员在仓库管理页的[包的可见性配置](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-depot-management#li183931814142614)，能够把包设置为授权可读，并通过[白名单配置](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-depot-management#li174331117117)，添加包的查看者。当用户在执行下载、上传、下架和编辑Tag标签时，需要同时具有[管理仓库](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-depot-management#section8501304122)和包的对应权限，缺一不可。

| 包权限角色 | 操作权限 | 适用场景 |
| --- | --- | --- |
| 所有者 | 下载包上传新包下架现有包编辑包标签（Tag） | 包的管理员，需要所有控制权限 |
| 维护者 | 下载包上传新包编辑包标签（Tag） | 核心开发者，允许更新但不允许删除包（下架包） |
| 查看者 | 下载包 | 仅需访问权限的成员或外部协作者 |

在包权限管理页，支持对所拥有的包执行如下操作：管理所有者、管理维护者、转移所有者；对所维护的包执行如下操作：查看所有者、查看维护者。

#### 所拥有的包

在所拥有的包界面，支持完成如下操作：

1. 筛选。
2. 查看包所有版本列表。
3. 管理所有者。
4. 管理维护者。
5. 转移所有者。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/x_oaDneGT-C7H_C257Gu4g/zh-cn_image_0000002821743561.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=07951FE8D2A3F0014CBBC8FE78660545B43E8221FCC817B562FDBB2230972D80)

- 区域1：筛选，点击列表标题旁的漏斗图标，可以进行包数据的筛选，支持针对包名和仓库名进行模糊搜索。例如筛选出包名含有group3，仓库名为ohpma的包，数据筛选效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/22S8pQdVSySS7afqK2YCnQ/zh-cn_image_0000002821743567.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA3EE5E7AFBEB7ABC038FEBFA6186C264EE9E30FC80400EC56C07697344663E6)
- 区域2：查看包所有版本列表，点击版本数量中的值，能够查看当前包具有多少个版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/p3mlkBGzRaKpfiIuLK8zLA/zh-cn_image_0000002821743549.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=F34F5539CD4C3CAB96BB799BA05550C25BDD4AC81418DE94D5A6CB344157546F)
- 区域3：管理所有者，包的所有者具有包的下载、上传、下架和编辑包Tag权限，支持对包所有者进行新增和删除。
  当包仅剩唯一一个所有者用户时，禁止删除。当一个用户已经是包的维护者时，禁止被添加为包的所有者。禁止删除当前用户的所有者权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/ibbmmyHmTWqpX7Fke18d2Q/zh-cn_image_0000002792863644.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE9B47BABF94535A8FC951F514475B5C04EEB59C0E9D2B263B99CFB8A5BAEB29)
- 区域4：管理维护者，包的维护者具有包的下载，上传和编辑Tag权限，支持对包维护者进行新增和删除。当一个用户已经是包的所有者时，禁止被添加为包的维护者。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/IK8_zfBWSWm2hqclmp28Hw/zh-cn_image_0000002821823573.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A5AFA93FCE7A78616D1E85F9620A4E88DD27642B0BE1BFD18F2C7372D7C45C3)
- 区域5：转移所有者，支持当前用户将包的所有者转移给其他非包所有者或维护者。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/aXKJKW7rSAeUT10b6SeMgg/zh-cn_image_0000002792863668.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB6A5A69C69A9498681D0CB3E627AC6DAD786EBCADB29773592536B93775D33C)

#### 所维护的包

在所维护的包界面，支持完成如下操作：

1. 筛选。
2. 查看包所有版本列表。
3. 查看包的所有者用户列表。
4. 查看包的维护者用户列表。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/Jw09i7HySw2PC_SRz-jIjA/zh-cn_image_0000002793023632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=C61102B12731432FBD6B0A490A959A0191C5E18A236E30B274C0782AF9C8CDD6)

- 区域1：筛选，点击列表标题旁的漏斗图标，可以进行包数据的筛选，支持针对包名和仓库名进行模糊搜索。例如筛选出包名含有a1，仓库名为ohpm的包，数据筛选效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/8efEr7ikTOuQCk_kz1X69g/zh-cn_image_0000002792863652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=B124E06C6A3ECC416F6FA1F62B96293312BBC690F3A9B411E2DAC60A3EF8B1CE)
- 区域2：查看包所有版本列表，点击版本数量中的值，能够查看当前包具有多少个版本。
- 区域3：查看包的所有者用户列表。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/96UkNSGoROip4lVH5yplLg/zh-cn_image_0000002821743555.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E5D21E4C22E5C59FC63320529D2587263B474F3B773D94C101661E0F78FBB30)
- 区域4：查看包的维护者用户列表。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/vE6FVfT5TVmEjsyGYjdz-w/zh-cn_image_0000002793023618.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=25B1E8AF2447D05B47BD1E2D643A3616113A4677D48EE69086373A29BC12E188)

---
title: "Package Permission Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-package-permission-management
fileName: ide-package-permission-management
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Functions"
updated: "2026-12-03 06:51:54"
---
# Package Permission Management

Since version 5.3.0, ohpm-repo supports package-level permission management, enabling fine-grained permission control over the configuration of individual third-party packages, including the package owner, maintainer, and viewer.

The system administrator can set the package to **Authorization Readable** in the [Visibility Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-depot-management#li183931814142614) dialog box of the repository management page, and add viewers through [allowlist configuration](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-depot-management#li174331117117). When attempting to download/publish/unpublish a package, or edit package tags, a user must have both the corresponding [repository-level permission](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-depot-management#section8501304122) and package-level permission. Neither is dispensable.

| Package Permission Role | Operations Allowed | Scenario |
| --- | --- | --- |
| Owner | Downloading packagesPublishing new packagesUnpublishing packagesEditing package tags | Package administrator, who requires all control permissions |
| Maintainer | Downloading packagesPublishing new packagesEditing package tags | Core developer, who is allowed to update but not delete packages (unpublish packages) |
| Viewer | Downloading packages | Members or external collaborators who only need the access permission |

On the **Package permissions** page, you can manage the owner, maintainer, and transfer the ownership of the packages you own. You can also view the owner and maintainer of the packages you maintain.

#### Packages Owned

On the **Package Owned** page, you can perform the following operations:

1. Filtering
2. Viewing all versions of a package
3. Managing owners
4. Managing maintainers
5. Transferring ownership

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/BY5DYDf5TWeH0rf_dC8-UQ/en-us_image_0000002821823565.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=65E74A1BF7B4AAE7861787391EDA61A80B279B77CB4FF09965B6BD110126E6EC)

- Area 1: data filtering area. You can click the funnel icon next to the list title to filter package data. Fuzzy search based on the package name and repository name is supported. For example, you can filter packages whose package name contains group3 and repository name is ohpma. The following figure shows the data filtering result.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/c5pnXUVkRICyfMsmk6PpbA/en-us_image_0000002792863658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CDD028D5A69CF2D86C22BA6A418C59DE6A39C86319B05ED3012F4C249A068DD)
- Area 2: package version viewing area. You can click the value in the Number of versions column to view all versions of the current package.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/-pa702fyQt6lJYijCXHCow/en-us_image_0000002821743549.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=B365540A0AA92271EE30D06A890A430D5F75B95AD8CE0C820E44E14353CF1C20)
- Area 3: owner management area. Package owners have permissions to download/publish/unpublish packages and edit package tags. In this area, you can add and delete package owners.
  Deletion is prohibited if a package has only one remaining owner. A user cannot be added as an owner if they are already a maintainer of the package. You cannot remove your own owner permissions.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/exqEl3QbSQKQB3t2FP7oBw/en-us_image_0000002792863644.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=399DDB6CDB8D8FD0600820E1873A09E8A7CE245EF3B6E8565A214A5B72D7005F)
- Area 4: maintainer management area. Package maintainers have permissions to download/publish packages and edit package tags. In this area, you can add and delete package maintainers. A user cannot be added as a maintainer if they are already an owner of the package.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/K0uiItqjSQqZu3snhdbBVQ/en-us_image_0000002821823573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4B706EF312828A10549D4E6613D76B538E2C1D8AD10F5EC526C7D11C94CF81E)
- Area 5: ownership transferring area. You can transfer package ownership to another user who is not the current owner or maintainer of the package.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/gv_u_VlAQQKmoskMtrPLiA/en-us_image_0000002821823579.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=3833E822E6B8003C895CF591788C06C6A1844F61BDAB285A53D9F2D3223D32C4)

#### Packages Maintained

On the **Package Maintained** page, you can perform the following operations:

1. Filtering
2. Viewing all versions of a package
3. Viewing package owners
4. Viewing package maintainers

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/r6PfaYKPTSqIOdEvdmeHlQ/en-us_image_0000002821823557.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D095B9546EAECFEB45B9BF30CCCA0645631E62BDC99AFA607007DBF7F3B2A3C)

- Area 1: data filtering area. You can click the funnel icon next to the list title to filter package data. Fuzzy search based on the package name and repository name is supported. For example, you can filter packages whose package name contains a1 and repository name is ohpm. The following figure shows the data filtering result.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/wb9T9N-7Tg2icWQO2EsSiA/en-us_image_0000002821743571.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A83CFEB3282024D248201DC0796F7612BB7717EAD7052E061C5024F39F1DA69A)
- Area 2: package version viewing area. You can click the value in the Number of versions column to view all versions of the current package.
- Area 3: package owner viewing area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/bzfp3ljVSSy2eJgkixPzDA/en-us_image_0000002821743555.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=54CC5B018A399DC2C20E11D31C63C2DAB20D7EF6B18F943D8D66D7FB8D6E6D3F)
- Area 4: package maintainer viewing area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/ID1qgJBxQianVGmWgnauTA/en-us_image_0000002793023618.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C1576B89B6A72D60982E05ED61D374D2FDBF14437AC3B158028C3E184396D42)

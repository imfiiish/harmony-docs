---
title: "组织管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-organization
fileName: ide-ohpm-organization
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 页面功能介绍"
updated: "2026-11-28 01:34:44"
---
# 组织管理

在ohpm中包的命名格式为@<group>/<package_name>或者<package_name>。其中group是组织，package_name是包名。当想要上传一个含有组织（例如@ohos/axios）的包时，在ohpm-repo中需要先创建出该组织（例如ohos）才能进行上传。在发布HAR/HSP包时，建议将组织名称包含在包名（package_name）中，便于管理和识别三方库。

在ohpm-repo中，只有组织成员才能上传该组织的包，如果一个包没有组织，那么后续版本更新只能由该包的首个上传者上传。组织管理用于管理组织信息。

- 管理员用户的组织管理页面：可以查看所有组织的信息，编辑任何组织的管理员信息。此外，还能添加新组织、搜索现有组织，以及编辑和删除负责管理的组织。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/b_OEWKyVRCCn3TvSrfoqyA/zh-cn_image_0000002793023536.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=781291577BBE6881A2AB3EF8057A35303C1C57FDDC38E07E783378EC2C269458)

- 普通用户的组织管理页面：只能够看到当前用户所属组织的信息，能够查看和搜索组织，编辑和删除所管理的组织。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/1SQa2vW_SwqlhhWx7S9VgQ/zh-cn_image_0000002821743473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=10000272AA3896D4B58377749F5640F4A2E8920132BECEFAE7C02BEFB7F93F5A)

1. 点击“新增”组织按钮，需要管理员用户权限，弹出添加新组织面板，可以新建一个组织，页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/Hct7FG4sSkCcBIA8_e0xVg/zh-cn_image_0000002821823463.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=119CE6A6F887B46E87E5C6CFC6818D25E655676C71AD3CF0669DD4210E790BEF)
2. 点击“详情”按钮，进入组织详情面板。包含描述、包、成员三个页签，其中描述页签是展示组织的基本信息；包页签展示该组织下仓库所上传的所有包信息；成员页签用于组织管理员对组织内成员的管理，可以输入用户名去添加成员或将成员移除出组织。
  - 描述：展示组织的基本信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/HoW3QcAVR2Wz3j098FScxQ/zh-cn_image_0000002792863532.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F9CFDB00B934A70EDB64C082CAE0D2C011695902E08018A2D4BF17657CB59F3)
  - 包：展示该组织下仓库所上传的所有包信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/3vvK7bKITMS-nUODI1NrCA/zh-cn_image_0000002821823443.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=2ED716321979C37FF916E0D3517B06FFA5C9F3343D6E4863DE6517CF3F8C9E74)
  - 成员：组织管理员对组织内成员的管理，可以输入用户名去添加一位成员进入组织和将成员移除出组织；组织成员只有查看组织成员列表权限。
    - 组织管理员页面：
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/PblEXKT0SPGegXZl9-B6sg/zh-cn_image_0000002821743455.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=83D06037AEAAF364C8B021E491CAF01D41F1556E38D78BCBED16FB3555FC9E0A)
    - 组织成员页面：
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/Uc4XQLq8S3qJ2nR1x-F7pw/zh-cn_image_0000002821823449.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E704BD2F03C3BD70087BEAD0F1C98E6ADE9E2D4EBE10A9A34D3CEC6BCD2BB53)
    - 点击“新增成员”按钮：需要组织管理员权限，输入用户名，能够把该用户添加到组织中，成为组织成员。当组织成员添加后，成员用户将自动具有组织下所有包的维护者权限。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/nJfHvDvARhy7lznUHhdu9A/zh-cn_image_0000002821743459.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=B41285673213689637AA6329D621BF6110FEC80D8B25E80E3522865A1F14DB6F)
    - 点击“删除”组织成员按钮：需要组织管理员权限。如果删除的成员是组织管理员，且没有其他组织管理员，则不允许删除，一个组织必须有至少一个组织管理员。当删除组织成员是普通成员时，如果当前用户对组织下的包具有维护者权限，权限将被删除；当删除的组织成员是组织管理员时，如果当前用户对组织下的包具有所有者权限，权限将被删除。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/jdOVPdzVQfOfZWSVQBF0qw/zh-cn_image_0000002821823473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C42C2A809FFBE5A8584F37AD90A0267ED97AA57071C8AD1C99215853DBB7273)

1. 点击“编辑组织”按钮，需要组织管理员权限。进入编辑面板，可以修改组织的名称和描述，如果ohpm-repo内已经有该组织的包（组件数量不为0），则不允许修改名称：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/VKa-nmjrRuaR6awEfh2ZfQ/zh-cn_image_0000002821823457.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFF760E545C1FFE9A4244AEE7803037F10D97B2EA94D7F260DB56EC47A40D8FE)
2. 点击“编辑组织管理员”按钮，进入组织管理员详情页面，需要管理员用户权限。能够查看组织的管理员列表，并且对组织管理员进行新增或删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/VnGRMUN3S1-eL7p0gnqhRw/zh-cn_image_0000002793023516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6DCB6138AC200A3C1D498923A0E00E82D9D17942B8415CEE2BDAB73E1BD870D)
  - 点击“新增组织管理员”按钮，输入用户名将用户添加为组织管理员。当成功添加组织管理员后，当前用户将自动具有组织下所有包的所有者权限。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/9w-WBXbqQeKdP-L19Pfwig/zh-cn_image_0000002792863544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F0B4A6A4E195F556885DE47632F6563C67B1AE0ACF7EB5E13DB14B53A923351)
  - 点击"删除"组织管理员按钮，当组织管理员只有一个时，则不能被删除，一个组织必须有至少一个组织管理员。如果当前用户对组织下的包具有所有者权限，权限将被删除。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/Sd8fGU_GTj2Nx-JSMdRwpQ/zh-cn_image_0000002821823439.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=776C4CEC575D7D48DAEF90C84A9144ADF79C97B9944E44F4F82B16F80CFD6E78)
3. 点击“删除”组织按钮，如果ohpm-repo内已经有该组织的包（组件数量不为0），则不允许删除组织。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/aLTl40VnTwecmOXjE1wpbw/zh-cn_image_0000002821823453.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=286AF26CAB536ABAFEAA771D7A0B0530D67634E5A1776FED64B47A126FE8A288)
4. 点击搜索组织，组织搜索可以根据组织名称和组织管理员名称搜索。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/ycasBry4TQins8sbPvBtjg/zh-cn_image_0000002821743463.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=07FCCEDA88B3184B2346B4D1C8F6DF34229D8A7B0F7769C1547A6E4166A9C324)

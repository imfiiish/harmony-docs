---
title: "（可选）同步云端代码至DevEco Studio工程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-sync
fileName: agc-harmonyos-clouddev-sync
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程"
updated: "2026-11-28 01:34:39"
---
# （可选）同步云端代码至DevEco Studio工程

DevEco Studio还支持您将HarmonyOS 开发者中心当前项目下的代码同步至本地工程，包括之前从本地部署到HarmonyOS 开发者中心的代码、以及在HarmonyOS 开发者中心编写的代码，以保证云端和本地的版本一致性，方便您的日常开发。

云端代码同步目前支持以下模式：[仅同步云函数/云对象](#section588213529814)、[仅同步云数据库](#section474014335350)、[一键同步云侧代码](#section1198316575339)。

#### 同步云函数/云对象

对于使用DevEco Studio 4.1 Canary 2之前的版本部署的函数，同步下来的是JavaScript代码。

#### 同步单个云函数/云对象

云函数/云对象部署到HarmonyOS 开发者中心后，如在云端又进行了新改动，您可再将云端的云函数/云对象同步到本地工程。云函数/云对象的同步方式一致，下文以云对象为例进行说明。

1. 右击云对象目录，选择“Sync '云对象名'”。下文以云对象“id-generator”为例。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/wI3w53FBRNm45Vj-F3VHRA/zh-cn_image_0000002214704461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFDECA0F26E79035E16889E3CB2C83B23BDDCFE18A1C8ED2B8A78580E52487DB)
2. 在确认弹框中点击“Overwrite”，HarmonyOS 开发者中心的云对象“id-generator”将覆盖更新本地云对象“id-generator”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/8LC3pDtFQj69mb_8p5TWmw/zh-cn_image_0000002214704477.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C7AFDA99F280988A8401FB16EB25379C7FB2144D55FA881C3F1A036B9DA33F1)
3. 等待同步完成，“cloudfunctions”目录下将生成从云端同步下来的云对象“id-generator”，同时将本地原云对象“id-generator”备份在同路径下。
  后续如执行部署或调试，DevEco Studio会自动跳过备份数据。但出于精简包的考虑，建议您在对比代码差异后，及时将无用的备份数据删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/ysCC1NSOTbKZtNJWRI8icQ/zh-cn_image_0000002179498228.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F9E6EFC9C5FED770B91EA1EBE9B5C5152D93DE0FC75A2B17DD4F07449EDC4BF)

#### 批量同步云函数/云对象

批量同步云函数/云对象即将HarmonyOS 开发者中心当前项目下的所有云函数/云对象同步至本地工程。

1. 右击“cloudfunctions”目录，选择“Sync Cloud Functions”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/i2c4uu-0SEuUhIvcRsXlEw/zh-cn_image_0000002179338512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1C45C9957D511EEAD94BC44B52A2D5BE73C1A8DE27CF73AC396F8E9DA1952AF)
2. 弹窗提示您本地工程下存在同名云函数/云对象。
  - 选择“Skip”，同步时将跳过本地同名云函数/云对象。
  - 选择“Overwrite”，HarmonyOS 开发者中心的云函数/云对象将覆盖更新本地同名云函数/云对象。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/OBBpT6JCTx-6JMAZqBF7Pg/zh-cn_image_0000002214704441.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CF8768BA099B9604C9A4FCA215097B2094AA217F961CF0B72D34A30D2F8F1F6)
3. 如选择“Skip”，等待同步完成后，“cloudfunctions”目录下将生成从云端同步下来的本项目下所有云函数/云对象，本地已存在的不同步。
  如下图，“cloudfunctions”目录下新增了云端同步下来的“test-cloud-function”，上图中本地已存在的云函数/云对象未被覆盖更新。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/EXzHm_NGRkOKJelsML8n1g/zh-cn_image_0000002214704485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA3A290627C2678D490F1802E303D0B3D4ADCD1691DBD8C74B5BF8EDD9EA2BCF)
4. 如选择“Overwrite”，等待同步完成后，“cloudfunctions”目录下将生成从云端同步下来的本项目下所有云函数/云对象；本地同名云函数/云对象也被覆盖更新，同时更新前的原云函数/云对象会备份在同路径下。
  如下图，“cloudfunctions”目录下新增了云端同步下来的“test-cloud-function”，本地已存在的几个云函数/云对象也被覆盖更新，并且均生成了备份文件“xxxx-*备份时间*.backup”。
  后续如执行部署或调试，DevEco Studio会自动跳过备份数据。但出于精简包的考虑，建议您在对比代码差异后，及时将无用的备份数据删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/7kmwbWcnSuykh2h27UQ_Zg/zh-cn_image_0000002179338508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EDAFB11B850D2F80072285AF5A2A1338D1D8BBBB787524AB34E455D2D728AF9)

#### 同步云数据库

目前仅支持同步对象类型。

#### 同步单个对象类型

对象类型部署到HarmonyOS 开发者中心后，如又发生了新改动，您可再将云端的对象类型同步到本地。

1. 右击对象类型JSON文件（以“objecttype1.json”为例），选择“Sync 'objecttype1.json'”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/A9Run01wQp-122Kjj46wFQ/zh-cn_image_0000002179498216.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8BDBA1044E80D090506F779E3FC3214A41349A2E429E1479EF21EA7D6D5AD39)
2. 在确认弹框中点击“Overwrite”，HarmonyOS 开发者中心的对象类型“objecttype1.json”将覆盖更新本地对象类型“objecttype1.json”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/cOEcn23rTnS-Pj7aIzJBiw/zh-cn_image_0000002214704465.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E18DFE53E0B338B082669AB43561438178DC7331D351D28AAB1BCB913059E4BF)
3. 等待同步完成，“objecttype”目录下将生成从云端同步下来的对象类型“objecttype1.json”。
  - 如果云端和本地的同名对象类型内容存在差异，则还会将本地原对象类型备份在同路径下。
  - 如果云端和本地的同名对象类型内容完全一致，则不生成备份。
  后续如执行部署，DevEco Studio会自动跳过备份数据。但出于精简包的考虑，建议您在对比代码差异后，及时将无用的备份数据删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/oIMcaAH3QXWV6KRg6j5roQ/zh-cn_image_0000002214704445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B9352F6A98D17C9BD91EC2EFE00F20ADF91A6B9A8CF720B9D9EE3F40763170E)

#### 批量同步对象类型

您可以将HarmonyOS 开发者中心当前项目下所有的对象类型一键同步至本地。

1. 右击“objecttype”目录，选择“Sync Object Type”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/eUG6YU03Qw-E8DlOm0Ytvg/zh-cn_image_0000002179338532.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DC4DF711DF6318CD08D0F9BDB250D3A1CE1EE727798CCBDA285C26AD29557B0)

1. 弹窗提示您本地工程下已存在同名对象类型，如下图“Post.json”与“objecttype1.json”。
  - 选择“Skip”，同步时将跳过本地同名对象类型。
  - 选择“Overwrite”，HarmonyOS 开发者中心的对象类型将覆盖更新本地同名对象类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/UHQKMCWdRp6QWoOjpMxN9g/zh-cn_image_0000002179498208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=0320CA338FBCDAA54D0F441ABC2D0DEA5CF8903A774AECFAEEE42C79B61D6327)
2. 如选择“Skip”，等待同步完成后，“objecttype”目录下将生成从云端同步下来的本项目下所有对象类型，本地已存在的不同步。
  如下图，“objecttype”目录下新增了云端同步下来的“test_object.json”，本地已存在的“Post.json”与“objecttype1.json”未被覆盖更新。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/GMuVCFk1T-iygK80PksrAQ/zh-cn_image_0000002179498196.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=233C84FAE93740522CBEBFB7E4B2867E0922BBF754399C1C404A7D98FCA0EAB9)
3. 如选择“Overwrite”，等待同步完成后，“objecttype”目录下将生成从云端同步下来的所有对象类型，本地已存在的对象类型也被覆盖更新。
  - 如果云端和本地的同名对象类型内容存在差异，则还会将本地原对象类型备份在同路径下。
  - 如果云端和本地的同名对象类型内容完全一致，则不生成备份。
  如下图，“objecttype”目录下生成了“test_object.json”、“Post.json”与“objecttype1.json”三个对象类型文件，其中：“test_object.json”为从云端新同步下来的对象类型；“objecttype1.json”本地已存在且与云端内容一致，不生成备份；“Post.json”本地已存在但与云端内容存在差异，因此被覆盖更新，同时原“Post.json”备份为“Post.json-
  备份时间
  .backup”。
  后续如执行部署，DevEco Studio会自动跳过备份数据。但出于精简包的考虑，建议您在对比代码差异后，及时将无用的备份数据删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/4Jere4zhSLONE4aJTC2wvg/zh-cn_image_0000002214704489.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1538ECCACCF1F4C4AB76DCA8A9162C0FBB97227959B40D08F7342C2CC211DC23)

#### 一键同步云侧代码

对于使用DevEco Studio 4.1 Canary 2之前的版本部署的函数，同步下来的是JavaScript代码。

1. 右击云开发工程（“CloudProgram”），选择“Sync Cloud Program”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/ecKEn896QquxJCNnNRa_Aw/zh-cn_image_0000002214858849.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B5D8E530BDCF2BDC056907C1262ECDC486D98D3D8619D93AE82FF1962E77E6D)
2. 弹窗提示您本地工程下已存在同名对象类型/云函数/云对象。
  - 选择“Skip”，同步时将跳过本地同名对象类型/云函数/云对象。
  - 选择“Overwrite”，HarmonyOS 开发者中心的对象类型/云函数/云对象将覆盖更新本地同名对象类型/云函数/云对象。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/fZv1Ij-ZT8W2lhu1tdaelw/zh-cn_image_0000002214858861.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=053CD15FABD0BABCD58F1D56770D14454A1A799D1299C3434145E215F844287E)
3. 如选择“Skip”，等待同步完成后，“objecttype”目录下将生成从云端同步下来的本项目下所有对象类型，“cloudfunctions”目录下将生成从云端同步下来的本项目下所有云函数/云对象，本地已存在的云函数/云对象/对象类型均不同步。
  如下图：
  - “objecttype”目录下新增了云端同步下来的“test_object.json”，本地已存在的“Post.json”与“objecttype1.json”未被覆盖更新。
  - “cloudfunctions”目录下生成了从云端同步下来的“test-cloud-function”，本地已存在的“id-generator”、“my-cloud-function”与“my-cloud-object”未被覆盖更新。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/fMaVx2UdQvis9xYeb2deXw/zh-cn_image_0000002179498236.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B90FBE089AC8ACE8049A61AF7958FB3E2C04A640F63432FCCA1EFC50B779FC4)
4. 如选择“Overwrite”，等待同步完成后，“objecttype”目录下将生成从云端同步下来的本项目下所有对象类型，“cloudfunctions”目录下将生成从云端同步下来的本项目下所有云函数/云对象，本地已存在的云函数/云对象/对象类型也被覆盖更新。
  - 如果云端和本地的同名对象类型内容存在差异，则还会将本地原对象类型备份在同路径下。
  - 如果云端和本地的同名对象类型内容完全一致，则不生成备份。
  - 无论云端和本地的同名云函数/云对象代码是否一致，均会将本地原云函数/云对象备份在同路径下。
  如下图：
  - “objecttype”目录下生成了“test _object.json”、“Post.json”与“objecttype1.json”三个对象类型文件，其中：“test _object.json”为从云端新同步下来的对象类型；“Post.json”本地已存在且与云端内容一致，不生成备份；“objecttype1.json”本地已存在但与云端内容存在差异，因此被覆盖更新，同时原“objecttype1.json”备份为“objecttype1.json-备份时间.backup”。
  - “cloudfunctions”目录下生成了从云端同步下来的“test-cloud-function”，本地已存在的“id-generator”、“my-cloud-function”与“my-cloud-object”也被覆盖更新，并且均生成了备份文件“xxxx-备份时间.backup”。
    后续如执行部署或调试，DevEco Studio会自动跳过备份数据。但出于精简包的考虑，建议您在对比代码差异后，及时将无用的备份数据删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/VN5m0fH0TkSWjRakhYKj0g/zh-cn_image_0000002179338516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=0666DB7F46DBACEFE624766EC4BDE489BEFA5720B8E3825DC2D67B472362A4CB)

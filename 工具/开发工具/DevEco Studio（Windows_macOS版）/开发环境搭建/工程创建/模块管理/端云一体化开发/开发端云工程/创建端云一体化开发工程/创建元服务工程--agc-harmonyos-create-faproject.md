---
title: "创建元服务工程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-create-faproject
fileName: agc-harmonyos-create-faproject
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程 > 创建端云一体化开发工程"
updated: "2026-11-28 01:34:57"
---
# 创建元服务工程

#### 新建工程

#### 前提条件

- 您已完成开发准备工作。
- 您已使用已实名认证、且注册地为中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）的华为开发者账号登录DevEco Studio。
- 请确保您的华为开发者账号无欠款，账户欠费将导致云存储服务开通失败。

#### 选择模板

1. 选择以下任一种方式，打开工程创建向导界面。
  - 如果当前未打开任何工程，可以在DevEco Studio的欢迎页点击“Create Project”开始创建一个新工程。
  - 如果已经打开了工程，可以在菜单栏选择“File > New > Create Project”来创建一个新工程。
2. 点击“Atomic Service”页签，选择合适的云开发模板，然后点击“Next”。
  当前仅支持通用云开发模板（[CloudDev]Empty Ability）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/PbLx1zJWRhaepeQ_skpTLw/zh-cn_image_0000002495751689.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=3835946C9396B0700AD8FD70AB7107FCEEFD736FE7C4D42701DB8D46800E6E7A)

#### 关联云开发资源

为工程关联云开发所需的资源，即将您账号团队在HarmonyOS 开发者中心创建的元服务关联到待创建工程。具体操作如下：

1. （可选）如您尚未登录DevEco Studio，点击“Sign In”，在弹出的账号登录页面，使用已实名认证的华为开发者账号完成登录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/SVw738xLRqyS1l0bLvguiA/zh-cn_image_0000002214858877.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=541B04FF667CB5F7FC771635EC89E82615F46FF9547FC2C735C1B435480C9570)
  登录成功后，界面将展示账号昵称。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/_4zg6uf-ReajMKKh3b2DlA/zh-cn_image_0000002179498232.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E310736DFBDE1FA506EE1CFC3A7F4BCE3BFB7A82AEC11478E34E2F859C6A9D8C)
2. 选择已登录账号下的APP ID，以关联HarmonyOS 开发者中心的元服务。
  - 从APP ID下拉列表中选中所需的APP ID后，界面会展示该元服务在HarmonyOS 开发者中心的名称、所属项目、包名与数据处理位置。确认无误后，点击“Next”。
    元服务包名为自动生成，格式为固定前缀与appid的组合（com.atomicservice.[appid]）。不符合命名规范的包名无法在APP ID下拉列表中展示。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/2a391uNzSjKinQsm3bfhVg/zh-cn_image_0000002496005713.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7DDDC89488A1F6BDF2F14DC0EC1B3747E15B0515F72A5AB1C8BE00A98FC4499)
  - 当出现以下场景时，您可点击“Register App ID”，前往HarmonyOS 开发者中心补充创建元服务。创建成功后返回DevEco Studio界面，即可看到新建的元服务信息。
    - APP ID框为空，即当前账号尚未在HarmonyOS 开发者中心创建任何元服务。
    - 您需为待创建工程关联一个新的元服务。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/tbF73cc8StWOSqwaU00kGA/zh-cn_image_0000002214858837.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B8D8246C86FBBD865DD439B0BEADEF9032E17338C595188F824B29A27CC1122)
  - 如查询到的元服务尚未关联任何项目，则无法选中。请先将游离元服务添加到项目下，再返回DevEco Studio界面操作。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/rk5Jp4UPRhWm2t3ab1LXnQ/zh-cn_image_0000002462648052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5DB94E844D54849F69AA9B982E91AF36F109862F1745ADFB1B82C551D3787C9)
  - 如果查询到的元服务所属项目尚未启用数据处理位置，请点击界面提示内的“AppGallery Connect”设置数据处理位置。设置完成后返回DevEco Studio界面，点击“Refresh”刷新当前APP ID列表，即可看到设置的数据处理位置。
    - 由于云开发目前仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外），请确保项目启用的数据处理位置包含“中国”。
    - 无论项目启用的默认数据处理位置为哪个站点，后续开发的云服务资源都将部署在“中国”站点。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/QjU58jqdSpWu75Q4-9XHQw/zh-cn_image_0000002462747966.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=4408EF7A9CAED39DA45DF7BB5E6053888265E0C137F42A6D04A558F4BDA37544)

#### 配置工程信息

1. 进入工程配置界面，配置工程的基本信息。
  其中，Device type和Enable CloudDev参数不可更改，其他参数请参考[创建元服务工程](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-service-create-project)内对应的指导进行配置。
  | 参数 | 说明 |
  | --- | --- |
  | Device type | 该工程模板支持的设备类型，目前仅支持手机设备。 |
  | Enable CloudDev | 是否启用云开发。云开发模板默认启用且无法更改。 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/179ZiWbCSVKC1QKuPiMlfw/zh-cn_image_0000002547471367.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F43BF957B88BC691F7238AF9F1D5EC9D5FE63DBE6DA2B11B968F5F70683B180)

1. 点击“Finish”，进入主开发界面，DevEco Studio执行工程同步操作，端侧工程会自动执行“ohpm install”，云侧工程会自动执行“npm install”，以分别下载端侧和云侧依赖。
  若云侧执行“npm install”失败，请排查是否尚未[配置NPM代理](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-environment-config#section197296441787)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/H-f-glQFRYaD-HhheJYf-Q/zh-cn_image_0000002214858865.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=C48EDD7F5B7089933BBC7294668439FABC594F8F684B377E97719484EE86312D)
2. 在主开发界面，可查看刚刚新建的工程。关于工程的详细目录结构介绍，请参见端云一体化开发工程目录结构。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/ZCVW3-ypSjiSJRftaKc0kA/zh-cn_image_0000002214704493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E28758C2155A0E9F0ECD38BB8C3959E073E3D4A1E2E9D2FC9B2050840F403C42)

#### 工程初始化配置

当您成功创建工程并关联云开发资源后，DevEco Studio会为您的工程自动执行一些初始化配置。

#### 自动开通云开发服务

DevEco Studio为工程关联的项目自动开通云函数、云数据库、云存储等云开发服务，您可在“Notifications”窗口查看服务开通状态。

- 如服务开通失败，您可通过CloudDev云开发管理面板快捷进入HarmonyOS 开发者中心进行手动开通。
- 如云存储服务自动开通与手动开通均失败，可能是账户欠费导致。请您检查账户是否余额不足，补齐欠款后再前往HarmonyOS 开发者中心进行手动开通。

#### 端云一体化开发工程目录结构

端云一体化开发工程主要包含端开发工程（Application）与云开发工程（CloudProgram）。

#### 端开发工程（Application）

端开发工程主要用于开发应用端侧的业务代码，使用通用云开发模板创建的端开发工程目录结构如下图所示。

“Application/cloud_objects”模块用于存放云对象的调用接口类，“src/main/ets/pages”目录下包含了云存储、云数据库和云函数页面，其他目录文件介绍请参见[工程目录结构](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-project-structure)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/UipWCJsgSmOqd8hLGxp_Dw/zh-cn_image_0000002179498204.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=6954920ABFE87E3DA4D6B0A83E41AF0462F51BE94963F712ACFF71E76362E9D3)

#### 云开发工程（CloudProgram）

在云开发工程中，您可为您的元服务开发云端代码，包括云函数和云数据库服务代码。使用通用云开发模板创建的云开发工程目录结构如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/dIvEyNxwSJGdohT9uFpM8Q/zh-cn_image_0000002279948894.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=334DA68D37477F4810353212967B88223A8F1CD5103FD918AF4E3904B097083F)

- clouddb：云数据库目录，包含数据条目目录（dataentry）、对象类型目录（objecttype）以及云数据库配置文件 （db-config.json）。
  - dataentry：用于存放数据条目文件。
    该目录下一般会根据您选择的云开发模板预置数据条目示例文件。在通用云开发模板工程中，该目录下会预置名为“d_Post.json”的数据条目示例文件，内含两条示例数据。您可按需使用、修改或删除。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/0HF7TtSlR16_UyHegPWBXg/zh-cn_image_0000002314788585.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE69C4289F21DB6769F8473C0487324FF518687E55E217616A6796EBCDD99F32)
  - objecttype：用于存放对象类型文件。
    该目录下一般会根据您选择的云开发模板预置对象类型示例文件。在通用云开发模板工程中，该目录下会预置名为“Post.json”的对象类型示例文件，内含对象类型“Post”的权限、索引、字段名称和字段值等。您可按需使用、修改或删除。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/JZVOHrfsSOaWqxsfuRmLww/zh-cn_image_0000002179498164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=66134E73B591DAE56E39761AC790554457E2CE3BDEFD31C188E32E6DC4ED3739)
  - db-config.json：配置文件，主要包含云数据库工程的配置信息，如默认存储区名称、默认数据处理位置。
- cloudfunctions：云函数目录，包含各个云函数/云对象子目录。每个子目录下包含了云函数/云对象的配置文件、入口文件、依赖文件等。
  该目录下一般会根据您选择的云开发模板预置示例函数。通用云开发模板工程下预置了一个用于生成UUID的示例云对象“id-generator”，您可按需使用、修改或删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/opSTI9wMT_y651l8bRfDXw/zh-cn_image_0000002179498100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=7476EEBF7138FD820C986AC68D3369435951C84472D4254CD01D824710801501)
- node_modules：工程同步时执行“npm install”生成，包含“typescript”和“@types/node”公共依赖。
- cloud-config.json：云开发工程配置文件，包含应用名称与ID、项目名称与ID、启用的数据处理位置、支持的设备类型等。
- package.json：定义了“typescript”和“@types/node”公共依赖。
- package-lock.json：工程同步时执行“npm install”生成，记录当前状态下实际安装的各个npm package的具体来源和版本号。

#### （可选）HarmonyOS 开发者中心元服务管理

#### 从DevEco Studio补充创建元服务

如创建元服务工程时，发现尚未在HarmonyOS 开发者中心创建对应的元服务，可直接从DevEco Studio进行补充创建。

1. 点击“Register App ID”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/kkM0_bMBSA6h00xdfXNNrg/zh-cn_image_0000002214704425.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E8FB37A317A84BB286D584282447DF12778B7BDEFE206118EFCC3AAEA96A16F)
2. 在弹窗中填写待创建的元服务信息后，点击“OK”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/7gmRKh26RPKmc-dzW18AQA/zh-cn_image_0000002496008473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1B7C97A941774B1F1452D8252B8C7688247473E9631F6D5DA9F8463A8AD7985)
  | 参数 | 说明 |
  | --- | --- |
  | Project | 为当前元服务选择所属的项目。可以输入一个新项目名称，或在下拉框中选择已有项目。 |
  | App type | 应用形态。默认为“AtomicService”，不支持修改。 |
  | App name | 元服务在华为应用市场详情页展示的名称。 |
  | App category | 应用分类。元服务暂不支持游戏类别，请选择“App”。 说明： 应用分类设置后不支持修改，请谨慎选择。 |
3. 返回DevEco Studio界面，可查看到刚刚创建的元服务的名称及APP ID、所属项目及项目ID、包名、数据处理位置。
  若元服务关联的是一个新建项目或者尚未启用数据处理位置的已有项目，则还会提示尚未启用数据处理位置，参考[上文](#li58931263712)处理即可。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/NRhZiVyJTAK5ov4bjlxIXg/zh-cn_image_0000002463542130.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DE600ABE3803C154B072EBD1AFB2B718398E5D0D389DEC628A1A64408BF1246)

#### 将游离元服务添加到项目下

游离元服务指未关联任何项目的元服务。创建工程时，如需要关联的元服务为游离状态，则您需要将该元服务添加到您的项目下。

元服务与项目的关联关系一旦创建则无法再修改，请谨慎操作。

1. 点击“Not associated yet”，或点击界面下方提示内的“AppGallery Connect”，可打开HarmonyOS 开发者中心“开发与服务”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/cZ6bk0UkRGOuCMIQW-dXdA/zh-cn_image_0000002495887153.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C6A9906ED1CD155BF971BB459775C0C47A584E2432A0544DD531E2F23868D00)
2. 点击选择希望为元服务关联的项目，或者点击“添加项目”新建一个项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/e1u2EtV-QkiXGhWQTB7peQ/zh-cn_image_0000002463616410.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF161FD3F7ABD7331C75AA420588C7350125BB0121B0920D2CBED1C045C4F75A)
3. 如选择了新建一个项目，设置项目名称，点击“确认”。
  如选择了已有项目，则忽略此步骤。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/RI1M2H08Qh6GpZeT4qXfQg/zh-cn_image_0000002179498244.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=57066EF46473FB5B4096CB1E7142CD1B76AD28ADF9E611633147A664AC6448EE)
4. 设置或管理项目的数据处理位置。
  - 如项目尚未设置数据处理位置：
    1. 点击“启用”。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/T_gA_0vJTI-ok3cgyrZuUQ/zh-cn_image_0000002179338536.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C44CF82233A7F918E66904A716DCD50774B814BC9728A3ADC87DAD5A3D79E76)
    2. 仔细阅读提示框的文字说明后，在“启用”栏为您的项目勾选一个或多个数据处理位置，并在“设为默认”栏将其中一个设置为默认数据处理位置。
      启用的数据处理位置必须包含中国站点。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/1j1vuBpsTzqa6Lb8B0u5rQ/zh-cn_image_0000002179498220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=9675E69107EBFE642B66DF2A3DDB203AC39234AE4A2E4A12E8B53B631918F93A)
  - 如项目已设置过数据处理位置，可点击“管理”启用新的数据处理位置、取消已启用的数据处理位置，或修改默认数据处理位置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/NOY9TS9FTvatQvhSngkxkQ/zh-cn_image_0000002179338548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=D57B3830D6824DEB035514AD1DF28FC689B4851DA47D46744AC33FF8D0A79D08)
5. 点击“确认”，元服务成功关联项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/FY4BUxHySuK8APF-lhEvsw/zh-cn_image_0000002214858853.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C8A9EF2B549AA3EDE059FEB40ECAC2F77D6878A11D37190CD2FC64756379A9F)
6. 返回DevEco Studio，点击“Refresh”刷新，可看到元服务已关联上了项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/31WqLnU-SR654NTem1UNQA/zh-cn_image_0000002509136865.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=C30EB5A576BF38D21C15689DE7452237045B5F39AEE27DBE54B80A630394A4F4)

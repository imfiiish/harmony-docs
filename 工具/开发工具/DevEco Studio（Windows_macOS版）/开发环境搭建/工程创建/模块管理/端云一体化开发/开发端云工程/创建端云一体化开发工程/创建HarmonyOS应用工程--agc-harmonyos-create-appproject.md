---
title: "创建HarmonyOS应用工程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-create-appproject
fileName: agc-harmonyos-create-appproject
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程 > 创建端云一体化开发工程"
updated: "2026-11-28 01:34:53"
---
# 创建HarmonyOS应用工程

#### 新建工程

#### 前提条件

- 您已完成开发准备工作。
- 您已使用已实名认证、且注册地为中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）的华为开发者账号登录DevEco Studio。
- 请确保您的华为开发者账号无欠款，账户欠费将导致云存储服务开通失败。

#### 选择模板

1. 选择以下任一种方式，打开工程创建向导界面。
  - 如果当前未打开任何工程，可以在DevEco Studio的欢迎页点击“Create Project”开始创建一个新工程。
  - 如果已经打开了工程，可以在菜单栏选择“File > New > Create Project”来创建一个新工程。
2. 在“Application”页签，选择合适的云开发模板，然后点击“Next”。
  当前仅支持通用云开发模板（[CloudDev]Empty Ability）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/h8KVX2WASae9EsO9yDOdUQ/zh-cn_image_0000002462973802.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A810D7CFA60F303B5C0B8DA3F570F0E43DE37D2E648A1126C37625AB5DC837F)

#### 配置工程信息

1. 在工程配置界面，配置工程的基本信息。
  其中，Device type和Enable CloudDev参数不可更改，其他参数请参考[创建一个新的工程](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-create-new-project#section181328285169)内对应的指导进行配置。
  | 参数 | 说明 |
  | --- | --- |
  | Device type | 该工程模板支持的设备类型，目前仅支持手机设备。 |
  | Enable CloudDev | 是否启用云开发。云开发模板默认启用且无法更改。 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/JgW3U2fZRSq4t0QLghg0rw/zh-cn_image_0000002547465643.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=D93C9DD4AB9AFE1144943ED09417C1571D05231BFAFD9F5C6868CC9D8D5A55FE)

1. 点击“Next”，开始关联云开发资源。

#### 关联云开发资源

为工程关联云开发所需的资源，即将您账号团队在HarmonyOS 开发者中心创建的同包名应用关联到当前工程。具体操作如下：

1. （可选）如您尚未登录DevEco Studio，点击“Sign In”，在弹出的账号登录页面，使用已实名认证的华为开发者账号完成登录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/XnTNQLXVRhO4A_kUjckmdg/zh-cn_image_0000002214858793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=433A9ACB822FA9CFC013A9D3F8DF1181750B1F5F28818B189002E1809988DD81)
  登录成功后，界面将展示账号昵称。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/_ZNGowFoSfG961r4bk62Yw/zh-cn_image_0000002179338404.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D4B1A18CE517F259D772CED89D4E40C5909030FBF47B712D959D9441E61CD0E)
2. 点击“Team”下拉框，选择开发团队。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/mFeQY9NBTp-eBHFvotOlfw/zh-cn_image_0000002500639597.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E67CC511466B78C4322356F5D611F51878583C290E467B2D6B6BF7354647838)
3. 关联应用。
  选中团队后，系统根据工程Bundle name在该团队中自动查询HarmonyOS 开发者中心的同包名应用。
  - 如查询到应用，选中该应用，点击“Finish”即可。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/ojCUGjHXQ6K9n4VSdHxfkQ/zh-cn_image_0000002214704349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EA6F1FE40E604EA950438C142082460B2B8627D2396CEF00EC5B8CE9B2CE01B)
  - 如查询到的应用尚未关联任何项目（即为游离应用），则无法选中。请先将游离应用添加到项目下。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/_rDJDukBS9W3IYAMauLKxQ/zh-cn_image_0000002179498144.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA71F625C7153A7D43F2069408A5D41A94790146C641DFD3045A8412354296B7)
  - 如果查询到的应用所属项目尚未启用数据处理位置，请点击界面提示内的“AppGallery Connect”设置数据处理位置。设置完成后返回DevEco Studio界面，点击Bundle name后的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/UJDYEiIkT3iPoFe53n9G-g/zh-cn_image_0000002495893905.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1DF08C7479337C6AFE3472BA17E907E584C89D19F88937A8AD106D030ABE8AB)刷新当前APP ID列表，即可看到设置的数据处理位置。
    - 由于云开发目前仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外），请确保项目启用的数据处理位置包含“中国”。
    - 无论项目启用的默认数据处理位置为哪个站点，后续开发的云服务资源都将部署在“中国”站点。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/J-3vx3gaRQibZpkOtLECMg/zh-cn_image_0000002495893753.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1313D6920F0C304C703DF136F15F2D2E5D8D2F56BC379F8991C79052C9484E0)
  - 如查询到应用但出现如下提示，表明查询到的应用类型为元服务，与当前工程类型不一致。请修改以确保当前工程与HarmonyOS 开发者中心同包名应用均为HarmonyOS应用类型。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/I4Wxs-FMTEymHxeFD8iL7w/zh-cn_image_0000002462815550.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A7AE8F5400B57C6F94A89EC831C37A4737B4CE4D933E6762E02105A2AC39A7B)
  - 如在当前团队中未查询到同包名应用，请先确认填写的包名是否有误。
    - 如包名有误，点击界面提示中的“go back”返回工程信息配置界面进行修改。
    - 如包名无误，则表明当前团队尚未在HarmonyOS 开发者中心创建与当前工程包名相同的应用。您可点击界面提示中的“AppGallery Connect”，前往HarmonyOS 开发者中心进行补充创建。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/3mGnTPjcSAKrqFMyvEFULw/zh-cn_image_0000002214858765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=D45B2552B85631103EA444BB9DA9BCEEC4165989110B7CE78982EB966811DE07)
    完成以上操作后，DevEco Studio即可获取到同包名应用信息。选中应用后，点击“Finish”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/9k1xwuLfSdmnrVEOV25I5g/zh-cn_image_0000002214858801.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=A218E6CEF03706F5544E0ECCF0A4FD6393DAE3A8925433A85A605BE3FB4C81E6)
4. 如您所属的团队尚未签署云开发相关协议，点击协议链接仔细阅读协议内容后，勾选同意协议，点击“Finish”。
  只有账号持有者和法务角色才有权限签署协议。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/dm47QZh0TzOSGP6u8y1sVA/zh-cn_image_0000002179498108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AB4FEEB5E2A04C6A59F20F59712EEA2372EC48337671876E3E5F2ECDA296A8B)
5. 进入主开发界面，DevEco Studio执行工程同步操作，端侧工程会自动执行“ohpm install”，云侧工程会自动执行“npm install”，以分别下载端侧和云侧依赖。
  若云侧执行“npm install”失败，请排查是否尚未[配置NPM代理](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-environment-config#section197296441787)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/_5fRDQOrRMSB09bqS8qADw/zh-cn_image_0000002179498148.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DBA8FBAA4A454739951FA721B19F55E377A7C10086A0FCBB70382D20B0AE5A2)
6. 在主开发界面，可查看刚刚新建的工程。关于工程的详细目录结构介绍，请参见端云一体化开发工程目录结构。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/k2kq_pJ5QgKBymYiN7Kc4Q/zh-cn_image_0000002214704397.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE0E26F36AD7A6E17D8D3F474834FE49FBAAEE95A796D444A6AEA78AB76D746A)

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

“Application/cloud_objects”模块用于存放云对象的端侧调用接口类，“src/main/ets/pages”目录下包含了云存储、云数据库和云函数页面，其他目录文件介绍请参见[工程目录结构](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-project-structure)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/vr1Rgq6dQFKWCoqmns2u2A/zh-cn_image_0000002214858825.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DEE1ED559E410FC25D16838017A75BE2C72CD97ACE41B202A97D64E75FBF3EF)

#### 云开发工程（CloudProgram）

在云开发工程中，您可为您的应用开发云端代码，包括云函数和云数据库服务代码。使用通用云开发模板创建的云开发工程目录结构如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/Wo7T3LTGRkGQpjial7sOnw/zh-cn_image_0000002279845320.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EB2C8A0CE2910A4A08DCF1C94BB552FBC56532FA99B9ED617E136DF00AB11B8)

- clouddb：云数据库目录，包含数据条目目录（dataentry）、对象类型目录（objecttype）以及云数据库配置文件 （db-config.json）。
  - dataentry：用于存放数据条目文件。
    该目录下一般会根据您选择的云开发模板预置数据条目示例文件。在通用云开发模板工程中，该目录下会预置名为“d_Post.json”的数据条目示例文件，内含两条示例数据。您可按需使用、修改或删除。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/re342MqsRdyxzkcxIZRuCw/zh-cn_image_0000002314788585.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5F9D7B192925424C07B13685643AF4CAEB4B465DE48841702EDFDF63A83C8AB)
  - objecttype：用于存放对象类型文件。
    该目录下一般会根据您选择的云开发模板预置对象类型示例文件。在通用云开发模板工程中，该目录下会预置名为“Post.json”的对象类型示例文件，内含对象类型“Post”的权限、索引、字段名称和字段值等。您可按需使用、修改或删除。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/kaXaQwtAQtuStKHRS3ssng/zh-cn_image_0000002179498164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=D239FADC0B0CF1DD1CECDD65F187B1FD617D9EDB875CB9F29CA984CF4FEEA9C5)
  - db-config.json：配置文件，主要包含云数据库工程的配置信息，如默认存储区名称、默认数据处理位置。
- cloudfunctions：云函数目录，包含各个云函数/云对象子目录。每个子目录下包含了云函数/云对象的配置文件、入口文件、依赖文件等。
  该目录下一般会根据您选择的云开发模板预置示例函数。通用云开发模板工程下预置了一个用于生成UUID的示例云对象“id-generator”，您可按需使用、修改或删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/V8r0qTPSQK6-KUm8oQRn_Q/zh-cn_image_0000002179498100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=C00D3F5D0B48B2375B7BA8C9CBEC392660F3C444E1C865B45190EDE5E485852B)
- node_modules：工程同步时执行“npm install”生成，包含“typescript”和“@types/node”公共依赖。
- cloud-config.json：云开发工程配置文件，包含应用名称与ID、项目名称与ID、启用的数据处理位置、支持的设备类型等。
- package.json：定义了“typescript”和“@types/node”公共依赖。
- package-lock.json：工程同步时执行“npm install”生成，记录当前状态下实际安装的各个npm package的具体来源和版本号。

#### （可选）HarmonyOS 开发者中心应用管理

#### 从DevEco Studio补充创建同包名应用

如创建工程时，发现尚未在HarmonyOS 开发者中心创建与工程包名相同的应用，可进行补充创建。

1. 点击界面提示内的“AppGallery Connect”，浏览器打开HarmonyOS 开发者中心页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/nclZZ2yDSAmp_fThgYH8eA/zh-cn_image_0000002214858733.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6E39F8AAAEC67208F26829C6A01C321C3CF0C2C358D87BBCA7E2A86AFAA4E99)
2. 在“应用开发基础信息”页面，填写待创建的应用信息，完成后点击“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/ek5Ub7F6QzuvPyz1rPKx6g/zh-cn_image_0000002312627449.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=F56263450A9F5E3170604B29FBC56294662340F716100D484F3835C87B7D8CE1)
  | 参数 | 说明 |
  | --- | --- |
  | 应用类型 | 创建的HarmonyOS应用形态，默认与您本地工程类型保持一致，不可更改。 |
  | 应用名称 | 应用在华为应用市场详情页展示的名称。 |
  | 应用包名 | 从DevEco Studio中带入自动填充，且不可更改。 |
  | 应用分类 | 请选择普通应用或游戏类应用。 说明： 应用分类设置后不支持修改，请谨慎选择。 |
3. 进入“所属项目信息”页面，为应用选择所属的项目后点击“下一步”。
  - 如需将应用添加到已有项目，点击下拉框进行选择。
  - 如需将应用添加到新项目，直接在框中填写新项目名称。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/laX4IFeJRk-qgRlLP-Yg2A/zh-cn_image_0000002312628981.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=997DB98340E5F4F7D50A8114F83E55C576F42E05B6DE2A98E9ADFF5433FE4CAA)
4. 进入“云开发数据处理位置”页面，设置或管理项目的数据处理位置。
  - 如项目尚未设置数据处理位置：
    1. 点击“启用”。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/XNZgAtbmTPSEXUm2ZLQhbQ/zh-cn_image_0000002312516673.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC07C0F331B30CF747BEB0C9DB5ED2E7B79ADF59A64444F4232F06C92CD24339)
    2. 仔细阅读提示框的文字说明后，在“启用”栏为您的项目勾选一个或多个数据处理位置，并在“设为默认”栏将其中一个设置为默认数据处理位置。
      启用的数据处理位置必须包含中国站点。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/mApw03XfS6apM_rgIBBJZQ/zh-cn_image_0000002214858805.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=80FC1859632E32FC461365BA396D108716741930DFB228F7F129988316F65FEC)
  - 如项目已设置过数据处理位置，可点击“管理”启用新的数据处理位置、取消已启用的数据处理位置，或修改默认数据处理位置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/iNXmk71NQ0qDMnt7xxF7pw/zh-cn_image_0000002312630869.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=474AD5F42692449F08689246778D528FE3705166570EE73D5F2DEBE978DEA926)
5. 点击“确认”，应用创建完成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/m0ydFh3GQteQi22vGbkkxw/zh-cn_image_0000002214858821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=35BCD557F6455EE7A0CF296A3226F01DBC887FE5D1BA1184E1ED961AD39734C6)
6. 返回DevEco Studio，可看到界面已获取并展示了刚刚创建的应用信息。若不展示，可点击Bundle name后的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/_zKkZbljQ9qQfGnfBViQ4g/zh-cn_image_0000002500745449.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=524A446CEC8BD3E2D2190721785C950CEBDF11ADC19F57D404300457D56811C2)刷新。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/N0iwKYOwSQGA1E_DN8Sg-w/zh-cn_image_0000002179338492.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=2534DF8879BFCBE2776FE7BABE3FA540701648401F6681273423202A43D57083)

#### 将游离应用添加到项目下

游离应用指未关联任何项目的应用。创建工程时，如需要关联的应用为游离应用，则您需要将该应用添加到您的项目下。

应用与项目的关联关系一旦创建则无法再修改，请谨慎操作。

1. 点击“Not associated yet”，或点击界面下方提示内的“AppGallery Connect”，可打开HarmonyOS 开发者中心“开发与服务”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/M1tvDIHYTdW84FRagYl9cw/zh-cn_image_0000002214704437.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B85F704EDA29917296603FF848473EE17312665BE2A0BD012C01B3045A36B65)
2. 点击选择希望为应用关联的项目，或者点击“添加项目”新建一个项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/s4lIG0pqRlm8ELseVENdog/zh-cn_image_0000002496495517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=730A51C769E25EBA7EFDB95E8EDA931A8CC7FAF5DFD8C23D4DA2E292B9E57518)
3. 如选择了新建一个项目，设置项目名称，点击“确认”。
  如选择了已有项目，则忽略此步骤。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/3BTCKkv5RgC8Nf5eEP53-w/zh-cn_image_0000002214704389.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1803EAE76077C06391F274A5C78B1F43E033B491B1527BD06A0B7314C7D1E6F3)
4. 设置或管理项目的数据处理位置。
  - 如项目尚未设置数据处理位置：
    1. 点击“启用”。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/P2y5XzdGQpilWXpLTUDBcQ/zh-cn_image_0000002214704417.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1616341257EA92D2ED37558E52BCD6641FD9CAB5FB8FE29CEC774593FA7AA82E)
    2. 仔细阅读提示框的文字说明后，在“启用”栏为您的项目勾选一个或多个数据处理位置，并在“设为默认”栏将其中一个设置为默认数据处理位置。
      启用的数据处理位置必须包含中国站点。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/crtE81dnQxuxKZrXKgrTxw/zh-cn_image_0000002179338436.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EC834D6EEACA1044203855A3547B53FE5BBBE328A24BBA539B22B3F9C068CFC)
  - 如项目已设置过数据处理位置，可点击“管理”启用新的数据处理位置、取消已启用的数据处理位置，或修改默认数据处理位置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/-nPpfUeWRzSW7NmJjtFLGw/zh-cn_image_0000002179338464.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EFAFB807F05C669C1A8B6FF48EF07883223ED7B965BD999EF915674C1736A95)
5. 点击“确认”，应用成功关联项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/CD_N8c3TQQ2Uwa4u8XMgFQ/zh-cn_image_0000002179498200.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=68E4AD433CE27E28EEB539ACF3E67DDF68AAFD5E778FCCF0332096F45DC9C4D8)
6. 返回DevEco Studio，可看到应用已关联上了项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/J_0_P00BSY6H2H8CwURAqA/zh-cn_image_0000002214858777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=08BB8C390CC4BEA072ED018797B264EF0471AA3FA03BD5287FDF9A69F24CBA32)

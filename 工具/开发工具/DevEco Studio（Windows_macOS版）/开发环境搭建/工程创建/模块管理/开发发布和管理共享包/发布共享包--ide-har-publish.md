---
title: "发布共享包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-har-publish
fileName: ide-har-publish
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 开发发布和管理共享包"
updated: "2026-11-28 01:34:13"
---
# 发布共享包

#### 发布HAR共享包

发布打包的HAR，可供其他开发者安装和引用。接下来将介绍如何发布HAR共享包。

OpenHarmony三方库中心仓仅支持HAR共享包发布，不支持HSP共享包发布。如需在应用内共享HSP，可将HSP共享包发布至私仓使用，请参考[ohpm私仓搭建工具](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-overview)。

1. 在HAR模块中（与src文件夹同一级目录下），添加如下文件：
  - 新建README.md文件：在README.md文件中必须包含包的介绍和引用方式，还可以根据包的内容添加更详细介绍。
  - 新建CHANGELOG.md文件：填写HAR的版本更新记录。
  - 添加LICENSE文件：LICENSE许可文件。
2. 重新[编译HAR模块](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-har#section7892044183814)，生成*.har文件。
  若修改了HAR包模块级oh-package.json5文件中version字段信息，请先执行Build > Clean Project指令，再重新进行Build全量构建。
3. 利用工具ssh-keygen生成公、私钥，可执行以下命令：
  ```
  ssh-keygen -m PEM -t RSA -b 4096 -f ~/.ssh_ohpm/mykey
  ```
  1. ~/.ssh_ohpm/mykey 为私钥文件 mykey 的文件路径，按照实际情况指定。指定的私钥存储目录必须存在。
  2. 追加了.pub后缀的相应公钥文件会存放在和私钥相同的目录下。
  3. ohpm包管理器只支持加密密钥认证，请在生成公私钥时输入密码。
4. 登录[OpenHarmony三方库中心仓](https://ohpm.openharmony.cn/#/cn/home)官网，单击主页右上角的**个人中心**，新增OHPM公钥，将公钥文件（mykey.pub）的内容粘贴到公钥输入框中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/bkpYfrGOR3GP2jr1x7YN9Q/zh-cn_image_0000002821742451.png?HW-CC-KV=V1&HW-CC-Date=20261205T121121Z&HW-CC-Expire=31536000000&HW-CC-Sign=0628BC6CFAEBB3E6E4177D87127CA276D5233F600A4C134170FE112B6DE2A425)
5. 打开命令行工具，将对应私钥文件路径配置到 .ohpmrc 文件中 key_path 字段上，可执行以下命令进行配置：
  ```
  ohpm config set key_path  ~/.ssh_ohpm/mykey
  ```
6. 登录[OpenHarmony三方库中心仓](https://ohpm.openharmony.cn)官网，单击主页右上角的**个人中心**，复制发布码，获取发布码并配置到 .ohpmrc 文件中，可执行如下命令：
  ```
  ohpm config set publish_id your_publish_id
  ```
7. 执行如下命令发布HAR，<HAR路径>需指定为.har文件的具体路径。
  ```
  ohpm publish <HAR路径>
  ```

#### 发布HSP共享包

如需在应用内共享HSP，需编译生成*.tgz包后，将HSP共享包上传至私仓。

1. 点击工具栏![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/Vtc1r0tnQty2yn42nHeeWw/zh-cn_image_0000002792862542.png?HW-CC-KV=V1&HW-CC-Date=20261205T121121Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9185651F1E1CC1DA3983F085665D423D57F9768C2918F847D15BF362E41B43E)图标将编译模式切换成release模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/igIZlOFuQ6mz5x9pf3uRxQ/zh-cn_image_0000002821822441.png?HW-CC-KV=V1&HW-CC-Date=20261205T121121Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CDB7C18F0F30F387BFAA45F9BC8AD9E7BDEE710DA12371274BD395D1AD418D1)
2. 选中HSP模块的根目录，点击**Build > Make Module ${libraryName}**启动构建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/WUlR3LfwT7OXkG8kfrGgdw/zh-cn_image_0000002793022506.png?HW-CC-KV=V1&HW-CC-Date=20261205T121121Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F207558949FF8D7512C56C0472460F420340E890D4E18B6F5F90F0DACBC4A55)
  构建完成后，build目录下生成HSP包产物，其中.tgz用来上传至私仓。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/lKc0sjXaSqOr0HhTi3HxVA/zh-cn_image_0000002821742453.png?HW-CC-KV=V1&HW-CC-Date=20261205T121121Z&HW-CC-Expire=31536000000&HW-CC-Sign=817F75D55E3BCA3DC2E2DA057C271E9FB4DEB46B90646FA1A149D0CD507F0E40)
3. 将HSP共享包上传至私仓，具体参考[将三方库发布到 ohpm-repo](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-quickstart#section1710514092415)。

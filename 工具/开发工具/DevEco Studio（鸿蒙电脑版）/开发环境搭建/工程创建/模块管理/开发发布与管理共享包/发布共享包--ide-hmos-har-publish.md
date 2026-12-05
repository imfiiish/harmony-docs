---
title: "发布共享包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-har-publish
fileName: ide-hmos-har-publish
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 开发环境搭建 > 工程创建 > 模块管理 > 开发发布与管理共享包"
updated: "2026-11-28 01:36:13"
---
# 发布共享包

#### 发布HAR共享包

发布打包的HAR，可供其他开发者安装和引用。接下来将介绍如何发布HAR共享包。

OpenHarmony三方库中心仓仅支持HAR共享包发布，不支持HSP共享包发布。

1. 在库模块中（与src文件夹同一级目录下），添加如下文件：
  - 新建README.md文件：在README.md文件中必须包含包的介绍和引用方式，还可以根据包的内容添加更详细介绍。
  - 新建CHANGELOG.md文件：填写HAR的版本更新记录。
  - 添加LICENSE文件：LICENSE许可文件。
2. 重新编译库模块，生成*.har文件。
3. 利用工具ssh-keygen生成公、私钥，可执行以下命令：
  ```
  ssh-keygen -m PEM -t RSA -b 4096 -f ~/.ssh_ohpm/mykey
  ```
  1. ~/.ssh_ohpm/mykey 为私钥文件 mykey 的文件路径，按照实际情况指定。指定的私钥存储目录必须存在。
  2. 追加了.pub后缀的相应公钥文件会存放在和私钥相同的目录下。
  3. ohpm包管理器只支持加密密钥认证，请在生成公私钥时输入密码。
4. 登录OpenHarmony三方库中心仓官网，单击主页右上角的个人中心， 新增OHPM公钥，将公钥文件（mykey.pub）的内容粘贴到公钥输入框中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/8qEARNYmQZ2fIhMEmQvi2Q/zh-cn_image_0000002792000978.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=819D80D56EB838A8AD3CDAC3D67FF32215AAF34C079BCC916D305D4D6C6D9908)
5. 打开命令行工具，将对应私钥文件路径配置到 .ohpmrc 文件中 key_path 字段上，可执行以下命令进行配置：
  ```
  ohpm config set key_path  ~/.ssh_ohpm/mykey
  ```
6. 登录OpenHarmony三方库中心仓官网，单击主页右上角的个人中心，复制发布码，获取发布码并配置到 .ohpmrc 文件中，可执行如下命令：
  ```
  ohpm config set publish_id your_publish_id
  ```
7. 执行如下命令发布HAR，<HAR路径>需指定为.har文件的具体路径。
  ```
  ohpm publish <HAR路径>
  ```

#### 发布HSP共享包

如需在应用内共享HSP，需编译生成*.tgz包后，将HSP共享包上传至私仓。

1. 点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/c5PcTGgRQ0ySzJx6YjuQQA/zh-cn_image_0000002792000980.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=287DB1F08E98D313AC401D4514D5F930B58CB8C2AAFFA9ACB215B39B77E2E554)图标，在下拉菜单中选择Product配置，将构建模式切换成release模式。更多请参考指定构建模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/zZq5KJnlShO-mrSJDbYGlg/zh-cn_image_0000002820720943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=49BE91D4EFF0DEBFF0734877ED587D5592699884C1D08C3D9B641EB6D013B447)
2. 选中HSP模块的根目录，鼠标右键点击构建模块，启动构建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/McgdBXkeRiqNttVL6Vc9tQ/zh-cn_image_0000002792000974.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A788A9970118A88CBEF6DFF2EA18757B3BC4B9E6E67D7371936EA553937098F)
  构建完成后，build目录下生成HSP包产物，其中.tgz用来上传至私仓。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/Afq5JfYDQnGLdK2HTM0DCQ/zh-cn_image_0000002820720947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=2462BC8F20F13F34DA6EE04E155E5E6B4BD1CE8277B5FC2677B6C07A7062F3DA)
3. 将HSP共享包上传至私仓，具体参考将三方库发布到 ohpm-repo。

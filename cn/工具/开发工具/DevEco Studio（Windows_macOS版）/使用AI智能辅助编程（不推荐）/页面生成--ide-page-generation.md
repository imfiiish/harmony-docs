---
title: "页面生成"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-page-generation
fileName: ide-page-generation
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐）"
updated: "2026-11-28 01:32:30"
---
# 页面生成

CodeGenie当前支持生成美食、旅游、购物、新闻和教育五大垂域的页面。通过自由输入、快捷模板、上传页面参考图片的方式生成应用/元服务可用的页面代码，生成结果支持实时预览，帮助开发者快速完成页面搭建。

从DevEco Studio 6.1.0 Beta1开始，生成页面后，预览时支持切换亮色和暗色模式。

从DevEco Studio 6.1.0 Beta2开始，页面生成时支持使用和切换模型。使用三方模型，预览时仅支持亮色模式；使用内置模型，预览时支持暗色和亮色模式切换；用户完成一轮会话，保存工程或清空会话后，可切换模型；支持查看历史生成信息，以及支持生成文件信息查看。

#### 操作步骤

1. 点击页面右侧菜单栏CodeGenie图标完成登录后，可以通过如下三种方式进入页面生成窗口：
  - 在对话框输入"/"调出命令，选择Generate UI Code。从DevEco Studio 6.1.0 Beta2版本开始不支持。
  - 在对话框左下角下拉框选择Generate UI Code。DevEco Studio 6.0.1 Beta1版本新增。
  - 在模块右键选择New > Page > Generate Pages with AI。DevEco Studio 6.0.2 Beta1版本新增。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/9-WLhCLtQvKQXU_DlM5fJA/zh-cn_image_0000002821743921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=D67A437D625DE5EB0D1609ED7D28F9EBEF1D24B044FF094B71547E39E63E1034)
2. 可以通过如下方式生成页面：
  - 在对话框输入页面主题要求，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/DmVcWO4oQR23hg7LdGF6vQ/zh-cn_image_0000002793023980.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=3150F993D238B0F1BACC7837F88F88B875D7A5EF2D95A2063E33C8BA954AC75C)图标，等待生成页面；
  - 勾选模板中的APP分类（APP Category）和功能模块（Feature Modules），点击Generate Prompt，根据提示信息生成页面；
  - 点击对话框中 @Add Context > Add Image，直接上传一张页面参考图片，等待生成页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/loEHpphHQWaFuMMG1xqdzQ/zh-cn_image_0000002821823925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EF2FDEF9F2D82DA4CBBF1B4E70CB085C6F2833DDD8CE58814951D5B3F209F70)
3. 对生成的页面进行预览，预览时支持切换亮色和暗色模式；点击历史对话中的**Back to Current Session**回退到之前的页面；点击**Generate****UI files**查看生成的UI文件内容；新增和修改页面/页面中的关键信息，通过多轮对话完善页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/cJ7ENZf_QCyHiaS07vWAzQ/zh-cn_image_0000002793023978.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=F75A21C2AC3246A7D9A1C5FE98400CB1AA1C44CE48017AD1CCBC850AE5F738B5)
4. 点击**Save to Project**，在弹窗中设置页面名称及指定页面所保存的模块。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/bUONegi5SjucTKfBuHmCbA/zh-cn_image_0000002792864018.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DDE5835C660BDCD08F144865F30DF5BBC344FC7F65FE48ED2957BF6591EF87A)
5. 点击**Next**将生成的代码文件及资源保存至工程中。弹窗中绿色文件为新增，蓝色文件表示该文件存在更改，点击**Finish**完成添加。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/DpT8KjpLS8aIf65lM2iJgQ/zh-cn_image_0000002821743923.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A34012E631CA491C006D88697A50758C14BBAE32C93AF9B077952D7E93BEBA3)

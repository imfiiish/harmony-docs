---
title: "意图装饰器生成和小艺智能体创建"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-intent2
fileName: ide-insight-intent2
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐）"
updated: "2026-11-28 01:32:38"
---
# 意图装饰器生成和小艺智能体创建

通过装饰类或方法可以将应用的功能定义为"意图"，然后将应用功能以"意图"形式集成至系统入口。用户通过系统入口（如语音助手、智能推荐卡片）触发意图执行，即可便捷使用应用提供的功能。

从DevEco Studio 6.0.0 Beta2开始，CodeGenie新增通过装饰器开发意图的功能，支持生成五类意图装饰器。同时，DevEco Studio新增Application Agent入口，通过该入口可完成意图插件注册、智能体创建等，提升开发效率。

#### 使用约束

- 使用API 20及以上版本。
- 仅支持使用团队账号登录时，添加意图插件。
- 应用在AGC已注册，具体可参考创建HarmonyOS应用。
- 生成意图装饰器时使用HarmonyOS Ask智能体。

#### 意图装饰器分类

CodeGenie提供了几类意图装饰器，开发者可根据业务场景进行选择，具体请参考[意图装饰器定义](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator)：

- @InsightIntentLink装饰器：在class头部或内部位置唤起意图装饰器，在class上方插入生成的代码。
- @InsightIntentPage装饰器：在@Component头部/struct结构体内部/选中整个结构体区域唤起意图装饰器，在@Entry上方插入生成的代码。
- @InsightIntentFunction装饰器：在类中静态方法区域唤起意图装饰器，在class上方插入@InsightIntentFunction，在class内部插入@InsightIntentFunctionMethod生成内容。
- @InsightIntentForm装饰器：在继承FormExtensionAbility的class头部或内部唤起意图装饰器，在class上方插入生成的代码。
- @InsightIntentEntry装饰器：在直接继承InsightIntentEntryExecutor的class头部或内部唤起意图装饰器，在class上方插入生成的代码。

#### @InsightIntentLink装饰器

1. 打开module.json5文件，配置abilities > skills > uris字段。uri格式要求请参考应用链接说明。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/cRplwhWRQTyzaDbUDRB0iw/zh-cn_image_0000002821823203.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BEF1CBF43D4A3170A84334ED5392B433DE4097C95CAC8A2D89C664DB66E03A5)
2. 在class头部或内部位置，右键选择 CodeGenie > Insight Intent > Link Insight Intent。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/lK9ZQzsYQkeXXtTD8QGNuQ/zh-cn_image_0000002792863288.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=370DCF4B0A34C399A9B499390FBF0BB82AF31D23239494DF1D457CBC80199049)
3. 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/TVGvOTHJROWPyzDQEZhbBg/zh-cn_image_0000002821823195.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2E78067E9883CEA9DDFAE7EAFB99FB29A18ACCCCF063E4F3BA3B510A9F77267)
4. 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入生成的代码。开发者可基于结果微调，实现意图调用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/gS9W4_mCTyCbP32zGTbh2Q/zh-cn_image_0000002821823201.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC364DD36B0FBCC7AAB2FB804F684B718AEFECF184ADFF55F2560D46EC555341)

#### @InsightIntentPage装饰器

基于组件导航（Navigation）的子页面使用，@Component和struct需成对出现。

1. 在@Component头部\struct结构体内部\选中整个结构体区域，点击右键 > CodeGenie > Insight Intent > Page Insight Intent。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/YWiKS5EhT72tM8YdlLqfjA/zh-cn_image_0000002821743211.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B59419B2F3ABEDFAB3E7075AEF180747CC84F679CA4A6A71835BDDDD51577BFA)
2. 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/Or8VArk_QwC6zdIoFLx8vg/zh-cn_image_0000002793023260.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE4A3A22256255597FFBD8D93BA9A1DE67C8BC6BB64752ED07BF1E9E58A7312E)
3. 生成结果后，点击对话框中生成代码块右上方的插入按钮，在@Entry上方插入生成的代码。开发者可基于结果微调，实现意图调用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/6zyoK5AcR9OL34waT8UNLw/zh-cn_image_0000002792863302.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=1589BE728E824B73E404DBAB04EA9FB918D55953A69938A8BEEE884E581A6427)

#### @InsightIntentFunction装饰器

1. 在类中静态方法区域，右键选择 CodeGenie > Insight Intent > Function Insight Intent。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/q6yF6MXXQyWNs_0yI2qAKQ/zh-cn_image_0000002792863300.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=F99E9A0D6302F7910D77C0BFABF3B443E399FF4EC971CA77949D630320433422)
2. 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/iiO7g9LgQGCawNiKmQWlTw/zh-cn_image_0000002793023246.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C27B9D6122EB48DB0C796246F8AD282B021219E32834EF1E42383726B1832B2)
3. 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入@InsightIntentFunction，在class内部插入@InsightIntentFunctionMethod生成内容。开发者可基于结果微调，实现意图调用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/gRkjGtziQH2-32JzSquxZw/zh-cn_image_0000002821743195.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C067C51DD864BC91970CA1EE535AEF346F938F70B32D8A8102022E6271A3CE1C)

#### @InsightIntentForm装饰器

1. 基于FormExtensionAbility使用，在继承FormExtensionAbility的class头部或内部，右键选择CodeGenie > Insight Intent > Form Insight Intent。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/MtJC8w25SOmxdAfdg95Qqg/zh-cn_image_0000002792863290.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F93397B6DBEC5025B5E9E400B4C53B3DEB222868F3FE30069DBAB70D460D1A1)
2. 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/4rIvPbVhSNSKdiWjBn1vHw/zh-cn_image_0000002821743205.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CFB4386784AE37357A7A39EACBA3E7211DD6719D711DBC8319D851BFA47F024)
3. 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入生成的代码，开发者可基于结果微调，实现意图调用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/z64aBTA_RRCPyzpPCvXH6A/zh-cn_image_0000002821743213.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA9F17A5AA5A44234B2D6C627704C55782158ED121105045AA7AD1A49914F608)

#### @InsightIntentEntry装饰器

1. 基于InsightIntentEntryExecutor使用，在直接继承InsightIntentEntryExecutor的class头部或内部，右键选择CodeGenie > Insight Intent > Entry Insight Intent。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/lynIBQY4R6aMH5z4BcNefQ/zh-cn_image_0000002821743197.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E7214FD563F1D605F3869DAC5B1C16ED305DEA57F4D53407CEA85D693942317)
2. 意图装饰器自动添加至CodeGenie对话框中，可选择输入或不输入提示词，CodeGenie根据代码上下文分析输出结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/Reo0_gskQNGw5_odATxfqw/zh-cn_image_0000002793023254.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0F913FA5C5443D251869D89500DDBF52708A137668EFBCE9F40771F46C4A600)
3. 生成结果后，点击对话框中生成代码块右上方的插入按钮，在class上方插入生成的代码，开发者可基于结果微调，实现意图调用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/4fAtkbw6T4a4LbJrlRppZg/zh-cn_image_0000002792863306.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=707CB380333AEC41DCE5986F5F3770E30ADBC9A5CCA425500B65EDBBBF47FB4C)

#### 生成意图插件和创建小艺智能体

1. 点击DevEco Studio右上角![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/okG8u9bORjaZV2rfsX_ygQ/zh-cn_image_0000002793023258.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B39C98096C7A8156BCEED106F93811B04D40A48C1B2D8A4C110C5E554C5B972)图标登录个人账号，再切换至个人所在的团队账号。
  - 个人账号需要完成实名认证。
  - 如下企业开发者账号为某团队账号名称，仅供参考。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/ST5VPAToQPW0oBkROUarUQ/zh-cn_image_0000002821743215.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=027D2BC3F3FBBB93EB55C8A1BAB613383E77EB0EDA380B17DD7E51143328F50C)
2. 在意图注解代码块内部任意位置，右键选择CodeGenie > Add Intent Plugin，生成的意图注解插件将注册到小艺智能平台中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/bFvER-jfT6igiPHPd_xz6w/zh-cn_image_0000002821823209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=92B6C1EACA20D9DA8C2216DBDC3361040D0708586DD46F8EDD74BDE49DC65897)
3. 在DevEco Studio菜单栏点击View > Tool Windows > Application Agent ，打开内嵌的小艺智能平台新建智能体和添加插件。

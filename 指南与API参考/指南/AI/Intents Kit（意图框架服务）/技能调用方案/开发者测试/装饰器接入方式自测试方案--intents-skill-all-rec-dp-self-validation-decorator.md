---
title: "装饰器接入方式自测试方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/intents-skill-all-rec-dp-self-validation-decorator
fileName: intents-skill-all-rec-dp-self-validation-decorator
lang: cn
section: "指南与API参考 > 指南 > AI > Intents Kit（意图框架服务） > 技能调用方案 > 开发者测试"
updated: "2026-11-30 07:04:21"
---
# 装饰器接入方式自测试方案

从6.0.0(20)开始，Intents Kit向开发者提供意图调用调试能力。开发者完成代码开发之后，功能正式上架应用市场前，可以在HarmonyOS 5及以上的设备上面进行自验证，调试分为两个步骤：环境准备和联调验证。

#### 环境准备

1. 进入意图注册配置入口。
  1. 登录[华为开发者联盟](https://developer.huawei.com/consumer/cn/) ，选择“管理中心 > 生态服务 > 智慧服务 > 小艺开放平台”，在管理中心找到小艺开放平台。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/caK2aFbNQQiHt0w_M1SflQ/zh-cn_image_0000002798153102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=74E116DF099D6257595C75681CDD7DAC8A148F6B31DFD508B5A69EA440890DE0)
  2. 点击“立即体验”按钮，进入项目管理页面。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/rh9SLdvvTCOG322_fVg2yg/zh-cn_image_0000002797993174.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F6E3489BE99E948B406CEC9D68B830DE527D9D79BEC65ED20E6F683CA92974E)
  3. 在资源库中点击“意图框架”页签，即可到达意图注册配置操作入口。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/IW-CptUeSVmCMC7N_Z2O0w/zh-cn_image_0000002826633045.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=A88E187F758CB2902A9EA4CCD1E41E3F6920F566D9ECA7466C6A3A1A80E2A23E)
2. 点击“注册意图”，新增意图集。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/csi3IWUFRZSHAH9-Uza11w/zh-cn_image_0000002826513105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE7F192B35717716ED124936BA7AA2DA661BBC0B216C298B52AD32764C228752)
  1. 填写意图注册信息，点击“创建”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/eVRWHXlpRxCBcZfkrrNIWQ/zh-cn_image_0000002798153104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF0DF8FE9B732B8D56850DD4ECCCC13294B32872F6E9447A0B754E2E76A25B54)
    | 名称 | 描述 |
    | --- | --- |
    | 意图注册协议类型 | 选择意图标准协议。 |
    | 意图集（插件）名称 | 需唯一标识。 |
    | 分类 | 开发者根据自定义意图选择对应垂域。 |
  2. 编辑意图集基本信息并保存。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/VZVBPBMhTDayXXRS0sZZig/zh-cn_image_0000002797993176.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1F8F6BA668CF3B348AA5A58EEE9931BF2614CC6BA60A98539AD09A062A9A9C2)
    | 名称 | 描述 |
    | --- | --- |
    | 意图注册名称 | 填写应用名称。 |
    | APP名称 | 填写应用名称。 |
    | 关联APP | 选择需要进行测试的应用。 |
    | 支持的设备类型 | 选择手机、平板、PC。 |
    | 版本号 | 开发者自定义，仅支持正整数。 |
    | 版本描述 | 开发者自定义，该内容不对外展示。 |
    | 图标 | 尺寸：72px*72px（1:1） 格式：png、jpg、jpeg 样式要求：方角、不透明背景 |
3. 添加意图。
  1. 切换至意图页签，点击“添加”，进行添加意图。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/s95xxz6uRtuBEju880dbqw/zh-cn_image_0000002826633047.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=C656D9E57DF32109895A010363583B72BA4D0B5589F8FC6E37BA5E1D5E681179)
  2. 选择自定义意图并填入意图信息（根据接入方案进行填入），填写完成后点击“确定”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/uTFjeblvRHSsUWfl_qlcwA/zh-cn_image_0000002826513107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AD4B130D98003C7187F2FAB11F1B39CAC762846DD3AAEA98297F3B127D37BD4)
  3. 展开已创建的意图，新增自定义意图输入参数和自定义意图输出参数，新增完毕后点击“保存”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/RGNv83qfSfSHkCSH-B_cGg/zh-cn_image_0000002798153106.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=99B70DEFFE8E12C259DCA3C9C736E71CAC41C77A2159733DD1D9EDD88F88EBE2)
4. （可选）新增/批量导入意图使用样本，用于提升模型对意图识别的准确率。
  ```
  ![decorator-test-11](figures/decorator-test-11.png)
  ```
5. 添加账号至真机测试用户组。
  1. 切换至测试页签，点击“编辑用户组”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/fZFtKd66SteQITpQBHcDfw/zh-cn_image_0000002797993178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=01501A2028A60FF7A4B5637E6E8BF52D3B9C47C5392BBE7AB2BD90A606F4DBFE)
  2. 点击“新增用户组”，填写用户组名称，填写完成后点击“确定”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/IMA5aHwKRaKtl60Ko-GzUg/zh-cn_image_0000002826633049.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AE1A671C43E30E27E700E803943C6067438403E48EB3858570567CAD2B28F50)
  3. 选择已新增好的用户组，点击“管理用户”进入。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/67oqy1YFQ0CExoP8LQEfTA/zh-cn_image_0000002826513109.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=26C9A74A1701DEB767D9894136A5064088955D0D8CEC97FB23E70C2E84C776A2)
  4. 点击“邀请用户”，填写测试用户的账号信息，账号类型支持选址邮箱或手机号码，填入后点击“确定”（测试用户须为该项目团队下的成员）。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/jRyS5iciSlOsvZVavW1dxQ/zh-cn_image_0000002798153108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE08FF2BE076178F5A0A2530C7D88E68F4FFCF200A38E839D3DE28612163A782)
  5. 返回测试页签，选择所创建的真机测试用户组进行保存，点击开始测试准备，开发者即可通过HarmonyOS 6.0.0(20)版本及以上的设备在小艺进行端到端测试。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/NeogcGVZQRS9l6AZYvFHBg/zh-cn_image_0000002797993180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121217Z&HW-CC-Expire=31536000000&HW-CC-Sign=D251D202C3ABC793332A052D709092E9E868C8487ECE60E02DA1EFB4E894F6E9)

#### 联调验证

1. 开发者需确认调试设备系统版本为HarmonyOS 6.0.0(20)及以上。
2. 在调试设备上登录已添加真机测试用户组的华为账号。
3. 检查小艺App是否为应用市场最新版本（需升级至最新版）。
4. 长按电源键/语音唤起小艺，输入测试语料，验证是否能正常打开应用内页面并传递参数。

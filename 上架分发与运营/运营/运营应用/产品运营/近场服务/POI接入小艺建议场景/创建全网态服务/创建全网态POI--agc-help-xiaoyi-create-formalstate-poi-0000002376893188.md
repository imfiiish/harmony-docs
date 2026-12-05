---
title: "创建全网态POI"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-xiaoyi-create-formalstate-poi-0000002376893188
fileName: agc-help-xiaoyi-create-formalstate-poi-0000002376893188
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > POI接入小艺建议场景 > 创建全网态服务"
updated: "2026-10-09 13:46:23"
---
# 创建全网态POI

每个应用/元服务最多支持添加2000个POI位置。

#### 创建单个POI

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中选择您的应用/元服务。
3. 若应用类型是HarmonyOS应用，则在左侧菜单栏选择“推广运营 > 增长运营 > 近场服务 > 近场管理”；若应用类型是元服务，则选择“基础服务 > 近场服务 > 近场管理”。
4. 在近场管理主界面，选择“POI管理”页签，然后点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/r57iH5GLSpablhTN3mwBEQ/zh-cn_image_0000002754360839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=320312154138C7F0A3D26517F129456D84E658AC14DB398FEABCA9C24E93AA76)
5. 在“新建POI”页面，“使用场景”选择“全网”，“位置名称”处输入位置关键词，选择您需要的地点，并根据需要设置该POI位置的“位置标识”（需确保在App中全局唯一），然后点击“发布”。发布后，该POI为“已激活”状态，可以被近场服务关联使用。若点击“保存”，该POI为“草稿”状态，将无法被近场服务关联使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/1HgCWuxuReeIxfvd9gGoQA/zh-cn_image_0000002718929190.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=74462670B03BE9596541C472149B61CC9488DC0921D1434BAFBEB79D68D76F98)
6. 如果新建POI出现问题，请参考如下方法解决。
  - 未查询到想要的位置信息时，请参考如何反馈位置信息反馈。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/ayByxeo3RJiEM3mdJfLYLQ/zh-cn_image_0000002724878980.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EDAE5C413B75E4A67B68908C5A99032BC2CC024BB390BAEF1E07FC209600FB6)
  - POI被其他应用占用时，请参考申请使用已发布的POI反馈。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/0NZv-E65QrG_In1LzLakjA/zh-cn_image_0000002719089280.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=91051A8C6179679FA7873DFE76DFE3B3A005C10CDBA5F338F1DE02635543C019)
  - 提示POI位置信息非法时，请参考邮件模板反馈。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/EOfrlLCrSmGp3koaq0YQ0Q/zh-cn_image_0000002718929358.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DB8A71EED73A52026ADA4893AEFEE42DAAF32C70F1F4EF29B307A62E9417F41)

#### 批量导入POI

为提高开发者创建POI的效率，近场服务提供了批量导入POI的功能。每次最多可导入500个POI，如果POI总数超过500但不超过2000上限，可以分多次导入。

1. 进入“POI管理”页面，点击“导入”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/8qiuUhwMSGKAez5iKKZU6A/zh-cn_image_0000002719089094.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=48EA5CBF5F05597D35B5F135057A361152D000252F1AD508CC6B97CDCE6BB290)
2. 在“导入”弹框中，点击“下载导入模板”将模板Excel文件下载到本地。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/EYbrCzMERqq-ilx9eS45dA/zh-cn_image_0000002724717266.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=056EC9852669F271ECB29BEE71A2925AB868CB2D01A7268FB8CC407AA0B67F34)
3. 按照模板文件中列出的字段和配置要求，填写要导入的POI信息。
  - 模板中的所有字段都必须以文本形式填写。
  - 每个模板文件中填写的POI总数最多支持500个。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/O_ZANzAYSBucehjTTN24mA/zh-cn_image_0000002718929196.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D38E631D5A8B3C6943ABC0673062C0E670C8DD368731AEFF868CC4A94E76F0A)
  | 字段 | 必填 | 说明 |
  | --- | --- | --- |
  | 位置标识 | 是 | 该POI位置的唯一标识，由开发者自定义，可用于区分不同的实体门店。需全局唯一，长度不超过128个字符。 |
  | 位置名称 | 是 | 该POI位置的名称，长度不超过128个字符。 |
  | 所在省份 | 是 | 该POI位置所在省份的名称。 |
  | 所在城市 | 是 | 该POI位置所在城市的名称。 |
  | 所在区县 | 是 | 该POI位置所在区/县的名称。 说明： 所在省份、所在城市、所在区县3个字段拼接后的长度不允许超过64个字符。 |
  | 具体地址 | 否 | 建议尽量详细到XX路XX街道XX门牌号，以提高匹配率。长度不超过256个字符。 |
  | 地理坐标系 | 是 | 下拉选择坐标系，支持的坐标系包括： GCJ-02：默认值。BD-09WGS-84 说明： 如果选择了BD-09或WGS-84，导入POI时系统将统一转换为GCJ-02坐标。 |
  | 经度 | 是 | 需精确到小数点后6位，长度不超过128个字符。 |
  | 纬度 | 是 | 需精确到小数点后6位，长度不超过128个字符。 |
  | 一级分类 | 否 | 通常按照行业来划分，例如饮食、购物、休闲中心等，详情请查询[POI一级分类](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-poi-classification-query-0000002395746324)。 |
  | 二级分类 | 否 | 一级分类下细化出的功能分类，例如饮食分类下包括餐厅、饮品店等，详情请查询[POI二级分类](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-poi-classification-query-0000002395746324)。 |
4. 本地模板文件编辑完成后，返回“导入”窗口，点击“![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/9Yr7euSOQZuoI0HX3qAn8A/zh-cn_image_0000002718929194.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=8577D4E5F0EB3EA8667F6137BE4547A0D4B07096D7721554F7E89D2976D7ED06) 选择文件”选择编辑完成的模板文件，然后点击“上传”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/3iLzzNsuSCiUanyr6ofhGQ/zh-cn_image_0000002754235933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BF477D673D97D5712E975D839BC5A4DC803173A8C6375D9131B1658B7DE7E9F)
5. 系统对导入的POI数据进行校验，预计耗时5分钟。
  - 如果您要导入的POI总数超过500，可点击“继续导入”，在模板中填写剩余的POI信息并完成导入。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/pLbUq4ZlRWuFJS5qn3xnCQ/zh-cn_image_0000002748609091.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=B740085EC1081EE8F57F818802BA75ADB0C310D7095A4C2D335CD0D757C5E334)
  - 如果POI导入完成或暂不打算继续导入其他POI，可点击“查看结果”或弹窗右上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/gHQQBWvUQIeHkzBzDDMH-A/zh-cn_image_0000002748609075.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=D106E5C619C86FAD9963207F602BCCB7055ACD3690AE78EE7A3BF6C72A0FCD41)，返回到POI列表查看导入的POI信息。此时，可看到已导入POI的状态为“激活中”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/bpZdVT3iQDGFMwj-mEFxYQ/zh-cn_image_0000002748529025.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA47975E8A2716E18A8C32396E09CF3BBE380884DD4416E87929BD4C9DE65F94)
6. 当系统确认导入的POI为合法数据时，会将POI的状态更新为“已激活”，并同步更新POI的位置ID、城市名称、具体地址等信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/60WmwkDnRL-ez6uUOx8UmA/zh-cn_image_0000002748609077.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=97B9F509061CCFB0CA960B797CB971067F47063AF3F16C0CD63604DB94A5FF58)
  当系统判断导入的POI数据不合法或POI已被其他应用使用时，会将POI的状态更新为“激活失败”。您可点击“激活失败”旁的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/pSuxNGJWR0ap8dkzbpX5-g/zh-cn_image_0000002748529019.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2D038D6BE8DD110C984B70DE18E298879BD6EF4162561A1B23D0AAA78242C83)查看报错信息。如果POI某些信息设置有误，请刷新模板文件后再次尝试导入。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/673WVxzrS-iZwp1GIwvqkA/zh-cn_image_0000002748529021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=134FEC3D68F7B917CBAA4647408D3A54270DA251A1CDF51954E35D29DAC078A8)
7. 如果导入POI出现其他问题，请参考如下方法解决。
  - 出现下图中报错，可能原因有两种：
    - 模板文件中的POI数量超过500。请将多余的POI数据拆分至另一个模板文件中，分批导入。
    - 模板文件格式错误导致系统解析失败。请检查模板文件是否包含非法的列或Sheet页。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/i0XeYx6oRPOKYS5ouHH6yQ/zh-cn_image_0000002748529017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC10CF514061574C93AAC750F656AFAD10DAFA5B46314A06D640EABA3EE5F31F)
  - 模板文件中的某些字段为空或格式错误。请点击“下载”下载表格查看失败原因。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/6wjIbAoYTBSFIz2XrIT4fA/zh-cn_image_0000002754356941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC84877BA1B82960090D3443F5A67EDF458A56A72B911C53E9A439CBBAE1EEFF)
    根据“失败原因”列的描述，如下图所示，修改存在问题的字段后，再次尝试导入。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/mAluQH4DQiSXMamtM8KfoA/zh-cn_image_0000002719089114.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=10674D3A6F2E03EB5D430F5B99A6E068C24A3B4D99EF16B168CC5A8396C2C29C)
  - POI总数已超过2000上限。请核对POI列表中是否存在冗余的POI。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/ndqZGCj9Q9auOm_eNbYFuw/zh-cn_image_0000002748529023.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D2139A4AF1C00408284E2E7A9A3A32E57B5683F2C5119BECDDB70EAE09CD2C4)
  - 系统校验POI数据时出现异常。请稍后再尝试导入。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/yqDaB_LITpevvWmx5PaV5g/zh-cn_image_0000002748529001.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB8728136B8C70238A4172AF5F40144C22F86753E980FD25C0178F34B0CB966A)

#### （可选）批量导出POI

当您需要检查已创建POI的点位信息是否正确时，为提高效率，可以使用近场服务的批量导出POI功能。您可以一次性导出所有POI，也可以通过POI的位置名称、使用场景、状态筛选出某些POI后进行导出。

1. 进入“POI管理”页面，根据需要筛选需要查看的POI。
  - 在搜索框中输入POI位置名称关键词进行模糊筛选。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/QtxFCFYIQbq5OX-w28cyvw/zh-cn_image_0000002719089102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8A5FDA363FACD1BBD73E1845A52760D171E26FD607176109D3997489BE7DD23)
  - 选择POI的使用场景或状态进行筛选。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/SrdcF4tYQoGGUoG8YP8PLA/zh-cn_image_0000002748529009.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=605ED5DFAA647A697E085AE9042989B0180C8FF1A3BAC63FB5BE4BCEFF110E31)
2. 完成POI筛选后，点击“导出”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/s9slNaOqRcKUZpQ_gZuhEQ/zh-cn_image_0000002718929198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=3809589E282E282E8D162BF1F492D10CAB6A659C7E40E4F8C1F285CED3E622AD)
3. 页面顶端显示“导出成功”时，表示POI数据已导出到本地。导出文件以“近场服务POI信息_时间戳.xlsx”格式命名。

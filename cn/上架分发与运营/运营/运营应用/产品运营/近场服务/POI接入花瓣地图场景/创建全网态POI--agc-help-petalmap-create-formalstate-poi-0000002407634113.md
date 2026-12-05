---
title: "创建全网态POI"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-petalmap-create-formalstate-poi-0000002407634113
fileName: agc-help-petalmap-create-formalstate-poi-0000002407634113
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > POI接入花瓣地图场景"
updated: "2026-10-09 13:46:14"
---
# 创建全网态POI

每个应用/元服务最多支持添加2000个POI位置。

#### 创建单个POI

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中选择您的元服务。
3. 左侧菜单栏选择“基础服务 > 近场服务 > 近场管理”，进入近场管理主界面。
4. 选择“POI管理”页签，点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/BTHZoJ6KTY653SpO9nNAXg/zh-cn_image_0000002719089108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C9562B28DAAF3F72F74EF3DBC4BC65B12AEFEFF4065343A63DB06FAD18F6A6F)
5. 在“新建POI”页面，“使用场景”选择“全网”，“位置名称”处输入位置关键词，选择您需要的地点，并根据需要设置该POI位置的“位置标识”（需确保在App中全局唯一），然后点击“发布”。发布后，该POI为“已激活”状态，可以被近场服务关联使用。若点击“保存”，该POI为“草稿”状态，将无法被近场服务关联使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/cadLktAuQO61K3-yAaxVkw/zh-cn_image_0000002718929190.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=23BC0D50F8847A9026BFD81A9B333065211C4E0ADCADF2320BBCB54F8326D618)
6. 如果新建POI出现问题，请参考如下方法解决。
  - 未查询到想要的位置信息时，请参考如何反馈位置信息反馈。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/x0P2cpMLT8qlq9JZIMATuw/zh-cn_image_0000002754438565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=A717E23E3F1E47AC966E185A1834D27C3C9FAB03F7DB74297D32B364C1A521EA)
  - POI被其他应用占用时，请参考申请使用已发布的POI反馈。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/lZpT_A_wT1mCV32EXFKZCg/zh-cn_image_0000002719089104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=986D8AA38E8C8D9AB83D5746F45312D0CC709F3F77F918D82EE458D0CFA52167)
  - 提示POI位置信息非法时，请参考邮件模板反馈。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/JJRyX6QPQGKc4EF4d5mFdg/zh-cn_image_0000002718929174.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7DB5EAEF21833C4BE4001DB5FF406A3447A553752B18F9C015E285DCBEA4FEF)

#### 批量导入POI

为提高开发者创建POI的效率，近场服务提供了批量导入POI的功能。每次最多可导入500个POI，如果POI总数超过500但不超过2000上限，可以分多次导入。

1. 进入“POI管理”页面，点击“导入”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/TWn2uvjeQaGoVmzDqmA0Hw/zh-cn_image_0000002719089094.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=E50ED5A4E4ECA080CAAFBE2AE86BDC553F913AC53576A3E86573C898434F0E7B)
2. 在“导入”弹框中，点击“下载导入模板”将模板Excel文件下载到本地。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/VhBCp1iaRl699FYYiVsyqA/zh-cn_image_0000002724717266.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B35B6B47A84B9C062A930D2B9C26C74185DF55B2BE7EB4457BDF8F111F70C79)
3. 按照模板文件中列出的字段和配置要求，填写要导入的POI信息。
  - 模板中的所有字段都必须以文本形式填写。
  - 每个模板文件中填写的POI总数最多支持500个。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/SSbX7Nt8SVGPhTSuBL6a3Q/zh-cn_image_0000002718929196.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA3B876CC98B4C4EE9922223FE304152EE53C84312AFE78F0DD953C934B96F4C)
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
4. 本地模板文件编辑完成后，返回“导入”窗口，点击“![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/nYD1Nl6VTVmzdwE-GPY20g/zh-cn_image_0000002718929194.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=42E3FDD0860BE2290B68980F9A66AF325CE8A18B30F8ED18AF50F2CFBE34F2FD) 选择文件”选择编辑完成的模板文件，然后点击“上传”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/zNAf_XNSTkeZpHe-NVXqzA/zh-cn_image_0000002754235933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B97EFC934B692E46A711548DE18A56CCF69FF7F36323D0F716F23DC61514AB6)
5. 系统对导入的POI数据进行校验，预计耗时5分钟。
  - 如果您要导入的POI总数超过500，可点击“继续导入”，在模板中填写剩余的POI信息并完成导入。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/WjzpXTRsS6yR1CYFKeXVgQ/zh-cn_image_0000002748609091.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=2699A8F8107764FE7658F846563301EBD928F52F04BC844480759705D63854DF)
  - 如果POI导入完成或暂不打算继续导入其他POI，可点击“查看结果”或弹窗右上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/u4ibl2mQRc2uiveVWCZayA/zh-cn_image_0000002748609075.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=6644232647F66C191F8A3498DFD78BCA43792ADB40F215087C484430A810CCEF)，返回到POI列表查看导入的POI信息。此时，可看到已导入POI的状态为“激活中”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/HnLWIOgQSEKSgDs_iwKCaA/zh-cn_image_0000002748529025.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD7AE2B68BB07BFD03B061E00A953B15A30B6D05BF88C5FF3A02E1C51C6EF931)
6. 当系统确认导入的POI为合法数据时，会将POI的状态更新为“已激活”，并同步更新POI的位置ID、城市名称、具体地址等信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/c_fnsw0fT_WvTzfyJLhJzw/zh-cn_image_0000002748609077.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=0660F26472BDD97C844193F9B5A568E99E2C7047892B188C24FAECDBCFB6337A)
  当系统判断导入的POI数据不合法或POI已被其他应用使用时，会将POI的状态更新为“激活失败”。您可点击“激活失败”旁的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/pSEjQNuyTRq1pPNICGQPNw/zh-cn_image_0000002748529019.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=432B8570D30C223F9E346ACF16831C72990CBBB9E25B09DC35833884D2D6E5BF)查看报错信息。如果POI某些信息设置有误，请刷新模板文件后再次尝试导入。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/cFxLwlYMTlqbVa1aUZRi1g/zh-cn_image_0000002748529021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=7144B3633B3802F0E029EFB5317CFB7D2DBC1861311D727F094AB3E97A03C5CF)
7. 如果导入POI出现其他问题，请参考如下方法解决。
  - 出现下图中报错，可能原因有两种：
    - 模板文件中的POI数量超过500。请将多余的POI数据拆分至另一个模板文件中，分批导入。
    - 模板文件格式错误导致系统解析失败。请检查模板文件是否包含非法的列或Sheet页。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/-NDRb6KFQqCv2M8N0hjFIw/zh-cn_image_0000002748529017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=1103486A07EB8F5C33635D42B17120E93B5654FDAD5B67901060DDBF4B43083C)
  - 模板文件中的某些字段为空或格式错误。请点击“下载”下载表格查看失败原因。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/QLlMfoEGQyCGjxDmZwtlPQ/zh-cn_image_0000002754356941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=2759B84495C03B4E18540B2571FAC458CFB11B16AF148866E52D9C5D83A6A35B)
    根据“失败原因”列的描述，如下图所示，修改存在问题的字段后，再次尝试导入。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/fm7BhL4pRGGhCtQwkckMkQ/zh-cn_image_0000002719089114.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=22BE5220D6F36510419C5FD3961F79FEF00178EA77D7E14A854F25930B91262B)
  - POI总数已超过2000上限。请核对POI列表中是否存在冗余的POI。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/YqrWs72GR0OQlTfwImEZEA/zh-cn_image_0000002748529023.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=C708A610B94CD5E88156CA7651B6231FD2612B401DF8B7D8128F52E576C95379)
  - 系统校验POI数据时出现异常。请稍后再尝试导入。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/va5NHN56QleEGHcfdZu1Vw/zh-cn_image_0000002748529001.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=596C54752F2E5CAD958ECA1D027816732988CB1113C8772926E78E604B519121)

#### （可选）批量导出POI

当您需要检查已创建POI的点位信息是否正确时，为提高效率，可以使用近场服务的批量导出POI功能。您可以一次性导出所有POI，也可以通过POI的位置名称、使用场景、状态筛选出某些POI后进行导出。

1. 进入“POI管理”页面，根据需要筛选需要查看的POI。
  - 在搜索框中输入POI位置名称关键词进行模糊筛选。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/AKUh9mpURT6yhlSxqfw0iw/zh-cn_image_0000002719089102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2BC450D4C71AD1AB1F396F9CDFB3B818A27A11E492FDC716C73EFCFDF1D9CAE)
  - 选择POI的使用场景或状态进行筛选。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/Jr1I-pdoRJSyVAxEVRTiTw/zh-cn_image_0000002748529009.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE7C6AEEC700C1B40676037AE060B1FD71479A8A42EB9B4E06D3CFDC970396C5)
2. 完成POI筛选后，点击“导出”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/Qz_AuBw0Smm3zi6F9dvp4w/zh-cn_image_0000002718929198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=42BA89387FDA5EE4933D3AE148E8A6083C4474739AE425B904BCB8E5ACED70AB)
3. 页面顶端显示“导出成功”时，表示POI数据已导出到本地。导出文件以“近场服务POI信息_时间戳.xlsx”格式命名。

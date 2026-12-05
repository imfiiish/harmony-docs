---
title: "新增对象类型"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-database-add-object
fileName: cloudfoundation-database-add-object
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 云数据库"
updated: "2026-11-30 07:06:58"
---
# 新增对象类型

开发者需要基于HarmonyOS 开发者中心创建对象类型。

#### 前提条件

已[开通云数据库服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-enable-database)。

#### 操作步骤

1. 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/)，进入“应用管理”页面。
2. 点击左上角切换至项目控制台，在项目列表中点击需要配置云数据库的项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/Mbz3LEmySo6uhX4tDkT-Pw/zh-cn_image_0000002826632521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D128B4FD873F42B811949376A9EDE83D9097C0E0D116400BFBEFC4EFC9C8F0C)
3. 左侧导航栏选择“开放能力配置 > 云数据库”，进入云数据库页面。
4. 点击“新增”，创建新的对象类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/W73ZZRaHRU-16DTfj8SQEQ/zh-cn_image_0000002826632543.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=B484A8501FC431A40D442A50409FEB45FA903A36681D2981BDEE32CA99D9E2DF)
5. 输入“对象类型名”为“BookInfo”后，点击“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/rTrvFZCXSMyzWIfqqTlrfg/zh-cn_image_0000002826512603.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E967A71AE338BEDF7390395E5A2ADEE62CCA81203AE5FC2C53725C07344B60B)
6. 点击“+新增字段”，新增如下表字段后，点击“下一步”。
  | 字段名称 | 类型 | 主键 | 非空 | 加密 | 默认值 |
  | --- | --- | --- | --- | --- | --- |
  | id | Integer | ✓ | ✓ | – | – |
  | bookName | String | – | ✓ | – | – |
  | author | String | – | – | – | – |
  | price | Double | – | – | – | – |
  | borrowerId | Integer | – | – | – | – |
  | borrowerName | String | – | – | – | – |
  | borrowerTime | Date | – | – | – | – |
7. 点击“+”新增索引，设置“索引名”为“bookName”，点击“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/1qgqT6o2Q5GhcfrNI8YzZw/zh-cn_image_0000002798152608.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF0401B08F5E25EC16601209C46CBB860BCC79367EE8A336D9660F57A46FB4B6)
8. 按照如下要求设置各角色权限后，点击“确定”。
  | 角色 | query | upsert | delete | 说明 |
  | --- | --- | --- | --- | --- |
  | 所有人 | ✓ | ✓ | ✓ | 代表所有用户，包含认证和非认证用户。 该角色默认拥有query权限，可自定义配置upsert和delete权限。如：角色勾选了upsert权限，该角色可在本对象类型中写入数据。 但是，不建议将upsert和delete权限配置给所有人角色。 当对象类型中设置了加密字段之后，表示开启全程加密功能，此时**所有人**角色将不会拥有query、upsert和delete权限，且不允许修改。 |
  | 认证用户 | ✓ | ✓ | ✓ | 经过登录认证的用户。 该角色默认拥有query权限，可自定义配置upsert和delete权限。如：角色勾选了upsert权限，该角色可在本对象类型中写入数据。 当对象类型中设置了加密字段之后，表示开启全程加密功能，此时**认证用户**角色将不会拥有query、upsert和delete权限，且不允许修改。 |
  | 数据创建者 | ✓ | ✓ | ✓ | 经过认证的数据创建用户。 该角色默认拥有所有权限，且可自定义配置所有权限。如：角色勾选了upsert权限，该角色可在本对象类型中写入数据。 每条数据都有其对应的数据创建人（即应用用户），每个数据创建者仅可以upsert或者delete自己创建的数据，不能upsert或者delete他人创建的数据。 数据创建者的信息保存在数据记录的系统表中。 |
  | 管理员 | ✓ | ✓ | ✓ | 应用开发者，主要是指通过HarmonyOS 开发者中心或FaaS（Function as a Service，函数即服务）侧访问云数据库的角色。 该角色默认拥有所有权限，且可自定义配置所有权限。如：角色勾选了upsert权限，该角色可在本对象类型中写入数据。 管理员可以管理并配置其他角色的权限。 |
9. 创建完成后返回对象类型列表，可以查看已创建的对象类型。
10. 勾选创建的BookInfo对象类型，点击“导出”。若不勾选对象类型，默认导出所有对象类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/idOzhIa3Qaucc7RrBlj1gg/zh-cn_image_0000002797992678.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=8876B8A067502238F887128AB8989FE483CC5979A474D39A632DFC76BB012878)
11. 导出“json格式”文件，点击“确定”。后续[引入对象类型文件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-database-add-file)时，需要使用此文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/XSKMPgXaRPmsasoCnbXmnQ/zh-cn_image_0000002826632545.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=B31817E54F826ACB630C2EE62114826B4904E5CADC25F48661DF1487748A552B)

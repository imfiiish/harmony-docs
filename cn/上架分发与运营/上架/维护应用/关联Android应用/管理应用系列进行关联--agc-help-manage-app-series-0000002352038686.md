---
title: "管理应用系列进行关联"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-manage-app-series-0000002352038686
fileName: agc-help-manage-app-series-0000002352038686
lang: cn
section: "上架分发与运营 > 上架 > 维护应用 > 关联Android应用"
updated: "2026-10-09 13:45:46"
---
# 管理应用系列进行关联

应用系列是指您可将同一应用的不同变体（如：HarmonyOS版本、Android版本、元服务等不同格式），关联在同一个应用系列里面，有助于提升您的应用分发量及用户跳转体验。

当用户设备升级至HarmonyOS 5及以上版本时，可以通过应用系列里的关联关系，快速将设备上的Android应用自动替换为HarmonyOS应用，并完成用户数据迁移。

管理应用系列存在如下限制条件：

- 只有在中国大陆注册的开发者团队账号才可以关联应用系列。
- 只能将本人开发者账号下已上架的应用添加到应用系列。
- 只有全网状态的应用，才支持维护应用系列关系。
- 为保障用户体验的稳定性，一个应用在一个自然年度内，最多只能修改1次关联的应用系列，请慎重操作关联。

HarmonyOS 开发者中心会根据相关性判断，将部分满足条件的应用自动加入到同一应用系列内，您可以在此基础上，自行维护管理应用系列。

#### 管理应用系列

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中筛选您的应用。
3. 左侧导航栏选择“分发 > 更多服务 > 应用系列管理”，进入“应用系列管理”界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/xW-kqQouRVSkcBHEs7ZEjw/zh-cn_image_0000002735797382.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=F31C5DED55D544F7C6FF4E19F8C00F88CF2B543D30C2A3049663B66E6EDA28B4)
4. 点击“创建应用系列”，输入一个与众不同的名称，以方便您区分不同的应用系列，点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/7zFXlXqPRoucrtfFsPbVUw/zh-cn_image_0000002748610441.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=14816AF49D9079526DD41754E47F218EAA4CC62E90348837B334A1C9AE2096AC)
5. 创建应用系列后，列表中会出现一条应用系列，此时应用系列里还没有关联任何应用，点击“添加”加入应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/xBbjLEjWRRGiM3y3UJQfaQ/zh-cn_image_0000002765316825.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D5BDAFFB169C0B7131C981FE13C0903891FAD15A921B7E16F19F74A9E85E211)
6. 选择“支持添加的应用”，系统将为您筛选出符合添加规则的应用范围，您可以在此范围内，选择合适的应用添加到系列中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/EU4IPa3mSDy2rxbOUG7iuQ/zh-cn_image_0000002769141445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=1929DB8FC7896F3796A789D1E6C4DD42DE6C6E00950EF7D44AA447C44EE11242)
  | 参数 | 说明 |
  | --- | --- |
  | 应用范围 | 默认选择“支持添加的应用”。 选择“支持添加的应用”，则“添加应用”可以选择开发者账号下满足规则的在架态应用。选择“全部应用”，则“添加应用”可以选择开发者账号下的全部应用。 |
  | 添加应用 | 选择需要添加到应用系列的应用。 |
  | 应用包名 | 选择需要添加到应用系列的应用对应的应用包名。 若“添加应用”选择应用后，则“应用包名”可以选择该应用下的应用包名。若“添加应用”不选择，则“应用包名”同样根据“应用范围”的选择展示相应的包名。 |
  | 应用类型 | 应用名称和应用包名确认后，应用类型自动带出。 |
  | 支持设备 | 应用名称和应用包名确认后，支持设备自动带出。 |
  | 附件 | 上传可以证明添加应用与应用系列中已存在其他应用具有关联性的材料，用于华为方审核。 支持上传PNG格式图片，不超过10MB。 |
  | 备注 | 必填，说明添加应用与应用系列中已存在其他应用具有关联性，不超过500字符，用于华为方审核。 |
7. 选择“Android未上架应用”，可通过上传APK格式的应用包关联未在HarmonyOS 开发者中心上架的Android应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/HjsTel3iQA-SmO9IyQlKnQ/zh-cn_image_0000002739582100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=75C49A92B1F9F2472BAA1547D638B1D917B90C5F48073E5AA7DDA0C3D654EF08)
  | 参数 | 说明 |
  | --- | --- |
  | 应用名称 | 输入需要添加到应用系列的应用名称。 |
  | 软件包 | 上传需要添加到应用系列的.apk文件，不超过4GB。 |
  | 支持设备 | 勾选软件包所支持的设备类型，支持多选。当前应用系列仅支持手机和平板。 |
  | 附件 | 上传可以证明添加应用与应用系列中已存在其他应用具有关联性的材料，用于华为方审核。 支持上传PNG格式图片，不超过10MB。 |
  | 备注 | 必填，说明添加应用与应用系列中已存在其他应用具有关联性，不超过500字符，用于华为方审核。 |
8. 如需要在应用系列添加鸿蒙In-house应用，“应用范围”请选择“全部应用”，“应用类型”选择“鸿蒙In-house应用”，系统将为您筛选出符合添加规则的企业发布应用范围，您可以在此范围内，选择合适的应用添加到系列中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/EuDnxvBTSaKoR1_R71d5ZA/zh-cn_image_0000002739422212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E33DAF457375680CC78C9CD07BF002B3FA43AEC64CD086C7F2CAA7A79BC9219)
  | 参数 | 说明 |
  | --- | --- |
  | 应用名称 | 输入需要添加到应用系列的应用名称。 |
  | 应用包名 | 选择需要添加到应用系列的应用对应的应用包名。 选择“应用名称”后，则“应用包名”可以选择该应用下的应用包名。若未选择“应用名称”，则“应用包名”同样根据“应用范围”的选择展示相应的包名。 |
  | 企业官网下载地址 | 输入该鸿蒙In-house应用在企业官网的下载地址。 |
  | 支持设备 | 勾选软件包所支持的设备类型，支持多选。当前应用系列仅支持手机和平板。 |
  | 附件 | 上传可以证明添加应用与应用系列中已存在其他应用具有关联性的材料，用于华为方审核。 支持上传PNG格式图片，不超过10MB。 |
  | 备注 | 必填，说明添加应用与应用系列中已存在其他应用具有关联性，不超过500字符，用于华为方审核。 |
  已加入应用系列内的应用，不支持移出，有问题可以联系[华为客服](https://developer.huawei.com/consumer/cn/support/feedback/#/)。

#### 审核应用系列

提交审核的应用系列审核时长大约10个工作日，审核结果将通过互动消息反馈。

#### 删除应用系列

当应用系列内仅剩1个或0个应用时，才支持删除。

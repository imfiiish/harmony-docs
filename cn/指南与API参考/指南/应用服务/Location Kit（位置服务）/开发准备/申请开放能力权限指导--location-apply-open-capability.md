---
title: "申请开放能力权限指导"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/location-apply-open-capability
fileName: location-apply-open-capability
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Location Kit（位置服务） > 开发准备"
updated: "2026-11-30 07:07:34"
---
# 申请开放能力权限指导

#### 开放能力申请准备

请先参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)完成基本准备工作，再继续以下开放能力准备项。

本文涉及的开放能力仅面向已完成企业实名认证的开发者开放，暂不支持个人开发者申请。

企业开发者需根据实际业务场景提交申请，经审核通过后方可使用相应能力。

#### 室内高精度定位

为了更好的用户体验，系统侧对室内高精度定位服务功能做了权限保护处理，使用相关接口开发者需先提交“室内高精度定位”能力开关的申请，请在申请通过后，再使用该能力。

室内高精度定位仅支持商场、高铁站、机场和医院等场所，支持的建筑列表如下。

[支持室内定位建筑列表](https://openlocation-portal-drcn.partner.petalmaps.com/indoormap/index.html#/homePage)

在这些建筑中支持楼层识别，定位精度约10~20米左右。

未开通室内高精度定位服务时Location Kit仍然支持在室内场景进行网络定位获取定位结果。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，选择“开发与服务”。
2. 在项目列表选择项目，并在应用列表下选择需要申请室内高精度定位功能的应用。
3. 进入“项目设置 > 开放能力管理”页面，选择能力名称为定位服务（HarmonyOS NEXT），然后点击“室内高精度定位”对应的“申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/DQkVnq2XQNWSq8wdoaBd2g/zh-cn_image_0000002797992814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF75F210BABD192284217B24F18A00535D600382A354ADCED36FF4F4B1EB60A8)
4. 参考“申请原因”中的模板，提供申请必需的相关信息，包括应用介绍、使用场景、申请用途，然后点击“提交”按钮。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/91wUkqljQyG0qKSIwAjpnw/zh-cn_image_0000002826632681.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7B72325713767E6A4EFFFFC4887FFEB250313FB9F4BD758BC8C1DBD1D826AFB)

返回“开放能力管理”页面，原“申请”变为“申请中”，1~3个工作日内反馈申请结果，请留意互动中心的“服务开通申请”信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/qahzaOCLQ5aILS7vYeJkRA/zh-cn_image_0000002826512739.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=39C686B77BC3A75C38A611E50CF393C25C3B6AB59C3DD1F1E0CD800F8AA6416A)

申请通过后，互动中心会发送通知给您，同时“申请中”会变为置灰显示的“申请”，至此，应用已成功开启室内高精度定位开放能力。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/RIloP02yQC6EHxA-we4CFg/zh-cn_image_0000002798152744.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=04DE2246422A58BAC41EA788F4BD6E607663252FDED0AABC31A70A78A8FC9A88)

#### 位置语义

为了更好的用户体验，系统侧对位置语义服务功能做了权限保护处理，使用相关接口开发者需先提交“位置语义”能力开关的申请。

若您的鸿蒙应用需感知用户周围的位置语义（如店铺、地铁站等）信息，请在申请通过后，再使用该能力。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，选择“开发与服务”。
2. 在项目列表选择项目，并在应用列表下选择需要申请位置语义功能的应用。
3. 进入“项目设置 > 开放能力管理”页面，选择能力名称为定位服务（HarmonyOS NEXT），然后点击“位置语义”对应的“申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/Krytbdy5RCiRubZTGy1yXA/zh-cn_image_0000002797992814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=1431BB5F204AD616A3D775C5F0018A3BA7D8DC7FBDD31F3DFE2200A907E5BC87)
4. 参考“申请原因”中的模板，提供申请必需的相关信息，包括应用介绍、使用场景、申请用途，然后点击“提交”按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/-pNAKjY8Q8inthiwj2SUFw/zh-cn_image_0000002797992816.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=1160243B6015A4481BCB6027912B39A7F59B1874D1B9539823DDC90EEB969522)
  返回“开放能力管理”页面，原“申请”变为“申请中”，1~3个工作日内反馈申请结果，请留意互动中心的“服务开通申请”信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/EhahdMZeTjq4ZB22iIZWMg/zh-cn_image_0000002826632683.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=A60EBABCBA93BE0AD4FAB7115B48047DAF3A453D1CFFFD69B62CD5AED2996685)
  申请通过后，互动中心会发送通知给您，同时“申请中”会变为置灰显示的“申请”，至此，应用已成功开启位置语义开放能力。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/dNB9raHDRdSChFUNUsn0CQ/zh-cn_image_0000002826512741.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E8FCE3D8E93AA43775C808F21BC0BCE02BC7826B2BACAE6D13BE1F2011F5435)

#### 围栏后台唤醒

基于安全考虑，系统侧对围栏后台唤醒功能做了权限保护处理，使用相关接口开发者需先提交“围栏后台唤醒”能力开关的申请。

若您的鸿蒙应用在后台状态下需要接收用户进出围栏的事件通知，请在申请通过后，再使用该能力。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，选择“开发与服务”。
2. 在项目列表选择项目，并在应用列表下选择需要申请围栏后台唤醒功能的应用。
3. 进入“项目设置 > 开放能力管理”页面，选择能力名称为定位服务（HarmonyOS NEXT），然后点击“围栏后台唤醒”对应的“申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/Yi3a2wbARouFexU0gZgRNg/zh-cn_image_0000002797992814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BEC18E1546B8FEAC9E74EA676E091BF6FD7862FF34C2EAFB8996B8169E45F9E)
4. 参考“申请原因”中的模板，提供申请必需的相关信息，包括应用介绍、使用场景、申请用途，然后点击“提交”按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/UHOjpqEySsu5z_pWeULNww/zh-cn_image_0000002798152746.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=99AA517859B8194922EF15D1765D4914669B7817AAF8F13098E2F1DB6532D977)
  返回“开放能力管理”页面，原“申请”变为“申请中”，1~3个工作日内反馈申请结果，请留意互动中心的“服务开通申请”信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/KvmeohEERMCR0x2zVUDCMA/zh-cn_image_0000002797992818.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DAE133D339A99C5547DFF6D151A2F2F853E3CF2DFF2D3FCB3FB02798A3EA952)
  申请通过后，互动中心会发送通知给您，同时“申请中”会变为置灰显示的“申请”，至此，应用已成功开启围栏后台唤醒开放能力。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/RkrOT5N6QBeTJYTqPUDRYA/zh-cn_image_0000002826632685.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=02690D4FB5DFFB520878985AB463CF16D49BE1D2B6F1E137E3DEBE5698EADE66)

#### 获取蓝牙扫描信息

基于安全考虑，系统侧对获取蓝牙扫描信息功能做了权限保护处理，使用相关接口开发者需先提交“获取蓝牙扫描信息”能力开关的申请。

若您的鸿蒙应用需获取用户周围的蓝牙扫描信息，请在申请通过后，再使用该能力。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，选择“开发与服务”。
2. 在项目列表选择项目，并在应用列表下选择需要申请获取蓝牙扫描信息功能的应用。
3. 进入“项目设置 > 开放能力管理”页面，选择能力名称为定位服务（HarmonyOS NEXT），然后点击“获取蓝牙扫描信息”对应的“申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/0dl2BpIeSuSHUhSIyDZ6ww/zh-cn_image_0000002797992814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=36B3CE36733D74C7ACA81B75C32742822CD23E8516D0A06DB0F860393A22489F)
4. 参考“申请原因”中的模板，提供申请必需的相关信息，包括应用介绍、使用场景、申请用途，然后点击“提交”按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/3aBsSEcjRk2VR3tYxAUjQw/zh-cn_image_0000002826512743.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBF0F67547783B35F2844741394F2FB1C4FCB8627790EE11A26F092C4D77094E)
  返回“开放能力管理”页面，原“申请”变为“申请中”，1~3个工作日内反馈申请结果，请留意互动中心的“服务开通申请”信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/2LbP9o1tSgW4xfh4YXisvA/zh-cn_image_0000002798152748.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=10AFA2FBB8DA4357D720C3A1E051C9464B5D2670E76589B603B33009697A18FD)
  申请通过后，互动中心会发送通知给您，同时“申请中”会变为置灰显示的“申请”，至此，应用已成功开启获取蓝牙扫描信息开放能力。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/auVKvlFNR3uWgr3IFN6PMw/zh-cn_image_0000002797992820.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9A6E810D407DB7B48DCF11638CF00383740DD67EB33EA3A0955679007C52097)

---
title: "应用市场提交版本时报错，软件包中含有不允许使用的权限，怎么定位"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-appgallery-73
fileName: faqs-appgallery-73
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 应用市场服务（AppGallery Kit）"
updated: "2026-10-27 03:02:35"
---
# 应用市场提交版本时报错，软件包中含有不允许使用的权限，怎么定位

#### 问题现象

应用市场提交版本时报错"软件包中含有不允许使用的权限"，如何获知是什么权限有问题？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/YqHKO0kUSgSiFSiUq0kohg/zh-cn_image_0000002628554524.png?HW-CC-KV=V1&HW-CC-Date=20261205T121449Z&HW-CC-Expire=31536000000&HW-CC-Sign=0043A52518DE78ADF85A123305643E6B28A6EC246F8B31FD24D0A9F2EAB7D829)

#### 背景知识

开发者[上传软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-atomic-upload-pkg-0000002293811142)时，HarmonyOS 开发者中心会对上传的包进行基础合法检测并展示检测结果。

#### 问题定位

开发者可通过软件包管理页面，点击**报告**，查询详细的检测报告。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/zuteC2Z1QnK3zF6DtUjW2A/zh-cn_image_0000002658913843.png?HW-CC-KV=V1&HW-CC-Date=20261205T121449Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8B86E383D89F0C35118A2B04759143BADAD851A41742FE768B6A051B04CC8CF)

在检测结果页面，鼠标放置或点击修改意见一栏，即可看到详细的修改意见。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/Ni0341Q3TGaGM5CmJn7L3Q/zh-cn_image_0000002658793901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121449Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FEDD8EDB1A9EAD33AE4C9DE1B6CFFFF29517E807DC75D5DF5A801E3C6E2B434)

#### 分析结论

元服务软件包审核，扫描出权限ohos.permission.APP_TRACKING_CONSENT不允许使用。

#### 修改建议

项目工程中移除权限ohos.permission.APP_TRACKING_CONSENT。

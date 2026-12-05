---
title: "如何解决应用向用户索取权限使用目的说明不明确等问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-appgallery-14
fileName: faqs-appgallery-14
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 应用市场服务（AppGallery Kit）"
updated: "2026-10-27 03:02:26"
---
# 如何解决应用向用户索取权限使用目的说明不明确等问题

#### 问题现象

应用审核被驳回，驳回意见如下：“应用在运行时，向用户索取（位置）等权限，权限申请的使用目的说明不明确、不准确，不符合相关法律法规要求，参考：[应用审核指南-用户隐私](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50104#section599875815368)”。

#### 解决方案

当前案例中，应用需要向用户索取位置权限，基于当前用户位置，展示距离用户最近的银行网点。

参考：[APP常见个人信息保护问题FAQ-权限索取行为-未同步告知权限申请的目的](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/faq-05#section14527552182911)。

- 修改前，向用户索取位置权限时，没有说明权限申请的使用目的，仅说明“获取地理位置信息”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/y1aPqMOrTP2veiS9xjjPbw/zh-cn_image_0000002628394580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121448Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD0C1529680B4F5D1C8DEA6BACEF62C3024EBC0EC5EC2BCAC5D9D0D8D9BC98D8)
- 修改后，向用户索取位置权限时，说明“查询附近网点，显示当前位置等功能需要访问您的定位权限，请允许授权后体验更多功能”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/WvhzdliQSxmKoKoIvnZYHg/zh-cn_image_0000002628554470.png?HW-CC-KV=V1&HW-CC-Date=20261205T121448Z&HW-CC-Expire=31536000000&HW-CC-Sign=D09A8B2BFC5217B2FA3FCC1C2D6B711D7B0AF357C9BBADCF19530027FEDD83AB)

应用需要在module.json5配置文件的requestPermissions标签中声明reason属性，对应上图权限申请的使用目的：

参考：[应用权限管控-申请应用权限-声明权限-声明样例](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions#声明样例)。

#### 总结

1. APP在申请敏感权限时，应同步说明权限申请的使用目的，包括但不限于申请权限的名称、服务的具体功能、用途。
2. 告知方式不限于弹窗、蒙层、浮窗、或者自定义操作系统权限弹框等，且权限申请使用目的说明不应自动消失。
3. 排查应用内所有的权限申请行为，确保不存在类似问题。

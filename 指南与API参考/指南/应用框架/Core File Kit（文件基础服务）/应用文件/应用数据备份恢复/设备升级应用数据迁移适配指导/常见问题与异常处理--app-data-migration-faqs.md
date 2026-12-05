---
title: "常见问题与异常处理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-data-migration-faqs
fileName: app-data-migration-faqs
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Core File Kit（文件基础服务） > 应用文件 > 应用数据备份恢复 > 设备升级应用数据迁移适配指导"
updated: "2026-11-30 07:12:49"
---
# 常见问题与异常处理

#### 应用数据迁移暂停

**问题现象1**

在数据加载界面，应用数据迁移暂停。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/d_4daCGxS3SZee1ig4uO5w/zh-cn_image_0000002798151848.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AFD71C2181A490FB1E4E7CED8929F57FE2D10DED68DDF7E7D78774F9EEE0755)

**可能原因**

应用数据迁移的过程中需要使用到网络，当前终端设备网络不可用，导致数据迁移暂停。

**解决方法**

单击“稍后连接WLAN加载”按钮，进入桌面后连接网络，终端设备网络可用后，恢复应用数据迁移。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/HmHrGbAkRy2g3ENs2iS97A/zh-cn_image_0000002797991918.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=10A1D5C31E56B036145292A18264BE3DD114AB7EAF192144D74AF50571B8D62A)

**问题现象2**

进入桌面之后，若应用数据迁移还未结束，可通过通知栏进入应用加载界面查看加载进度

在应用加载界面，应用数据迁移暂停。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/iFZoJsobQvihZJ0ndZ2m_g/zh-cn_image_0000002826631789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BF55E5F82EC93F943FC9ADE7D5E5738CF323A402DD93F0194D7FE2E7467AADE)

**可能原因**

应用数据迁移的过程中需要使用到网络，当前终端设备网络不可用，导致数据迁移暂停。

**解决方法**

单击“稍后连接WLAN加载”按钮，进入桌面后连接网络，终端设备网络可用后，恢复应用数据迁移。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/ocmKj0Y5QXW3utlKr2OdkA/zh-cn_image_0000002826511847.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A5360EE7E3655EB3078DFDD373EA15FDE9DCBEDE816D8854B00FB7BE89F6749)

#### 应用数据迁移执行十五分钟后失败

**问题现象**

应用数据迁移执行十五分钟后显示失败。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/15x_DoCJRLCiZlMV1O-i3w/zh-cn_image_0000002826631787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=34CE90F8B354815C5EC768B85F4B6BF9781F9E769C7B2B660F243A008361E8DB)

**可能原因**

单个应用数据迁移执行超过十五分钟，超过设定的单个应用最长数据迁移时间，任务执行失败。

**解决方法**

请优化应用BackupExtensionAbility的代码实现，在十五分钟内完成应用数据迁移。

已接入“数据迁移框架”的应用完成数据迁移后，才可以被消费者使用。尽可能快的完成应用数据迁移，可以带给消费者更好的体验。

#### 启动迁移按钮无法点击

**问题现象**

在迁移调试界面，输入应用包名后启动迁移按钮无法点亮。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/65lL3ddrRmWCOs2sVSElLw/zh-cn_image_0000002798151850.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FD0220358C46AEB54CE11085AB75AEBCF3BE1092F0DD8567107BBBE4A60F8D9)

**可能原因**

迁移调试工具版本过低（版本号低于6.0.0.190）。

**解决方法**

请参考[开发者自验证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/adaptation-process#开发者自验证)下“迁移调试”工具获取方式，申请最新版迁移调试工具。

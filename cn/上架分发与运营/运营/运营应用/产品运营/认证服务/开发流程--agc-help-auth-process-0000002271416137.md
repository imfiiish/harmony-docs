---
title: "开发流程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-process-0000002271416137
fileName: agc-help-auth-process-0000002271416137
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务"
updated: "2026-10-09 13:46:02"
---
# 开发流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/cj0rEx7LS0iizR4Ts4MT1Q/zh-cn_image_0000002725034816.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DCE2EB1FCFDE9D425AE33B04D2901CBC93CB1CB8349DE67C89A747DE58D2AB8)

| 序号 | 任务 | 说明 |
| --- | --- | --- |
| 1 | [创建应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506) | 如需在华为应用市场发布应用，或者使用HarmonyOS 开发者中心提供的各类服务，首先要在HarmonyOS 开发者中心为您的软件包创建对应的HarmonyOS应用，从而为HarmonyOS应用生成一个唯一的APP ID。 |
| 2 | [开通认证服务](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-enable-service-0000002271422405) | - |
| 3 | [获取agconnect-services.json文件](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-obtain-files-0000002236343310#section99771326132714) | - |
| 4 | [集成SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-integration-sdk-0000002236337006) | 在工程中集成基础SDK以及认证服务SDK。 |
| 5 | 根据业务需要，实现不同账号的登录认证。 [手机号码](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-phone-0000002271416141) [邮箱](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-email-0000002236496830) [华为账号](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-hwaccount-0000002236337010) [自有账号](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-self-0000002271496193) [匿名账号](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-anonymous-0000002271416145) [关联账号](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-linkaccount-0000002236496838) | - |
| 6 | [登出](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-logout-0000002236337014) | 当用户不需要使用应用，或者需要切换其他账号登录认证时，可以进行登出。登出后，端侧保留的用户信息和Token将被删除。 |
| 7 | [销户](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-deregistration-0000002271496197) | 当用户需要注销当前账号时，可以进行销户。 |

---
title: "检查测试手机设置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-check-test-phone-settings-0000002408164645
fileName: agc-help-check-test-phone-settings-0000002408164645
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > POI接入小艺建议场景 > 使用自有真机测试"
updated: "2026-10-09 13:46:22"
---
# 检查测试手机设置

测试近场服务之前需要您开启手机相关权限，并且添加“小艺建议”到桌面，以便接收近场测试推送内容。

1. 根据应用类型以及应用或元服务上架情况进行相应处理。
  - 应用类型是HarmonyOS应用
    如果您的应用已上架，则进入华为应用市场下载至测试手机并安装应用。
    如果您的应用尚未正式上架，则通过[邀请测试](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-invite-test-overview-0000002287701773)的方式下载至测试手机并安装应用。
  - 应用类型是元服务
    如果您的元服务已上架华为应用市场，则跳过本步骤。
    如果您的元服务尚未上架华为应用市场，则通过[邀请测试](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-invite-test-overview-0000002287701773)的方式将未上架的元服务加载至测试手机。
2. 测试手机登录华为账号，且须确保华为账号绑定的手机号已添加到测试用户列表中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/tS9Y6KI9SkeA2bQyLFOA_A/zh-cn_image_0000002748529867.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9EB15413B87114A1E334FF67471EFDBCDB50365C7FEEAFE55F460D923708EBB)
3. 测试手机开启意图框架调试开关。操作路径：设置 - 系统 - 开发者选项 - 意图框架调试，开启“意图框架调试”开关。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/wn31b9WkSCeUwqyw_8JOxg/zh-cn_image_0000002719089960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=073F2E057BDA336270829BD8CD86597AF30CEEC2488C656C467409A316BD0D4C)
4. 打开系统位置权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/VvB3yPxBTyaqme7i11pUnA/zh-cn_image_0000002718930042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=96725C8B125345726F6FA96571F5CFB05702B931F648D9582F4B76149822CE44)
5. 打开小艺App，开启如下两个开关。
  - “个性化推荐”开关。
    操作路径：小艺App - 点击右上角头像 - 设置 - 个性化推荐 - “个性化推荐”开关。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/9U3sJCemTymWrqEg_tl-2A/zh-cn_image_0000002748609943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB8CF9DFC28602858800C72737BF84B722AE947652BC0568986422B15F7749D7)
  - “基于位置信息提供服务”开关。
    操作路径：小艺App - 点击右上角头像 - 设置 - 其他 - “基于位置信息提供服务”开关。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/j3aH7g60RZW9nvUfYckbOA/zh-cn_image_0000002719089962.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=455BEDD696F50C1D7919E2851F22CD951CD66E5F0F6DE970432C9783F640C614)
6. 添加“小艺建议”到桌面。
  操作路径：设置 - 小艺 - 小艺建议 - 添加“小艺建议”到桌面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/K2FQ6AF_S1mh1RaZhA-inQ/zh-cn_image_0000002748609939.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=17529134F86F6D32408A0E79D822844484E396433AF4448586037F033774C22A)
  请先点击“添加“小艺建议”到桌面”，通过左右滑动选择2*2和4*4卡片（目前不支持在2*4卡片中出卡，所以请确保不要选择2*4卡片）。然后点击“添加至桌面”，将两种尺寸的卡片均添加至桌面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/q5PXgnlQS6i2BMdMVnTW5A/zh-cn_image_0000002718930040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C66A5B5547668A63740A4FE55C29EE6E489A76E0D098250894FB7BBABDB681C) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/Onp2MffWR2Wn5x7a3W5-5A/zh-cn_image_0000002748609945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D865D13DBBDA2EA728D2B11F794B55227A4F99A70CC7474133E0C6468069155)

---
title: "检查测试手机设置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-beacon-check-test-phone-settings-0000002423146554
fileName: agc-help-beacon-check-test-phone-settings-0000002423146554
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > 信标设备场景 > 使用自有真机测试"
updated: "2026-10-09 13:46:24"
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/Jzj3SwOoRGiWQhGDZMuMbg/zh-cn_image_0000002748529867.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C8D68DE2C2CD0C770C109BDAC8B9F74456D4CFBFC321AB7C7CAEA52DF760B77)
3. 测试手机开启意图框架调试开关。操作路径：设置 - 系统 - 开发者选项 - 意图框架调试，开启“意图框架调试”开关。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/LXnrSDESS9OrbgPxum_JYw/zh-cn_image_0000002719089960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F902AB63E92E08CA9536AD490296603C367269570E57714BBFF91F79BDE46AB)
4. 打开系统位置权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/Qcx9-3FqRlKn36Y2nByiyw/zh-cn_image_0000002718930042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=B687BCAD6C66B36CD29F22C90319446ACFAB9E02A588D4963DC321FFA9577BCB)
5. 打开小艺App，开启如下两个开关。
  - “个性化推荐”开关。
    操作路径：小艺App - 点击右上角头像 - 设置 - 个性化推荐 - “个性化推荐”开关。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/RlHlFRTVTyq1NcwMPJOjQA/zh-cn_image_0000002748609943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=22993F6E7F5BE67FA7082B8A6FA57E49FA9BDAE1F8BD25C80AC89D06BED92C11)
  - “基于位置信息提供服务”开关。
    操作路径：小艺App - 点击右上角头像 - 设置 - 其他 - “基于位置信息提供服务”开关。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/mQ-NW-QPTDKYIEVfBXYADw/zh-cn_image_0000002719089962.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE1FCC508DBB444DA744A454A2FAA9DF96947E3B612C549109B6888046E8FDDA)
6. 添加“小艺建议”到桌面。
  操作路径：设置 - 小艺 - 小艺建议 - 添加“小艺建议”到桌面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/NiHic0V-Rs6ZEWwu79-j6Q/zh-cn_image_0000002748609939.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0A0DC8C1DFB0B8E807F8057DFEF51F190A6A99BD8CB9CF9B755942578AFCE0C)
  请先点击“添加“小艺建议”到桌面”，通过左右滑动选择2*2和4*4卡片（目前不支持在2*4卡片中出卡，所以请确保不要选择2*4卡片）。然后点击“添加至桌面”，将两种尺寸的卡片均添加至桌面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/urWC6a0xRjCwySf2Pqd3wA/zh-cn_image_0000002718930040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D3C01C092035ED187B10936D40667325554CBF7007D423AE47BB2824386B70F) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/l4N_4lJeQjKcW9XmKP49Ag/zh-cn_image_0000002748609945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=57BD1257C17348C176BA9C060A9FAFE34C7BA915DC06963946481D3F1722BFEF)

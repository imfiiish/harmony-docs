---
title: "登录华为开发者账号后，提示需要实名认证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-running-1
fileName: faqs-app-running-1
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用运行"
updated: "2026-10-27 03:14:36"
---
# 登录华为开发者账号后，提示需要实名认证

**问题现象**

使用本地模拟器时，需用实名认证的开发者账号登录授权。若账号未实名认证，本地模拟器会提示需要实名认证。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/W0n4zjAkSCy0biNeDypg0g/zh-cn_image_0000002624478746.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=148E48E88CD53D1457C5637454BF616494C0A7B46FD97A60A0346B7B63C4B378)

**解决措施**

原因包括以下两种情况：

- 华为账号未实名认证，请开发者按照如下步骤进行处理。
- 刚完成实名认证但认证未生效，开发者可根据步骤4清除浏览器Cookie后重试。

1. 点击上图中的**Verify Identity**，前往开发者联盟实名认证。
2. 根据浏览器界面提示进行实名认证，具体指导可以参考[实名认证介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-verification-introduction-0000002752607793)。个人开发者可以选择银行卡认证或者身份证认证。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/LmYbkCidQiizdmqU9gghCg/zh-cn_image_0000002654798107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DD0F4EFC5D2BB4B77E18DF5B7B832F3CFB6BC7DC3B2932749953A4C7B9A33FA)
3. 认证完成后，在DevEco Studio界面，点击右上角个人中心，点击Sign out退出，重新登录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/shgigK_FRcy0lWslwNbNKA/zh-cn_image_0000002624638656.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=07322441936CC4244840C91B1691378BDBDE21CAC94656614F76260309E0C6C0)
4. （可选）如果实名认证后重新登录，仍提示需要进行实名认证，可清除浏览器 **Cookie（快捷键 Ctrl+Shift+Del）**后重试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/bKyUmvJbRd6c4P_MYPw_Yg/zh-cn_image_0000002654838059.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=F43AFCF18D6EA4E51400C31B8B02CF5274DD64479E7634AFA98DE2FF2AE2EC7B)

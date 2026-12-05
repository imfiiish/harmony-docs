---
title: "删除设备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-delete-device-0000002248111074
fileName: agc-help-delete-device-0000002248111074
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理设备"
updated: "2026-10-09 13:44:42"
---
# 删除设备

当后续不再使用某个已注册的设备时，您可以将该设备从列表中删除。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 设备”，进入“设备”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/pfY1TjGJTy6YerN786jr6w/zh-cn_image_0000002753359057.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=40C8C5F2B3FC49FF7FCCD773D379E9C60B29B86957E81EA37280C20E68B70EAA)
3. 勾选一个或多个需要删除的设备，点击“批量删除设备”，在弹出窗口中点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/syFAmGRuTxeG1pUu7whpjQ/zh-cn_image_0000002723761794.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=C87C0A9BDC7CE9F1DCC6E96633D64F46BCE37919CE17C89BADA2BF3185457671)
  若提示“部分设备已被HarmonyAppProvision使用，无法删除”，表示设备已被Profile绑定。参考如下操作解绑：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/uatY_P8USOOO6M3B8IkSow/zh-cn_image_0000002748529899.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=24E980CE10581CF951448DCE13DC6259373DE1B97AE02F81509CB9C06E8822AA)
  1. 左侧菜单选择“Profile”。
  2. 点击待解绑的Profile的“编辑设备”。
  3. 取消勾选待删除的设备，将设备与Profile解绑。
4. 返回设备列表，可查看设备删除情况。
  - 如设备在添加后一年内被删除，该设备将置灰显示且不再可用，效果如下图所示，但仍占用此一年的设备名额。设备添加时间满一年后，该已被删除的设备将被自动从列表中清除，清除后该设备不再占用设备名额。如设备在添加一年后被删除，该设备将直接从列表中清除，也不再占用设备名额。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/7LuXDpuPRamnR4JqaiskkA/zh-cn_image_0000002723762954.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=842B8FFE52520B1A21516E372E2C3382578D5F88940DC482AA1842686AE8618B)
  - 如您想重新添加在一年内被删除的、置灰显示的设备，可以通过添加单个设备或者批量导入设备的方式，重新编辑新的设备名称，输入原UDID，即可添加成功。需要注意的是，设备的注册时间依然以首次添加时间为准。

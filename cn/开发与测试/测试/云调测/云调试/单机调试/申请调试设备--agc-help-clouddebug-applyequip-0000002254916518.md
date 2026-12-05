---
title: "申请调试设备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-applyequip-0000002254916518
fileName: agc-help-clouddebug-applyequip-0000002254916518
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云调试 > 单机调试"
updated: "2026-10-09 13:45:04"
---
# 申请调试设备

单机调试场景下，每次可申请1台设备进行调试，以验证应用在指定机型上的表现。

- 云调试的使用高峰期为每天的13点~23点，为避免排队，建议您错峰在8点~12点期间进行软件包调试。
- 系统以账号为维度，每日零点为您提供360分钟的免费额度。如果您添加了团队成员，主账号与成员子账号的优惠时长不共用，各自独立享有系统为其分配的优惠时长。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中点击“切换至项目”，选择需要调试的项目。
3. 在左侧导航栏选择“质量和运维 > 云调试”，进入云调试主界面，点击“单机调试”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/3dSEd9JeRpi0_VRE-Smv0w/zh-cn_image_0000002719090154.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=38FB762AF2BCA6F96378823AA739133C9C2C59067FA1A1567A473A3DAE228D52)

1. 根据实际需求选择设备页签（默认选中“全部”设备类型），点击“筛选条件”，您可以从品牌、系统版本、设备形态、分辨率、上市时间、API Level、是否优惠机型、是否热门机型和是否HarmonyOS 5及以上机型等维度筛选出待调试的机型，鼠标放置在状态为空闲（设备名称后有绿色标志）的设备上方，点击“开始测试”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/XLmI3cgbQCOKZYaZ-eFuRw/zh-cn_image_0000002748530061.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=27A488E3D80BF3F36676872ECEA9CF049C7A4DF90799CA58E0D175B8166D4EDD)
2. 在弹出的“提醒”框中确认剩余额度后，点击“确定”，系统将预扣特定的时间额度。如果设备调试提前结束，则按实际使用量进行扣费结算。
  - 系统按照“优惠时长 ＞ 套餐余额 ＞ 按量付费”的优先顺序扣除调试时间，详见计费优先级说明。
  - 如果剩余的优惠时长额度不足，您可以点击“购买套餐包”订购项目付费套餐，或点击“开通按量计费”根据实际使用量付费。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/ew0mZnfZRcSUdo6WIRAAMw/zh-cn_image_0000002719090162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0B1F4F3F1D8D6CD9E1F70CF13BD414D30FD0FF948D1B11D8BB75672A83BE1C2)
3. 使用优惠时长进行设备调试时，单次调试时长不得超过20分钟。当20分钟调试时长即将用尽时，系统会弹出如下提示框询问您是否需要延长调试时间。
  - 如需延长调试时间且剩余优惠时长额度充足时，请点击“延长一次”，系统将在20分钟基础上再增加20分钟调试时间，您可以继续调试。
  - 如无需延长调试时间，则点击“不需要”，当20分钟调试时长用尽时，系统将释放调试设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/qk4PSJiTTW6IAj0ivXKnDw/zh-cn_image_0000002718930238.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE7D52FEF5652E4EB045C5274E106D06E2AA48CA5E4C31F8B82DC2746F0F8B20)
4. 如您点击了“延长一次”，当40分钟调试时长即将用尽时，系统会再次弹框提示您。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/aTgYXaw5S3mCGfH5gJQAnw/zh-cn_image_0000002719090158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=137EE5D7D8FC9542F3DE882D8D26D6C3B5DB03E5B608C05F46EC93D25CE031E7)
  - 如您点击“我知道了”，当40分钟调试时长用尽时，调试设备将被释放，您需要重新申请设备才能继续调试。
  - 如您点击“购买套餐包”，则可以在弹出的“购买”窗口中购买付费套餐包或开通按量付费。当40分钟调试时长用尽时，调试设备将被释放。您可以重新申请调试设备，并在调试时长即将用尽时，如下图所示，根据实际调试情况选择是否使用付费套餐额度继续进行调试。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/Xn-JzAkfSYCGU3g5gDxgZQ/zh-cn_image_0000002748530065.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6340AFD92830299C472123651C8A053621BFF1773291E4BB5517CC0A8A45F0C)

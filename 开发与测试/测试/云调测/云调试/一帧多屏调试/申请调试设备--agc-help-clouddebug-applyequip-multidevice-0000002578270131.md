---
title: "申请调试设备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-applyequip-multidevice-0000002578270131
fileName: agc-help-clouddebug-applyequip-multidevice-0000002578270131
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云调试 > 一帧多屏调试"
updated: "2026-10-09 13:45:04"
---
# 申请调试设备

如果您的应用支持在多种设备类型（如手机、平板）上安装和使用，可选择一帧多屏调试场景进行调试。

一帧多屏调试场景支持对HAP/APP格式的应用进行调试，每次调试可同时申请2~4台设备，以验证应用在不同机型上的表现，从而提升调试效率，提前发现并解决问题。

- 云调试的使用高峰期为每天的13点~23点，为避免排队，建议您错峰在8点~12点期间进行软件包调试。
- 系统以账号为维度，每日零点为您提供360分钟的免费额度。如果您添加了团队成员，主账号与成员子账号的优惠时长不共用，各自独立享有系统为其分配的优惠时长。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中点击“切换至项目”，选择需要调试的项目。
3. 在左侧导航栏选择“质量和运维 > 云调试”，进入云调试主界面，点击“一帧多屏”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/OlHD45cxSq6ME3zdcOpHYQ/zh-cn_image_0000002718929876.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=753C6B5DF008C8702B6580B3C02BCB527A657296B9209DCF42A34F9E56DD7B63)
4. 点击“筛选条件”，根据实际需要，您可从品牌、系统版本、设备形态、分辨率、上市时间、API Level、是否优惠机型、是否热门机型和是否HarmonyOS 5及以上机型等维度筛选出待调试的机型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/ie9Crpo0RTqFRyDsQSXrlA/zh-cn_image_0000002748529703.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C0F05A3817758AD128EA3A780B93CA2256AE8633E44C6A63F3EDA4DC810B7F8)
5. 筛选设备后，点击设备图框右上角的“添加”可将其添加到调试任务中。一次调试任务至少需添加2台设备，最多支持添加4台设备，页面下方将显示已添加的设备数量。完成设备选择后，点击“开启一帧多屏”。
  - 为保障调试体验，在一次调试任务中，折叠屏、平板等大屏设备，每种设备类型最多可选择1台。
  - 每个设备图框中均显示“设备空闲/设备占用中”的设备状态标识，您仅可选择处于空闲状态的设备进行调试。
  - 当您点击“开启一帧多屏”后，系统将初始化已添加的设备。若因某些原因仅可成功分配1台设备，由于单台设备无法进行一帧多屏调试，系统将不会进入一帧多屏控制台界面，也不会扣除您的调试时长额度。请添加其他设备进行调试，或稍后重试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/jqMavAx9TEOE_LX08IcpNw/zh-cn_image_0000002718929874.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=B706E6BB9B9EBC6435835245F80692E5EE83293944068A2D43816CEC2DF9C810)
6. 如果您添加了4台调试设备，其中包含折叠屏手机或平板时，调试界面可能会显得比较拥挤。为保障调试体验，系统将弹出提示框询问您是否继续调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/hIwB0LZmRTGdMofdlan0vw/zh-cn_image_0000002718929878.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=6350503FE4A4C4CB4DF26EABE4E89FA29318D453F5448D22222B8F326DF0860F)
  - 您可以点击“开始调试”继续调试。
  - 或点击“暂不调试”，调整设备数量后，再点击“开启一帧多屏”继续调试。
    - 方法一：设备被添加后，设备图框右上角的“添加”将变更为“移除设备”，点击“移除设备”即可将该设备从当前调试任务中移除。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/OzUJrYjGRSyroLZzs8rm-Q/zh-cn_image_0000002718929872.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F2A785E810F98F050B68881A2704FDD3FF1020AA87348BC88EB767FB8522C52)
    - 方法二：点击页面右下角的设备数量，例如（4/4），在弹出的悬浮框中，点击某个设备“操作”列的“删除”，即可将该设备从当前调试任务中移除。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/ffdwfqhLSTOX426YnRtdXQ/zh-cn_image_0000002748529699.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=673A637AE7DF69BA49BEBA5909B4D1BD69F8EF271367B3E8479FB0C214647AB9)
7. 在弹出的“提醒”框中确认剩余额度后，点击“确定”，系统将预扣特定的时间额度（单次调试时长*设备数量）。如果设备调试提前结束，则按实际使用量进行扣费结算。
  - 系统按照“优惠时长 ＞ 套餐余额 ＞ 按量付费”的优先顺序扣除调试时间，详见计费优先级说明。
  - 如果剩余的优惠时长额度不足，您可以点击“购买套餐包”订购项目付费套餐，或点击“开通按量计费”根据实际使用量付费。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/Ybv4YD0dSVOhzGW8oX3j2A/zh-cn_image_0000002748529705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=35DC19970B3FCEFA989141B2B7BF358F1B82DDA85C5CA5A3181B720D054F2402)
8. 使用优惠时长进行设备调试时，单次调试时长不得超过20分钟。当20分钟调试时长即将用尽时，系统会弹出如下提示框询问您是否需要延长调试时间。
  - 如需延长调试时间且剩余优惠时长额度充足时，请点击“延长一次”，系统将在20分钟基础上再增加20分钟调试时间，您可以继续调试。
  - 如无需延长调试时间，则点击“不需要”，当20分钟调试时长用尽时，系统将释放调试设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/7uA3n-U6RoaGxABb-HK_Cg/zh-cn_image_0000002748529701.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=79E2D22464D2B4BFB85AA3B25D0B3711B009BF1C458EA0064B38074F29B60517)
9. 如您点击了“延长一次”，当40分钟调试时长即将用尽时，系统会再次弹框提示您。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/SH7U_1l8RKeExVav8zBaGg/zh-cn_image_0000002718929880.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=30EA9334F41F8A4973D154C45BF28F3548BF8D59B91049691F1C43A919DB01FF)
  - 如您点击“我知道了”，当40分钟调试时长用尽时，调试设备将被释放，您需要重新申请设备才能继续调试。
  - 如您点击“购买套餐包”，则可以在弹出的“购买”窗口中购买付费套餐包或开通按量付费。当40分钟调试时长用尽时，调试设备将被释放。您可以重新申请调试设备，并在调试时长即将用尽时，如下图所示，根据实际调试情况选择是否使用付费套餐额度继续进行调试。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/sitTXFugQ-aQmTXYwWuUaQ/zh-cn_image_0000002748609781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F1C7CA79C010E6AED93A68B9B945D70651DF1E34FFCE6017158C2B732F7E95F)

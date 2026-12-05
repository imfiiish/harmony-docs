---
title: "创建测试态POI"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-beacon-regist-testsate-poi-0000002423306402
fileName: agc-help-beacon-regist-testsate-poi-0000002423306402
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > 信标设备场景 > 创建测试态服务"
updated: "2026-10-09 13:46:28"
---
# 创建测试态POI

在您的全网态服务上线之前，您可以创建测试态POI来替代信标设备，并使用自有真机验证测试态服务的出卡效果。

#### 创建单个POI

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中选择您的应用/元服务。
3. 若应用类型是HarmonyOS应用，则在左侧菜单栏选择“推广运营 > 增长运营 > 近场服务 > 近场管理”；若应用类型是元服务，则选择“基础服务 > 近场服务 > 近场管理”。
4. 在近场管理主界面，选择“POI管理”页签，然后点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/-xnt2UApTY6XOvLnaGilLQ/zh-cn_image_0000002754360839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=509E7D73B7EF0AEEC56967998674DA2DB7F8412EE8C695A4C7D1A71A3E0B4875)
5. 在“新建POI”页面，“使用场景”选择“测试”，“位置名称”处输入测试位置关键词，选择您需要的地点，并根据需要设置该POI位置的“位置标识”（需确保在App中全局唯一），然后点击“发布”。发布后，该POI为“已激活”状态，可以被近场服务关联使用。若点击“保存”，该POI为“草稿”状态，将无法被近场服务关联使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/ozZKfcXNTeOgpSYwZD0DTA/zh-cn_image_0000002719089486.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6A07886198A3EFBAC2809AE34BFC10FEEF87177B480033E97FF327C23D31CE2)

#### （可选）批量导出POI

当您需要检查已创建POI的点位信息是否正确时，为提高效率，可以使用近场服务的批量导出POI功能。您可以一次性导出所有POI，也可以通过POI的位置名称、使用场景、状态筛选出某些POI后进行导出。

1. 进入“POI管理”页面，根据需要筛选需要查看的POI。
  - 在搜索框中输入POI位置名称关键词进行模糊筛选。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/t_d3iPE9S6uTyRq6HjAmvw/zh-cn_image_0000002719089102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=D35CF133DA112FF6A382135EC16D7720E5DB4B5CB8C9CF1BA66EC8BDB5314DEB)
  - 选择POI的使用场景或状态进行筛选。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/wXt1n8mQRZmfkenNVy_uGQ/zh-cn_image_0000002748529009.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAD24C190BED59A82233BEE429363A4949B05F52F1520F97323A318F240C1B8A)
2. 完成POI筛选后，点击“导出”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/Htfsl-HkQlmbGswvV6-6yQ/zh-cn_image_0000002718929198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E0770C91BCE4C90E4AD9FFF0567FD852AF52C4B6EBE336ABEB5467A78F27014)
3. 页面顶端显示“导出成功”时，表示POI数据已导出到本地。导出文件以“近场服务POI信息_时间戳.xlsx”格式命名。

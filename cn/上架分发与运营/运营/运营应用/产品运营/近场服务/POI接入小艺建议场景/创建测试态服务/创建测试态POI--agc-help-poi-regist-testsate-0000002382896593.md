---
title: "创建测试态POI"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-poi-regist-testsate-0000002382896593
fileName: agc-help-poi-regist-testsate-0000002382896593
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > POI接入小艺建议场景 > 创建测试态服务"
updated: "2026-10-09 13:46:27"
---
# 创建测试态POI

- 每个应用/元服务最多支持添加2000个POI位置。
- 批量导入功能仅适用于“全网”使用场景的POI。

#### 创建单个POI

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中选择您的应用/元服务。
3. 若应用类型是HarmonyOS应用，则在左侧菜单栏选择“推广运营 > 增长运营 > 近场服务 > 近场管理”；若应用类型是元服务，则选择“基础服务 > 近场服务 > 近场管理”。
4. 在近场管理主界面，选择“POI管理”页签，然后点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/Dh479bHCSfWg81QjrEcPzw/zh-cn_image_0000002754360839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=50F0034BDE391130FEF1A9D37F2C60C74B61C0F531FE68D86BF4A554E0190835)
5. 在“新建POI”页面，“使用场景”选择“测试”，“位置名称”处输入测试位置关键词，选择您需要的地点，并根据需要设置该POI位置的“位置标识”（需确保在App中全局唯一），然后点击“发布”。发布后，该POI为“已激活”状态，可以被近场服务关联使用。若点击“保存”，该POI为“草稿”状态，将无法被近场服务关联使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/Uzev-RzOQxGXYOHiDz42fg/zh-cn_image_0000002719089486.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B970C8FEE99468942B4B5B29CD4945BC414D3271A1BDB76393B2ED82D3899B4)

#### （可选）批量导出POI

当您需要检查已创建POI的点位信息是否正确时，为提高效率，可以使用近场服务的批量导出POI功能。您可以一次性导出所有POI，也可以通过POI的位置名称、使用场景、状态筛选出某些POI后进行导出。

1. 进入“POI管理”页面，根据需要筛选需要查看的POI。
  - 在搜索框中输入POI位置名称关键词进行模糊筛选。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/e3tmNsVXRxygOOi5XXxpFw/zh-cn_image_0000002719089102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF89B40ED7DEEB874615AEC0DF6C26A2F373B9841723C08A4B9E64F2F1254377)
  - 选择POI的使用场景或状态进行筛选。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/Lrt7jtMyRAGcow-_qebMHw/zh-cn_image_0000002748529009.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=25F5957F474937FA63DDC3D6D5315978DEAF1067F3DC7A8E969F87F4F5E9EB9D)
2. 完成POI筛选后，点击“导出”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/s5X4UyXnQ7uEE5ru701IZA/zh-cn_image_0000002718929198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A7E8DAE19B9C14B07AC724352A540650E569721475E1FB445E1E43D21011C11)
3. 页面顶端显示“导出成功”时，表示POI数据已导出到本地。导出文件以“近场服务POI信息_时间戳.xlsx”格式命名。

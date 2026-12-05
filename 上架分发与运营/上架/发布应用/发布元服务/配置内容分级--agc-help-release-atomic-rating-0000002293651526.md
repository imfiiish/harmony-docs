---
title: "配置内容分级"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-atomic-rating-0000002293651526
fileName: agc-help-release-atomic-rating-0000002293651526
lang: cn
section: "上架分发与运营 > 上架 > 发布应用 > 发布元服务"
updated: "2026-10-09 13:45:33"
---
# 配置内容分级

内容分级用于标识您的元服务适宜用户的年龄段。年龄分级作为元服务的重要属性，在华为应用市场的应用详情页展示给用户，帮助用户找到适合其年龄段的元服务，从而为未成年人用户打造纯净的使用环境。

HarmonyOS 开发者中心提供了调查问卷，根据您回答的内容，自动生成年龄分级结果。请根据实际情况如实填写。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选要发布的元服务。
3. 左侧导航选择“元服务上架 > 版本信息”下待发布的版本。
4. 进入“内容分级”区域，点击“设置”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/iveGbVPdQNGPeD9LSN3cjw/zh-cn_image_0000002719089550.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=948ADF215A57486C0F77A5EEBD7C23DC60341B22343801085917514CC87A54C1)
5. 在弹出窗口点击“填写调查问卷”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/sBEX5ChLSZ2v45EDGWo7FA/zh-cn_image_0000002748529453.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=F871D03CB382958A12BA1B0DBF97FBF84EC699E5326940771A1A2773DEB1FB4F)
6. 填写问卷中的问题，中途可点击“保存”保存已完成的内容。全部填写完成，点击“验证”，获取年龄分级结果。
  - 请务必据实填写问卷中的问题，对元服务内容虚假陈述可能会导致元服务的下架或冻结。
  - 如果点击“验证”，结果显示“拒绝评级”，请查看拒绝评级的详细原因，修改不当内容后重新上传符合规范的元服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/YU0dbQRCSyWR5C8K7WOyhw/zh-cn_image_0000002718929628.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DB4A4F28BDF67C5B4D693DFCEC17C952262FAC4B4CF0A3C8B5FDF3E7F6BEDCD)
7. 基于计算的最低年龄分级结果，结合元服务情况，选择合适的年龄分级，然后点击“提交”。
  例如计算结果是“12+”或者更低龄，但您认为内容更适合18+的用户，可选择您预期的年龄。发布后，在华为应用市场将展示您设置的“18+”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/lB4RNhAVT4WLtDHOgIfsyA/zh-cn_image_0000002748529455.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=0402C8645A1958A6CDDAE93BB8CB1426F8E8353480A8DA88892CBFD9C4465060)
8. 如果您最终选择的年龄分级为3、8或者12，点击“提交”后，您还需再次确认您的元服务是否仅面向儿童。
  - 选择“是”：如果元服务分类是儿童类，点击“确认”成功提交分级；如果元服务分类不是儿童类，则需要前往“应用信息”页面配置应用分类为儿童类。
  - 选择“否”：点击“确认”成功提交分级。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/TQhiI5-gTXKjYhjtXVZNYA/zh-cn_image_0000002748609529.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=15A3FE8E69452B52F5139AEAC4AC26F1A7812F1977A451E294A23BE522722D08)
9. 提交分级后，即可查看详细的年龄分级结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/JfTcxoMuQua0kD3XKInDUQ/zh-cn_image_0000002735477958.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A6F76C8EF0A273AB25AA43771D56AB98766F61A37682CE31CF9679CCCA2F533)
  - 年龄分级问卷可能会不定期更新。如果年龄分级问卷内容发生变更，系统会提醒您“问卷已更新，请重新填写调查问卷”，您需重新填写年龄分级问卷，才可以提交元服务上架申请。
  - 更新元服务版本时，如果新版本会影响调查问卷中的答案，您需要重新作答提交问卷；如果没有影响，则无需重新作答，系统将继承之前的年龄分级结果。

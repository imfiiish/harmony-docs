---
title: "DevEco Testing安全基础质量测试常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/security-basic-quality-test-faq-0001
fileName: security-basic-quality-test-faq-0001
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 常见问题"
updated: "2026-11-19 01:48:43"
---
# DevEco Testing安全基础质量测试常见问题

**Q：安全基础质量测试如何测试？有什么注意点？测试报告如何查看分析？**

**A**：操作步骤如下：

1. 进入DevEco Testing客户端，左侧菜单栏点击专项测试-安全基础质量测试，选择设备（连接单台设备默认展示设备SN号，连接多台设备时可根据SN号选择执行设备），上传应用包，点击创建任务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/8H6sHX0oRG6yNyNN6xkIxw/zh-cn_image_0000002762452344.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE14027666FAC97641E86BC83C4BC3E71EB05D7836B8F8EC5405F0118F26ADC6)
  注意点：
  - 支持多台设备同时执行，测试设备中根据SN号选择对应的设备，然后创建任务。
  - 安装包支持hap、app、zip类型，多个hap包的应用可以直接使用app包或者打包成zip来执行安全测试。
  - 系统版本支持HarmonyOS 5.0及以上版本。
2. 执行完成，如果有检测不通过项，详细日志列点击查看，问题列表-问题描述中可以查看到具体报错信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/nINedYleRkuaExxHxnJ6TA/zh-cn_image_0000002791971131.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=4273B4722C4D4F918F974BCB3D7249FA51C0A4C72E30F67BFE9C9E7956A57CE5)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/_PxV6IBkTS-rFnkjQK8MCg/zh-cn_image_0000002791850909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=78F3D7310210416F9BD30C83039A526E0C7E61BDE2D4B5E9FD975D99A758BD8C)
3. 问题列表中修复指南列点击查看，可以跳转到对应文档，参考文档进行修改。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/snZgdeQkR5ykzhwHTi5ReA/zh-cn_image_0000002762612278.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B397CA6A937393C875FB4E76343FC11AC423AEB58295C5643AC32F1BA170B22)

**Q：DevEco Testing的安全基础质量测试为什么需要选择应用包，不能选择已安装应用？**

**A**：安全基础质量测试会对应用的组件安全、配置安全、通知、选择和同意、向第三方披露等规则进行测试，所以需要选择应用包。

**Q：测试报告中“应用权限申请遵循最小化原则”测试结果不通过如何定位？**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/iWXf_mQqTP6RHErJFeUXJA/zh-cn_image_0000002791850911.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=131F0B0178F6B00CB411871C516713594B327A2C3553D80265661DFFEFEBD24B)

**A**：定位步骤如下：

1. 查看问题描述中所列的异常权限：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/qTXgw1hSQnGOrqUGgkCSVw/zh-cn_image_0000002762612280.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BF75246997D1BC31C61276EADAFEE749558E9D80880C28DD4D18571C309BC60)
2. 在module.json5配置文件中requestPermissions字段下面找到问题描述所列的权限，在应用权限列表中查找权限名称：确认是否支持、权限是否废弃、权限拼写是否有误。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/yuiP4In7Tk-JDePNaAeYqg/zh-cn_image_0000002791850913.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DE010F1B26A64CFE1317189CA9F35E86FFC19416D56A7C4CE6732391A18171B)

**Q：测试报告中“应用所需权限必须在应用的配置文件中严格按照权限开发指导逐个声明”测试结果不通过如何定位？**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/-olcuRNJTeGy0OSJi2fe1A/zh-cn_image_0000002762452348.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=42A5807268F64FB8BC70878EB498B6BCA149DBA98380A30A87ACA81FF33C2B5D)

**A**：定位步骤如下：

1. 查看问题描述中报错原因（以下为举例）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/P8JkkxTOQ22v2nB0Lya_Fg/zh-cn_image_0000002762612282.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=082CB8F56CF1BBD95B15C50BDD73F4A69E71F6089E15612AECCD876B03915A55)
2. 在module.json5配置文件中查找该权限，因为ohos.permission.ACCESS_BLUETOOTH是UserGrant权限，所以usedScene是必填项，需要补充usedScene属性。参考文档在配置文件中声明权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/rzMXcX4rRTCreOJiKsNyUA/zh-cn_image_0000002791850915.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F4CD40C60BCD2D100EDC8190341F19097F4B5647D6960C66EBA004AA952DBB9)
  权限类型确认可查看[应用权限列表](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permissions)。

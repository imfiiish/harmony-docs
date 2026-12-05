---
title: "稳定性测试常见咨询FAQ"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-stability-basic-quality-test-7
fileName: faqs-stability-basic-quality-test-7
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 专项测试 > 稳定性基础质量测试"
updated: "2026-10-27 03:15:30"
---
# 稳定性测试常见咨询FAQ

#### 问题现象

- 问题一：DevEco Testing工具稳定性测试如何遍历所有tab页？是否存在不支持的场景？
- 问题二：DevEco Testing进行稳定性测试时具体有哪些初始化内容？
- 问题三：使用DevEco Testing跑稳定性测试有crash会通过吗？
- 问题四：使用DevEco Testing跑稳定性测试如何查看用户的操作，比如用户的点击，滑动操作？
- 问题五：使用DevEco Testing跑稳定性测试出现部分Web页面白屏，如何解决？

#### 解决方案

- 问题一解决方案：
  DevEco Testing稳定性测试为HarmonyOS NEXT应用开发者提供面向应用的智能遍历测试手段，及稳定性测试模型管理能力。实现上采用Testing遍历引擎，尽力而为优先覆盖前三层页面，用户可以自定义遍历时长进行探索测试和场景压测：打开DevEco Testing客户端->探索测试->应用探索测试，选择模式类型为探索测试或场景压测，具体操作请参考[应用探索测试](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/other-test#section3638191433115)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/VopXYk7ET7SVG5kfILYFRA/zh-cn_image_0000002628563434.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DEED3B94706AA54E8C45BDBC845A92A0FEEAA5EF654F60F236764A924266D4C)
  遍历规格请参见[是否支持对使用Flutter等三方框架开发的应用进行测试](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-deveco-testing-faq-5)。

- 问题二解决方案：
  DevEco Testing稳定性测试的环境初始化会先进行解析应用信息，然后检查设备状态，最后进行环境初始化操作：测试应用的安装状态（支持已安装的应用和安装新的应用），初始化后将遍历任务推入设备执行遍历任务。可打开DevEco Testing的测试任务，选择稳定性基础质量测试的任务，查看执行日志：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/23URdAWmSB2ouhtmlqkpNQ/zh-cn_image_0000002658922741.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=66632A7CAC33262162D95196FE1999D45DF675A42B19960D4739C27D164C1389)
- 问题三解决方案：
  如果出现crash，测试结果会不通过。
- 问题四解决方案：
  DevEco Testing日志会记录用户的操作，日志路径：resources\data\XXX\resources\kingkong_log，一共五类，点击操作：[INFO] touch 、滑动操作：[INFO] swipe 、返回操作：back event、指关节：knuckle single finger、捏合：pinch double fingers。日志路径如图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/-7NnvI3CT62dXme2fxr6ZQ/zh-cn_image_0000002628403534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5E89B7DB4C332F1C0276198A5892F5D0F1CFED6DCFA4BB5E73B0D347087D32C)
- 问题五解决方案：
  建议用户排查下是否在高级配置里开启了MemDebug模式开关，如果打开此开关，工具会开启asan_wrapper检测内存，可能会出现应用概率启动时自动退出、JS对象的方法概率丢失等问题，请用户关闭MemDebug模式开关即可。

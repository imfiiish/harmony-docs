---
title: "移动滑块拼图验证慢"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-47
fileName: faqs-performance-47
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 性能"
updated: "2026-10-27 03:20:05"
---
# 移动滑块拼图验证慢

#### 问题现象

在移动滑块到图片中指定地方松手后，安全验证较慢，等待一段时间图片验证码才消失。

#### 背景知识

- ArkUI Inspector：DevEco Studio提供的布局分析工具，开发者可以借助它预览真机或模拟器中的UI效果，快速定位布局层级问题，也可以观察组件属性、不同组件之间的关系等。
- DevTools：一个Web前端开发调试工具，提供了电脑上调试移动设备前端页面的能力。开发者通过setWebDebuggingAccess接口开启Web组件前端页面调试能力，利用DevTools工具可以在电脑上调试移动设备上的前端网页，更多详细内容可以看使用DevTools工具调试前端页面。

#### 问题定位

1. 使用ArkUI Inspector抓取图片验证码页面，发现该页面为Web页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/abLPh564ROij5uJ5ONc9lw/zh-cn_image_0000002658794565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=7558F0F492328A3451099D7F8261B9E87DD84EC0C229F148143C9DA75179D46B)
2. 使用DevTools录制图片验证码验证过程，在搜索框中输入touchend找到手指从屏幕移开的时间点为03.270左右，查看该时间点后未发现有较长耗时的网络请求。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/lX4YRU22SuO9QaNiPbFkuA/zh-cn_image_0000002628555200.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8EF0F70F701D47C048A0ADF028C51109541854E2463759F08134B607021DAB6)
3. 排查图片验证码开始消失之前网页执行的任务，发现在05.049时间点有触发计时器，推测是在执行安全验证时有延迟操作，同时在该时间点附近有进行query（查询）网络请求。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/znzyv86QSlSaIHFm6nzdrA/zh-cn_image_0000002658914521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F3955902FAC488C4AB78248B7C9B3D127F4FEDB08A9027E4DC225532B644CA6)
4. 在搜索框中输入setTimeout，发现在03.548时间有设置超时1.5s的计时器，与上述触发计时器的时间点吻合。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/P9js3XboQN68tlFyOFYcWA/zh-cn_image_0000002628395290.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FF9606D24BE918856E38F486CA76DC5024BF5F6EDE5355AA22438A12913FE46)
  查看手指离开屏幕到设置计时器的过程，发现有进行网络请求，耗时257ms左右。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/TEZVaO_6SIGMFpy5SpLTpw/zh-cn_image_0000002658794567.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0D3555B714351878306209CE00C1B3DC125B3E5624EDCA6E94A35983E2EDD34)
  综上可知在手指离开屏幕后，应用网页有触发网络请求进行验证，然后延迟1.5s后才隐藏图片验证码，导致验证慢的问题。

#### 分析结论

在移动滑块拼图验证时执行了延迟操作，等待一段时间才隐藏图片验证码，引起拼图验证慢的问题。

#### 修改建议

1. 减少计时器的超时时长。
2. 添加验证过程中的状态提示。

---
title: "常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/faq
fileName: faq
lang: cn
section: "开发与测试 > 测试 > 应用测试 > 专项测试 > DevEco Testing"
updated: "2026-11-24 09:18:12"
---
# 常见问题

**Q1：执行过程中，设备断连重连后，任务能否继续执行？**

A1：如果发生设备断连情况，测试会终止，并生成测试报告，由于测试执行不充分，会导致生成的报告数据不完整，请确保设备在测试的过程中正常连接。

**Q2：设备已连接，为什么设备列表中未显示该设备？**

A2：需满足以下条件，才能使用DevEco Testing识别设备并进行测试：

1. 设备系统版本为HarmonyOS 5.0及以上。
2. PC与本地设备通过USB连接，设备需要进入设置-系统-开发者模式，开启开发者模式和USB调试权限。
3. 将 DevEco Testing 安装目录下的 hdc 路径配置至系统环境变量中。
4. 在CMD窗口中执行hdc list targets命令，可以识别到设备。

**Q3：为什么在测试任务执行过程中，结束客户端进程后手机端还会继续执行至完成？**

A3：若DevEco Testing客户端非正常关闭，有可能会出现这种情况：被测设备的测试任务依然在执行。原因是测试任务已下发到测试设备中，客户端非正常关闭后无法操作设备停止任务。

**Q4：Mac版DevEco Testing客户端使用性能基础质量测试、上架预检等卡片出现“AI模型暂未启动，请稍后再试”。为什么排查后找不到原因？**

A4：请确认Mac版DevEco Testing客户端是否按照以下步骤安装：

步骤1：DevEco Testing 客户端下载完成后将出现下图弹框。将下载的 DevEco_Testing_for_App 文件拖拽至 Applications 文件夹。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/QPrP3gXNQCGsIPvVOZpRIg/zh-cn_image_0000002633533182.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FE30B9CF578915E8D8018D96F9687284E99E2AD5F29432A40AA35837F4C774D)

步骤2：在启动台找到 DevEco Testing 图标则表示 DevEco Testing 已正常安装。

**Q5：Mac版本客户端使用覆盖安装后进入客户端后报错，如何解决？**

A5：点击取消报错弹框，进入客户端设置选项，关闭"开启登录状态保活"；最后点击“关于”退出登录。完成以上操作后重新登录即可恢复。

**Q6：Mac版本客户端如果覆盖安装后，报错****“‘DevEco_Testing_for_App’ 已损坏，无法打开。你应该将它移到废纸篓。”****，如何解决****？**

A6：请先重启电脑，再重新覆盖安装。

注：退出 DevEco Testing 客户端时，建议点击客户端界面左上角的关闭按钮或者在dock栏 control 键+鼠标点击 DevEco Testing 图标进行退出。

**Q7：win版本客户端，在进行上架预检****测试时，性能基础质量测试执行异常，报告页性能无数据，如何解决？**

A7：如当前电脑仅有C盘，需要在客户端将数据目录设置为 C:\Users\...\AppData\Local\Temp\Deveco Testing 。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/hDlvIOI3SOCG-L3BTLlB1g/zh-cn_image_0000002633533180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F26E1E2F5EA1D190DDFC13D1D8F1FE0906F42329EB4CF7A6DE0CE08E4FCC618)

**Q8：如何通过客户端反馈日志****？**

A8：（1）在客户端导航栏点击设置——选择问题反馈

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/qjrf1CVLQXStjEtlXWblfA/zh-cn_image_0000002678748202.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=42AA3A3A931590217B755C16FDBF27AFBAAC0F09E044346F020EAAAA36B1C929)

（2）根据页面提醒填问题反馈的信息，勾选“上传日志”选项；如果想反馈某一个任务的日志及执行情况，在“选择任务”栏点击对应的任务即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/yi7rRxCnSn6YHpcJf76Gvg/zh-cn_image_0000002708349369.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E433EE5642609CFFB2EF72C2DB554EF1C12A8D8217EBF00AADFEC6B83FDE9D6F)

**Q9：为什么 DevEco Testing 进行稳定性压测时，相同版本应用包，使用 7.0 版本 ROM 测试发现的问题比 6.1及以下版本 ROM 变多了？**

A9：7.0 及以上的 ROM 版本在获取 layout 命令的底层做了优化，遍历效率更高，遍历场景更多，因此可以触发更多稳定性问题。

更多问题详见[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-deveco-testing-faq)

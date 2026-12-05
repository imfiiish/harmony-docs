---
title: "稳定性测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-cloudtest-stabilitytest-0000002254933876
fileName: agc-help-cloudtest-stabilitytest-0000002254933876
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云测试 > 查看专项测试报告"
updated: "2026-10-09 13:45:05"
---
# 稳定性测试

稳定性测试通过长时间遍历测试和随机测试，检测应用或元服务是否存在崩溃、冻屏、内存泄漏、进（线）程限制、文件资源限制等稳定性问题。

#### 前提条件

您已成功创建测试任务，且配置的“测试范围”包含“稳定性测试”。

#### 查看测试报告

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中点击“切换至项目”，选择需要查看测试报告的项目。
3. 在左侧导航栏选择“质量和运维 > 云测试”，进入云测试主界面。

1. 选择“测试任务”页签，您可以通过搜索框或测试任务列表中“应用类型”、“测试场景”、“测试状态”右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/R4wDhT3ETpGQBxKzFaaVgA/zh-cn_image_0000002748609185.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C341D40D1F4D44B47F292022A1C402216D138EAF48B2660F63035DD16FE4831)筛选出您要查看的测试任务，然后点击“操作”列的“查看报告”进入测试报告页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/6kqq3x4CQZehFMEOhhJ69Q/zh-cn_image_0000002718929286.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA99AB83CC487F73C951953F5EFF1C727F20137C9A93153FFE5EF07F30011D8E)
2. 在总览与测试专项区域，点击“稳定性”页签，可查看被测应用或元服务在稳定性方面的测试详情（包含测试总项、测试通过率、通过项、不通过项、警告项），以及问题类型、设备型号、系统版本、屏幕分辨率等分布情况。
  稳定性测试支持的检测项和检测标准见下表。
  | **检测项** | 子项 | **说明** |
  | --- | --- | --- |
  | 崩溃/应用冻屏 | Cpp Crash | 检测被测应用或元服务在指定时间内运行后是否出现Cpp崩溃。当1小时内发生Cpp崩溃的次数小于1，则此项检测通过；反之，则此项检测不通过。 |
  | JS Crash | 检测被测应用或元服务在指定时间内运行后是否出现JS页面崩溃。当1小时内发生JS页面崩溃的次数小于1，则此项检测通过；反之，则此项检测不通过。 |  |
  | App Freeze | 检测被测应用或元服务在指定时间内运行后是否出现冻屏卡死异常。当1小时内发生App Freeze的次数小于1，则此项检测通过；反之，则此项检测不通过。 |  |
  | 内存泄漏 | - | 检测被测应用或元服务在指定时间内运行后是否出现内存泄漏错误。当1小时内发生内存泄漏的次数小于1，则此项检测通过；反之，则此项检测不通过。 |
  | 进（线）程限制 | - | 检测被测应用或元服务在运行过程中是否出现资源过载行为，例如线程过载 、FD过载等。当应用或元服务fork的子进程和线程个数分别小于512时，则此项检测通过；反之，则此项检测不通过。 |
  | 文件资源限制 | - | 检测被测应用或元服务在运行过程中是否出现文件资源过载行为。当应用或元服务打开的文件句柄小于1024个时，则此项检测通过；反之，则此项检测不通过。 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/H8AxyzONTs6HTCvqDRCw6g/zh-cn_image_0000002748529603.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=8457D79094B893BA387CCCC4A4795B9872B9C5E2330ED2BF58BEAFEBECCB9350)
  测试通过率的计算公式如下：
  测试通过率 = 通过项/测试总项。其中，测试总项包括通过项、警告项和不通过项，测试结果表格中显示“--”的未检测项不计入测试总项。
3. 点击问题汇总区域的“按问题”页签，可查看被测应用存在的稳定性问题列表，并支持通过“测试结果”、“问题类型”下拉框进行问题筛选。点击对应问题“操作”列的“说明文档”可查看该检测项详细的检测标准。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/H0KsH6bbQJmEMuEsg5y4Jg/zh-cn_image_0000002719089696.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1485DB2B6EDD0512A3CBBDAB02AB9CFF01895745705BBEFDE5C066D5F87D39C)
4. 点击问题汇总区域的“按机型”页签，可查看被测应用在所选测试设备上各检测项的具体执行情况，并支持通过“测试结果”、“系统版本”或“设备类型”下拉框进行筛选。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/eQmm7QwlSGygAy0HHrp0wQ/zh-cn_image_0000002748609671.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3C7099CE2083FB5E06BC0716122693F0D3AFAF4BC72E3ED1F1A597AE3C8C163)
5. 点击测试设备“操作”列的“查看详情”，将打开被测应用在这款机型上执行的测试详情。该测试报告详情中包含稳定性测试时间、测试时长、被测应用信息、运行被测应用的测试设备、测试结果等信息，同时重点提供测试发现的问题项、问题详情、问题描述、异常日志和问题截图。
  当检测到应用存在稳定性问题时，“问题详情”页签左侧会列出所有发现的错误及警告。点击这些错误或警告，可查看对应的问题描述和问题截图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/tBn28ocvRrScXHHYXYNDrQ/zh-cn_image_0000002718929774.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=6ECB18A092820132FA851F4D4DA9FA20A481D43AFD402967B60CCA3BC1B48D38)
6. 点击“日志文件”页签，测试过程中生成的日志片段以表格形式列出。您可以点击某个日志片段“操作”列的“下载”，将其下载到本地查看。存在多个日志片段时，可点击“全部下载”一次性下载所有日志片段。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/ecpYgX4LQW6ugMcuVt6Csw/zh-cn_image_0000002748529101.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=4596E66E40F072A641A4F42826C7FFE2161CB26BDA166A711D805C5F238A7290)

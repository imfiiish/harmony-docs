---
title: "常用开发任务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-cli-developtask
fileName: ide-deveco-cli-developtask
lang: cn
section: "工具 > 开发工具 > DevEco CLI"
updated: "2026-11-28 01:36:28"
---
# 常用开发任务

以开发一个音乐类型的HarmonyOS应用为例，介绍DevEco CLI常用命令。

#### 开发准备

#### 初始化CLI环境

输入自然语言“将devecocli的skills或mcp服务配置到opencode中”，让Agent调用鸿蒙开发相关能力。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/cUVclwO0Rz6N21J3b2F6ug/zh-cn_image_0000002792863158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=968635E165C67D3691F16E9285F31A07CE6C132EE7C385BF63D366FBCF8C3EB1)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/LbV25GvgTr2Z86c-ECrUFA/zh-cn_image_0000002821743025.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=753EF8B6740FBA764DCB1D64F1D012268489DFA21BB08FE74C4494F2E9C023CA)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/papNpVejS9-VUytT5HPN7g/zh-cn_image_0000002792863162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=797A6873B9EDDEC88D9791BE3C1E502BB02DCE451A23F9C7742D424385617B02)

#### 登录华为账号

登录华为账号，以便进行签名配置、构建或发布等需要账号权限的操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/nb3XIL_STiCxXtdC0lGuYg/zh-cn_image_0000002821743069.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCFDB8D4174FBBD8ACF822A8FCC57649EBB6167D72C4DAF71E8CB36C1964E5DA)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/j508DK-BRcGBennMMvhJHw/zh-cn_image_0000002821743075.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=A19B275122A45C1587AF1529D49361CACA81423C8B393F7CEED39700E64E33FE)

#### 查询文档

搜索并查看鸿蒙开发文档，了解指定组件或API的用法。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/gBlsCn1jTpSyUoJmE9wcgg/zh-cn_image_0000002821823029.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DE47605EF70B25D26F15E85B2D49B1237456F397BF38D3F1FC711745C48454E)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/LzwXlVAzS5Sgekc5Bht1rQ/zh-cn_image_0000002793023052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=983FE620B4990A9114325D9BFA4D90EFDCE6022715409FBA83F8C6987E2C5A49)

#### 创建项目

#### 创建音乐应用工程

创建一个音乐类型的应用工程，自动生成基础目录结构和示例代码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/EbjlNXVUSCiB_W8EfQ8WHQ/zh-cn_image_0000002821743021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=596728127DECA36A34E6801BC662BB577941E345F9FC318FA862AEA1BD5B4148)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/5sVsVWO2QVimXSkJzcRkbA/zh-cn_image_0000002821823043.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD721898A2D345888E260ECA4F8AAC7B2803044D922DF648C2C8E239106337C4)

#### 配置签名

配置调试签名，使应用可以安装到真机或模拟器上进行调试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/-Fa09cYcRzmYCScXPvrUbQ/zh-cn_image_0000002792863140.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAC7830DDE978D15C590D28E7C71CE992A22C6231837BBCD27451D115F725ADC)

#### 生成代码

#### 编写播放器核心功能

编写音乐播放器的核心功能代码，并在编写代码过程中自动查看相关API的用法，对生成的功能代码进行检查。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/ZwmRIW1wS-SIIy83zMcyKA/zh-cn_image_0000002793023094.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=97411FEEA0A1CB0B5671DF818DBAA289352A6DA40531710877F72DB8623E3A83)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/ijHNBVRLQCCf0vTRwNevOg/zh-cn_image_0000002793023108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BC12DAF16A364494C651DCE3B709BDE34330D3EA0A71DCB1AA28B42995EF16E)

#### 检查代码规范

检查代码是否符合ArkTS编码规范，并给出改进建议。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/VA-Y2upkQtWc_Xe1kEL1Sw/zh-cn_image_0000002792863144.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBA21B94DEF0F4091714BBA9575C412B3A712C31F1BCE1309C4682BE7D548488)

#### 检查兼容性

检查项目在目标设备上的兼容性，排查潜在的兼容问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/m3h3O4oPSiS0FXFVLyvGwQ/zh-cn_image_0000002821743073.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=997CC716CC558223EC25DB0DD235EB071B927CDD216AD987D229E7ECC928BB97)

#### 构建与运行

#### 调试构建

执行调试构建，将应用安装到设备或模拟器上进行调试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/25i3MuopTX-68LEvllAAqw/zh-cn_image_0000002793023140.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F53E0F7B9D41E123C27FF836424D974E92C6D4E6767703C383500C724AAD7B0)

#### 清理构建产物

清理构建产生的中间文件和产物，释放磁盘空间。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/ahSLZnWpS5CMdQA3zP-vEQ/zh-cn_image_0000002821823063.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CF0178AB2DCCDECEF3250F3773ED0004AF897C830308999250CC7E453481382)

#### 热重载开发

将主题色改为亮色，通过热重载在不重启应用的情况下验证UI改动生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/h3AiUf2bTUGO9L1vHPiPIA/zh-cn_image_0000002792863086.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=3592A2E929C837DFE155D17F88D8A6EDB1476E430EBF2DBD36FED5B1F5A24454)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/pyD9IJztRfuhp4m85jHIDg/zh-cn_image_0000002792863164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A4D9D751496E65438111F92FF7B5616FF5646A61CDF56ECE757B4F4302F5B7E)

#### 模拟器测试

#### 镜像管理

查询适用于当前工程的模拟器镜像。Agent读取工程的API配置，调用DevEco CLI的镜像查询能力，检查手机镜像的系统版本和下载状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/JGGTKemtTfy_279t6Q48XA/zh-cn_image_0000002821823023.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAE7043C31BE6D7D491057039CB8E263193A794718E496499B4DF2E07A08F3DA)

Agent选择本地已下载的HarmonyOS 7.0手机镜像，供后续创建测试实例使用。需要其他版本时，可以继续获取所需镜像。

#### 创建专用测试模拟器

为音乐应用创建专用测试模拟器。确定名称后，Agent调用 DevEco CLI的实例创建能力，再查询实例列表，确认MusicApp_Phone已创建成功。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/P35An32lTAeRp7H_V3kcRg/zh-cn_image_0000002793023098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DA93E73AE0FF10BB61407FFEFA270CB03EF04FB3F715FD2902179C0851BF12B)

#### 启动模拟器

启动测试实例。Agent调用 DevEco CLI启动模拟器，并查询运行状态和连接信息，为后续部署应用确定目标设备。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/ZWtq-TEYSmery8HzmzJseQ/zh-cn_image_0000002792863138.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=11FB46DCB5B51354D6B1BC001CD8E2BFE781971CCBC339DE29FFFE474C9CF488)

启动完成后，模拟器显示系统界面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/2RpeAzs4T_SjUliH8uab8g/zh-cn_image_0000002793023082.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C0F484740D827B01081B4C14221E283F31F9BC7EA3B07240984588C343A52D9)

#### 在模拟器上调试运行应用

将音乐应用运行到已启动的模拟器。Agent结合工程模块和目标设备，调用DevEco CLI完成调试构建、安装和启动，并根据返回结果反馈部署状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/yS3jKI12RHCyfAbxUlAawQ/zh-cn_image_0000002792863180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AC9A9C8A3CF2056E7914C3624763DF46DA6B4B30AEA1898F1494B1399154739)

应用启动后，可在模拟器上查看首页的推荐歌单和歌曲列表。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/fU8Hl1bURwu9JcSU60qOeg/zh-cn_image_0000002793023078.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=0419F4CAB968C37790C3BA448429C08AB9EB6C717C88562B92EAE6A73E13D0E9)

#### 调整模拟器音量

在测试过程中，调整模拟器音量。Agent调用DevEco CLI的模拟器控制能力，将音量操作应用到当前测试实例。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/fu94W1K9RPeVeYLTZZSS1w/zh-cn_image_0000002821823003.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE370D9C5477DFD31D8EA7ED3670BA15F2113277DC28F7E75C166E8A466B0119)

结合系统音量面板，观察播放器页面和应用首页的显示效果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/NHncJX9PS_uqT46lNyzgsw/zh-cn_image_0000002821743033.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9B476A0D2E3068ACC02280510292C24F3636CEE83348BCF3FC80D71DD9BE15F)

#### 调试与日志

#### 查看设备日志

获取测试设备最近的日志。Agent调用DevEco CLI的日志采集能力，读取最近100行内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/zGnIu8GRSBG3be1Wg61ZGA/zh-cn_image_0000002793023090.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC552333A06F465A8A4DA28DD1325497B9479846A0595AA2B6E25A2D7AE4F0EB)

当返回内容主要为系统应用日志时，可以进一步限定应用范围，继续筛选。

#### 音乐应用专项日志

只查看当前音乐应用的日志。Agent根据工程包名调用DevEco CLI的应用日志筛选能力，提取应用启动和页面加载等信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/FnJT8DPxSemYwGDqW5HYyQ/zh-cn_image_0000002793023040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=92D3652F8970F2246609D1C588316FE947DE93FA734EF9BB8735F8824E52AC4A)

Agent将生命周期日志解释为应用创建、窗口创建、进入前台和页面加载完成，帮助判断启动过程。需要进一步分析播放行为时，可以按播放器的业务标记筛选相关事件。

#### 实时日志跟踪

持续跟踪应用日志，同时操作播放、暂停和切歌。Agent使用DevEco CLI的实时日志能力采集运行信息，将新产生的日志与界面操作对应起来。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/HGDuXnKKS8aoiPNszaU_Ug/zh-cn_image_0000002821823007.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=909E78A5E705DE050C137EFC85D6F63F6AA70A8F2D524DF1BCED292253DA73B4)

#### 查看历史日志

查询指定时间段内的应用日志，例如当前时刻10分钟前至5分钟前这段时间。Agent 将时间范围转换为日志查询条件，调用DevEco CLI获取对应记录，并解释该时段发生的操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/ny2fZ_wOSFy7a3YRxwIiJA/zh-cn_image_0000002821823039.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CD18AE8C70EBF46742111A76004777936B1CF8B36E6432EE3418A9E490C6A94)

查询结果包含应用创建、进入前台和页面加载记录，可用于回溯启动过程，或与异常发生的时间进行对照。

#### 分析崩溃日志

在测试代码中加入越界访问，点击“下一首”触发崩溃，用于演示故障定位流程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/rHmqePbPRCuD0Jxmbtt4hw/zh-cn_image_0000002821823081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=565CC1BB527F0D19F807A46B304DE5503D72466B27ED20F6A34D5E6AB3156AA8)

应用崩溃后，分析原因。Agent调用DevEco CLI获取崩溃日志，提取异常类型和调用栈，再读取对应源码进行定位。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/u9St9LAeTymgpqvGwQVhIg/zh-cn_image_0000002821743087.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A924572EF22F5E024C06D3D9730F941DE1A6EE0F7A64E9AE474844C29A650BB)

Agent定位到“下一首”逻辑中的歌单越界访问：读取不存在的歌曲后继续访问其名称，引发异常。根据这一结果，可以继续移除演示故障代码、检查歌单边界，并通过DevEco CLI重新构建运行，按相同操作复验。

#### Skills（可选）

#### 列举可用Skills

查询HarmonyOS应用开发可用的技能。Agent调用DevEco CLI的技能查询能力，获取skill列表，并按ArkUI开发、崩溃分析、多设备适配等用途进行整理。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/Bqsm6dM0RYmnrXt938xRPg/zh-cn_image_0000002821823085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A7478E8C71BBBEF8C4A6600D3BEBCBC28938C5C5A1BE40892BE63DE6CA505BD)

#### 查找所需Skills

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/EopS3CtoQM6b24tvVX-A9A/zh-cn_image_0000002821823011.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3DEE3714E1102E5D6D20E31E9FC5275B32CF4604AD566229DC2F51B45D9F8B7)

Agent结合各项技能的描述，选择多设备适配入口，以及折叠状态、窗口尺寸、屏幕方向和交互方式相关技能，并说明选择理由。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/MT0-5PwPTL2QCbf6KJfA7w/zh-cn_image_0000002821742997.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D90792F7F42C464484B03A7866FF8497860BC156009D47C3AF42E2383C0A471)

#### 安装Skills

将选定skill安装到当前工程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/qigsRgMRSamAj8GFAm3pWQ/zh-cn_image_0000002821743057.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=72AB00ADE2299EF337A1660DB854B8ADFB16B53C456DC607FE653E9DBFCFF45D)

Agent调用DevEco CLI的skill安装能力，完成五项技能的安装，并反馈安装结果。Agent可加载对应技能，依据其中的指导开展适配开发。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/-_16SAcEQkWEFS2FIBRMUw/zh-cn_image_0000002792863156.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D04896A6ED010602AF77FC9586DCF077521D59D1AB7C7648B1F8C3E6C090EDE)

#### 应用发布前检查

#### 兼容性检查

检查当前代码的系统版本兼容性。Agent先调用 DevEco CLI查询可用的检查版本，再结合工程配置确定源版本和目标版本，执行工程扫描。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/jgvzqCoGRxapF34LrVAEqQ/zh-cn_image_0000002821743017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A1BE85EDA9EED22E31139810D9FE0C3C24788FB1F749F4CFF728D16BE585330)

DevEco CLI返回API变更及代码位置，Agent据此整理接口定义、视觉布局和接口行为等方面的影响，指出需要关注的调用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/GgMfHxmwSKG5hPLZLH8efw/zh-cn_image_0000002821743047.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=1956DE1BE5E6A0168502245454BD12B78DA2386247F922B09CE1E797A6B126CC)

#### 签名检查

检查工程签名配置和材料，确认是否满足构建及发布要求。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/xGfC6A2DT-qhfibRvTWLVA/zh-cn_image_0000002821823027.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABF104332631285F6361403FED7E412ED309A54E492F87949149364B6F29E47D)

Agent读取工程配置，检查构建产品与签名配置的关联，再核对证书、密钥库、profile、应用包名和有效期，汇总检查结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/zY7krbTWS9Ollxrm3HYzyw/zh-cn_image_0000002821822993.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E3267AC3C321F9777AB57B9640303F26F56F39B416FB75F5AAC2587A31E7632)

#### 发布构建

执行发布构建。Agent根据工程配置调用DevEco CLI的release构建能力，检查构建结果，并查找生成的应用包。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/MSkvJsEGRZylspufqQ707A/zh-cn_image_0000002793023104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E95CA2E103C5AE06105028947E59D174857ED6619B9D62077B15C6467701348)

构建完成后，Agent汇总已签名和未签名产物的位置，便于继续测试或准备交付。

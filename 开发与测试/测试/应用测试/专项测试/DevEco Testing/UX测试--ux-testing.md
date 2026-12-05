---
title: "UX测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/ux-testing
fileName: ux-testing
lang: cn
section: "开发与测试 > 测试 > 应用测试 > 专项测试 > DevEco Testing"
updated: "2026-08-28 06:54:30"
---
# UX测试

#### 多设备布局对比测试

多设备布局对比测试支持模拟器；下文将首先介绍如何在 DevEco Studio 中配置模拟器，如电脑已经配置模拟器，可跳过“环境准备”步骤。

#### 环境准备

**远程模拟器预置**

DevEco Studio开发工具安装：

请参考[DevEco Studio 指导文档](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-tools-overview)，点击下载并安装[DevEco Studio](https://developer.huawei.com/consumer/cn/download/deveco-studio)。

**hdc工具配置**

hdc默认安装在Testing客户端安装目录的**\app\resources\bin**路径下，MacOS系统的hdc位于Testing客户端安装目录的**\Contents\Resources\app\resources\bin**路径下。环境变量请参考[hdc指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#可选命令行直接执行hdc程序)进行配置。

**模拟器创建和启动**

请参考[模拟器概述](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-emulator)，创建并启动模拟器。

**获取远程模拟器的SN**

启动模拟器后通过**hdc list targets**命令，查询已启动模拟器SN。模拟器的SN通常为127.0.0.1:port的形式（port默认为5555，端口冲突则依次加2递增）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/eKbzlkizRAGaINXrgS-eNQ/zh-cn_image_0000002633533120.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDCE710E988E1FBB1ADD12083C3650A6D7C7E5C195C254AD03C2C6055F9D9AF9)

若未配置hdc环境变量，需要先切换到hdc文件目录（hdc安装目录获取参考hdc工具配置），Windows通过**.\hdc list targets**命令，查询已启动模拟器SN。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/8C4_kxQIQQS-rfHtfekelA/zh-cn_image_0000002633693016.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1681ED4E4A832B2255B0F91A696FCD94AD528D414F676B333D036733F7E859F2)

Mac需要在hdc安装目录下打开命令行，运行**./hdc list targets**命令查询已启动模拟器SN，如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/mbAR3IOJT-Wt_O1WFEZkdQ/zh-cn_image_0000002663932201.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB041A06627FFC4C24B784AD63814B0B8036A2D949C590518079E2AFC1F7690A)

模拟器的SN随着启动顺序改变可能会存在改变。

**获取模拟器所在PC的IP**

**Windows**

启动windows命令行，输入**ipconfig /all**命令，获取模拟器所在PC的IP。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/abaCWjp4RwCdzqgBOPc77A/zh-cn_image_0000002633533126.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=29895FBB4769CFF10D4049D9DB79E69080807E9CC0210045293E774CB56BA244)

**Mac**

启动Mac命令行，输入**ifconfig**命令，获取模拟器所在PC的IP。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ocFE33KQS-GUk_7NnKHYaw/zh-cn_image_0000002633693018.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BB73B71F54A263FFB398D95026B4DAB7A16317812BA08AE27E15820678A87E3)

**远程模拟器启动hdc服务**

外部需要通过hdc服务对模拟器进行远程访问，服务器启动命令为hdc kill && hdc -s IP:8710 -e IP -m（其中IP为模拟器所在PC的IP，下同）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/Jx1eN1FjR0qxxJp12FY8bQ/zh-cn_image_0000002663932189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E64726530D1550E8DAE81F62D744B9BE75887894752564104F0075729867AE4)

若未配置hdc环境变量，需要先切换到hdc文件目录（hdc安装目录获取参考hdc工具配置），Windows命令为 .\hdc kill && .\hdc -s ip:8710 -e ip -m。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/H-OcPr1XTti2K5O_LLfmzQ/zh-cn_image_0000002663932195.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=236BF206DD6925C883982F429325DDED7B710FC3B9430AD97F0BDB9B8BBFEF50)

Mac需要在hdc安装目录下打开命令行，运行命令 ./hdc kill && ./hdc -s ip:8710 -e ip -m启动服务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/URlj7xnDSYG1GGoG0A6hiA/zh-cn_image_0000002664012239.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A44DBE6D064B981C80E5795E05160D70951E1CF0103454519FAFBFAA79861C7A)

服务启动后，在本机执行 hdc list targets 命令会查询不到已启动的设备；可在其他PC通过 hdc -s IP:8710 list targets查询设备。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/3KyJSUkfTZWNKpHu436NXg/zh-cn_image_0000002663932207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D6298C0065AC75FC278C2E71C37EF28A26199CBDC689602800A2EB68F29C87D)

#### DevEco Testing连接远程模拟器

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/wtxeOawcQ5anjYDDQXB_qA/zh-cn_image_0000002645219174.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=71331B10FEA983E96AC99FAFEE31476E70B63ADA7B0467BEB3D0E328A5C98DDE)

步骤 1：安装DevEco Testing后，左边菜单栏选择“设置”，开启支持模拟器。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/1OyVvGfzT0uli_Hc_ozM-w/zh-cn_image_0000002645219344.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=C18DE0A2D22E02040901F5E680A7A0123609314EF6BF9CA2666DEB2B2FF488B9)

步骤 2：选择“远程设备管理”，输入远程设备信息，并建立连接。

①远程主机IP：待测设备所在PC的IP地址。

②HDC端口：远程PC启动的hdc服务端口，默认为 8710。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/UBPweayJT6-TFVqaxh8GTQ/zh-cn_image_0000002633533132.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B8ED09424A02504430B27B6A3B0B73BBC5F46418F6A5FAD969B901823969754)

步骤3：点击连接远程模拟器，输入远程模拟器的SN与远程模拟器建立连接。

远程主机IP：输入目标远程设备的IP地址。

在尝试通过DevEco Testing与远程设备建立连接之前，必须先在目标IP 地址的远程设备上，成功启动需要连接的模拟器实例并启动远程hdc服务。

#### 开始使用多设备布局对比测试

**创建任务**

步骤 1：与远程模拟器建立连接后，左边菜单栏选择“测试服务”，选择“多设备布局对比测试”，点击服务卡片，即进入任务创建界面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/prAqvdSGR-yF0BH6HzVQrg/zh-cn_image_0000002664012249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CFA9BA0B4DBFE363B4E1701D5C1A1DA8550CB7E7DAEE5AED9A79CE1968ECD21)

步骤 2：进入任务创建界面，配置任务参数。

①任务名称：用于标识任务，系统会根据时间生成默认任务名，支持自定义修改。

②备注信息：按需填写任务备注信息，便于快速筛选报告。

③选择应用：选择需要安装应用，即在远程模拟器上安装新的应用包。

④测试设备：选择待测设备。同种类型的设备只支持选择一个，最多可以选择台设备并发执行任务。

⑤测试模式：支持自定义选择竖屏、折叠、横屏三种测试模式，建议全选，可以全面覆盖设备在不同形态下的页面表现。

⑥测试时长：支持自定义检测时长，建议小时，可以充分提高页面覆盖率。

步骤 3：创建任务。参数配置完成后，点击“创建任务”即开始测试。

**测试执行**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/V2neeyvtQsG11AAN90y0rQ/zh-cn_image_0000002645219100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=25FDBCCBB7B4C6888789C7EB2DAE14DC8C8C115565018B142C45BE954F0CDD0D)

创建任务后，将会跳转到执行页，测试过程中，在测试页面可以看到累计发现问题汇总、当前页面问题汇总、测试进度，点击查看详情可以实时查看。执行页实时展示测试进度、预计执行时间、预计剩余时间、设备实时投屏、累计发现问题汇总和当前页面问题汇总等信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/Nl7gHavsRQit8zsErFqdTw/zh-cn_image_0000002633533110.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C084005EB36AEFBD698D40AC893DC1BE5B1D6E1C17AF2091D11DD1D4901A0E4)

在执行页点击右上角“查看详情”按钮跳转到问题详情页，该页面实时展示检测设备已检测信息，包括累计问题数、检测项（包括检测中和待检测）。通过点击设备信息切换不同设备的检测信息详情。点击各检测项的“不通过数|通过数”对应值可查看该检测项详细检测结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/4MCL90iRQi-qzRIbyGgEDg/zh-cn_image_0000002633693024.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=06D10746CC15E5C64515D918FF567F26CE8D07D0EEF36DE26E01C00F3DA41F37)

**测试报告**

测试完成后，自动生成测试报告。报告包含任务信息、测试结果、问题统计、检测规则。

任务信息中，可查看当前应用信息、任务执行时长，及详细的环境参数（配置信息及环境信息），支持导出html的报告文件。

测试概览中，包含测试总览、检测机型、结果统计及多设备对比，可直观查看本次任务中，测试项检测结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/u_vXczQpQzC5o7CAfUCm9Q/zh-cn_image_0000002633533114.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=39A2BF78950FF76689A7019CDDFA0277C24252E47C4EE6244526EB0CA87D47D1)

**测试总览信息解读：**

**问题详情****：**累计问题数

**视觉风格：**累计视觉风格问题数

**系统特性适配：**累计动效问题数

**界面布局****：**累计界面布局问题数

检测机型页面包含被测设备的基础信息、问题汇总和问题详情等信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/kDdFvBelSkeEGFj1D_ziZA/zh-cn_image_0000002633693034.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DFD5A4BE1DC0546D5F23EAB8BFDD7CBAA225F9DBEEAAEEE3445B5F587176B8A)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/5n0zUpIXS66eFCREdVkydQ/zh-cn_image_0000002664012255.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E5EE7C6E7E0A6B0BAC4A4317EDEA6E6238A6FB5C010E8DBC3CA165311C3B828)

检测不通过或检测异常的规则项，点击查看详情即可查看异常问题详情，包含检测项概览、测试截图、问题列表、详细的问题描述、问题等级和修复指南等信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/e3LdJ9C5RPGqRFKT1gTCQA/zh-cn_image_0000002663932185.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=74F85CD31BE5078C970B451A18B6CCF738760766927EC24B0E0B8FAC10A53B83)

多设备对比页用于展示同一页面在不同设备上的布局效果。当页面检测未通过时，图片下方将显示当前页面的问题详情。同时运行三个及以上设备时，即使某个设备未能匹配上，也会正常展示该页面数据，未匹配上设备显示为空白。

可根据问题描述针对性优化应用UX问题，参考资料：[UX体验标准](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-general-0000001760708152)。

更多测试服务详情，请前往DevEco Testing客户端->测试服务->UX测试->多设备布局对比测试->任务创建页->测试指南中查询。

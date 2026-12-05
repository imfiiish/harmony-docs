---
title: "调试应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-debugapp-multidevice-0000002542099656
fileName: agc-help-clouddebug-debugapp-multidevice-0000002542099656
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云调试 > 一帧多屏调试"
updated: "2026-10-09 13:45:10"
---
# 调试应用

在本场景下，如无特殊说明，“应用”所指代的对象包括HarmonyOS 5及以上应用和元服务。

#### 前提条件

- 调试应用前必须先申请调试设备。
- 请准备好已配置签名信息的debug或release版本应用包，且应用包大小不可超过4GB。

#### 上传应用

1. 设备初始化成功后，系统将自动进入“一帧多屏”控制台页面，点击右上角的“安装应用”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/-Sp7H2GwRbu74_QsLnRXdQ/zh-cn_image_0000002748529557.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4D7300741D279F1ABC9230DD6E507E3AF3539C38ACC20ABEA40BF445CA1C45D)
2. 页面右侧弹出“应用列表”窗口。点击“本地上传”，上传本地待调试的应用包。上传完成后，应用将自动安装。
  此外，您也可以在调试前进入“我的信息”页签上传应用，具体操作方法请参见[管理应用](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-manageapp-multidevice-0000002578350145)。这样，应用列表中将可看到之前已上传的应用，鼠标悬停在应用图框上，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/Yp9DC7GdRnmgfBDLcshFvA/zh-cn_image_0000002718929690.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FCB0DE8570006C510B6FAB21BD7B02963A63D029B3EA872ACA60BF0E8211532)即可安装应用。
  - 当前支持上传和安装已配置签名信息的debug和release版本应用包，暂不支持In-house应用。若应用包未配置签名信息，将被系统拦截，无法上传。
  - 上传应用包时，系统会对包名、版本和SHA256进行重复性校验。允许上传具有相同包名和版本但SHA256不同的应用包。如果待上传应用包的包名、版本和SHA256与已成功上传的应用包完全一致，则无法上传并弹框提示您。
  - HAP和APP格式的HarmonyOS应用在真机设备上安装完成后均会自动打开，无需您手动操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/1kDOAbEuSpKIJcQslV_m-g/zh-cn_image_0000002719089644.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=55EE4F13067A50B1C39D3D33A3F09A5893EE6F708C963031A5AD94F91AE9E962)
3. 在应用安装过程中或安装完成后，设备顶部会显示提示信息，以便您了解应用的安装状态及结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/GjEMPBgkRIG8N3s1iFqgbA/zh-cn_image_0000002719089664.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EEA14A891F2B65F68A6F2A5B0C4567C98C77EA10DAAB59C4293B94D55FFD577)

#### 调试说明

应用安装完成后，点击应用列表窗口任意位置将其收起，返回“一帧多屏”控制台页面。

在调试界面，蓝色图框框选的设备为系统首次初始化的主机，其余设备为从机。在主机上进行点击、鼠标滑动等远程操作时，其余从机设备会同步联动，您即可直观了解应用在不同设备上的运行和使用情况。如需单独调试某台从机设备，直接在从机设备上操作即可。

调试过程中，如需更换主机，可以点击某一台从机设备名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/WRCuA-n9QFWuDT284Vdy3A/zh-cn_image_0000002748529555.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=56855E047D7191E618A5D8E9BECDECF3B5B43125A91AFF32007538E8E8EDCD4D)将其切换为主机。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/2ChNsKisQFiknDxf1I02mg/zh-cn_image_0000002718929710.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8AE409F8A23DA566B67B8493E5468130F5E3379A48F5A5A0B0B3F7F283D7B71)

如果需要手动安装或删除您上传的其他应用，可点击页面右上角的“安装应用”，在右侧弹出的“应用列表”窗口进行操作：鼠标悬停在应用图框上，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/juh9AwUrSNCypjC7I8sp1Q/zh-cn_image_0000002718929712.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=42DB9D8E984818E44D9F979E78D5B47DA6AAECD41878C54B8BF147463971D55C)安装应用，或点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/T7Pplh9FSayYAfmhox8_OA/zh-cn_image_0000002748609625.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AA3244CDC3EBCAD69FCD72086F31C9E149DDC2ECF30DE2AABFC7B8F74814212)删除应用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/kKL2GQeYS42ARZp8yIXEYg/zh-cn_image_0000002718929728.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=18D589B3183C0BFE1E54DEF7BAD3FF400FBD7160ADE24E20DEF2318FE6F81ABE)

**界面按钮说明**

| 按钮位置 | 样式 | 功能名称 | 功能介绍 |
| --- | --- | --- | --- |
| 设备区域 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/K0izusE3QYeDqi2PbdkhmA/zh-cn_image_0000002718929732.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCD3500A3E5C033B13538901B1FAFF8B6E2883A8DDA3915F38286F7577EC2085) | 截图 | 对当前设备页面进行截图。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/QIpbZXuRQv2MjoJQVm5MUw/zh-cn_image_0000002748529519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=76A1A90BECF17A2938814D9C82DE8BB131201736DCEAC80FB2E71E4B3FED8E6A) | 获取控件树 | 由于隐私安全的限制，登录界面不会显示屏幕内容。您可以通过点击该按钮启动辅助控件绘制功能，系统将自动绘制与登录相关的控件，以帮助您完成账号登录。详情请参见[使用获取控件树按钮完成登录](#section1851413117162)。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/uqbVG7YITre_H8QoQerV0w/zh-cn_image_0000002718929752.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=51AE0D686803CCA6680376DA3FE01089EE5FD1B558CB68B39F9D2316F89999C1) | 双指展开 | 在某些特殊场景下，例如地图或图片处理类应用，当需要在屏幕上模拟双指展开功能时，请点击此按钮。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/qN41IofBSrOemsHZ03wkcg/zh-cn_image_0000002748609661.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C1FA97550417203AEE07AF149A58CA8988F09A37E58D068B309AEF286447C62) | 双指捏合 | 在某些特殊场景下，例如地图或图片处理类应用，当需要在屏幕上模拟双指捏合功能时，请点击此按钮。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/OH--fb0sQ7O_gNm3eKPvVw/zh-cn_image_0000002748529545.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=62C9A83CD217260EA30978A1A4471CB81C9698366650BEDA8B1F9479866C25F7) | 设置该设备为主机 | 设置当前设备为主机，其余设备则变更为从机。 说明： 设置主机后，主机作为主控操作设备联动其余从机设备，同时仍可独立操作从机。一帧多屏模式下，因设备类型、设备型号、系统版本、分辨率及应用界面控件等因素存在差异，部分设备界面可能出现联动失败的情况，属于正常现象。您可以单独操作不同步的设备，以恢复界面联动。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/MsR33D2fTAWVR59Y_XRKvQ/zh-cn_image_0000002748529583.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=81825F5A60D03E5346A9A334075BEDD482C5E0F9B9D7F2448FA6B7DAE029BE00) | 切换该设备为主机 | 将当前从机切换为主机，原主机则变更为从机。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/I1bWW9reSAirp8lk9qRgmA/zh-cn_image_0000002748529537.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E5FF9C952CD12315B3245C61104CA5B3945D63FA56ABFC5B2562A5554125346) | 切换设备分辨率 | 根据需要选择设备分辨率，分辨率选项包括：流畅、标清和高清。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/pHNFRg1oTq6ep5Gmn7L1Lw/zh-cn_image_0000002718929694.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=545804E9E84A288B5D554272596ECF6A7EE6C32BD9180CE9E8C8030D428DE259) | 切换设备展开状态 | 仅折叠屏手机设备支持，包括展开态和折叠态。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/GfOhw4uPSPeiH_Cf68p_5w/zh-cn_image_0000002748529515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=978E8B494D2F109680CF0C28D732C04A0D05F80D8FD4CFEE88C58C6B815E21D4) | 设备详情 | 展示当前设备的主机名、系统版本、API Level和分辨率信息。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/ieoKxOKsREWe1aUhzABehg/zh-cn_image_0000002748529547.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CDCF7492995D16305D2CCDEFC3E935BB370844A052CBA6031259DF0F600BA14) | 释放设备 | 单独释放该台设备。仅允许释放单台从机设备，如果当前设备为主机，则不允许释放。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/P9D4d851QMedxHXaTfB2rQ/zh-cn_image_0000002748609635.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FF06979B7E52E068231162895B12F44D03C88D258489A89A5932B05F10E3660) | 安装应用 | 点击后页面右侧弹出“应用列表”窗口，您可以上传、安装或删除应用。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/t_VdeIt3T36DV9g9k6SQsg/zh-cn_image_0000002748609643.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=357CADB10C7D0430F8C4005F69993F4C4FA385CE3CEBBD0B544C78E348DE7B6E) | 调试面板 | 点击后页面右侧将弹出调试面板窗口，包含以下页签： 控制参数：可与调试设备进行剪贴板同步、打开网页、推送图片至调试设备、Shell脚本调试和模拟定位等交互操作。截屏：可查看、下载或删除历史截图。Hilog：在线查看和导出设备运行期间的系统日志、应用日志，以便定位问题。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/gtF93tWeRIeeFoLPT42Qfg/zh-cn_image_0000002748529539.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=663C22E5A6F55FAACA67B9A3328EC654A76A5517966DE6F1F0A2E2440DF5FD00) | 锁屏 | 锁定设备界面，使设备立即进入黑屏状态或是从黑屏状态唤醒。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/mV1HOaduT-ukhaHIk0utPA/zh-cn_image_0000002719089690.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2955A1F5515C59FADEE2C1E03D5EA098E83C8ACB589063E1A937052F6FF2AE6) | 返回主页 | 使设备从当前操作界面返回主页。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/d_9y7ugzQQ6k_epHiGMI5A/zh-cn_image_0000002719089678.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8E6C9E7D8C247EBE6CD60BAABC036D53B9F2D816D9E836D807063E5ED918AD7) | 菜单 | 进入最近打开的应用列表。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/mI2VZNUAQ82MtKCE7Khkfg/zh-cn_image_0000002719089684.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E30F81E99FB5910632B73064D83E108B0EF3C2ECEC097C707B05D23E358EF3A) | 返回 | 返回上级界面。 |  |
| **点击**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/2kfB5G6WQmiEyhgmb7yYMg/zh-cn_image_0000002748609655.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=52976D44FD21D71636F3CE01338E2C2C24B2C2559CAB02204458B9BDCAAEB0C2)**后右侧弹出的应用列表区域** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/34mH4FT5QxGR4cdlsajx1g/zh-cn_image_0000002718929692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A4FBDD6909019B4CE93D8EDBF65F7D73F300E7E528110B0522975A6376FEB29) | 安装 | 手动安装已上传的HAP/APP应用。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/F39kblDRQPC49AOc_Om0rQ/zh-cn_image_0000002748529585.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D57EDA6190D96FF6A177C0D24054895E43421ECD47F5637CF1AFEA6BE50D2CD) | 删除 | 删除已上传的应用文件。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/EceraqdUT1-LHNiSWdvWfw/zh-cn_image_0000002764986965.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA7885D9D8C52BF1215C43F5C93218574B4307AEB89DE1E6406848CB4DA8325D) | 更多 | 显示已上传应用的基本信息，包括文件大小、上传时间和API Level信息。 |  |

#### 使用获取控件树按钮完成登录

在应用调试过程中，由于隐私安全的限制，当系统检测到进入登录界面时，会显示黑屏以避免展示屏幕内容。您可以按照以下步骤完成登录：

1. 当进入登录界面出现黑屏时，调试界面会弹出提示框，请点击“启动”。若未自动弹出提示框，是由于不同设备存在差异所致，请点击左上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/LnpRIhnaTBiMX75F8XbDOA/zh-cn_image_0000002719089688.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=243B110141461EF801EA0BBCAC1A27EF7DED511899205E9F13DE7856F4D6ACAD)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/HXD7IuhhQMO7DHYQPFu1AA/zh-cn_image_0000002748529531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A3131A16D65F2C8C88EBC45052C6005D65539F5C681DA6F7C9B970AD1E933AD)
2. 系统将启动辅助控件绘制功能，设备界面会绘制出账号、密码/验证码等控件，展示效果类似如下图。此时，您可以输入账号相关信息进行登录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/OrAAXgLETmmWSb2arZFtJA/zh-cn_image_0000002748609639.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A018CBB124CCB01C8BB6DEDC29F9B08F1990244DAA8698BE515FA8B2351881F5)
3. 登录成功后，设备调试界面会自动完成刷新，界面显示将恢复正常。此时点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/10r2-Wm2RL-h7d-V7TyKeA/zh-cn_image_0000002748609597.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=29CBD2E10FA990062D8377498646094FEDE90E98A7D6A0E7355D32BCEBE1C4E9)按钮可以去除设备界面的绘制控件。

#### 使用调试面板调试

当前调试面板窗口包含以下页签：

- 控制参数：可与调试设备进行剪贴板同步、打开网页、推送图片至调试设备、Shell脚本调试和模拟定位等交互操作。
- 截屏：可查看、下载或删除历史截图。
- Hilog：在线查看和导出设备运行期间的系统日志、应用日志，以便定位问题。

#### 控制参数

1. 在调试页面中，点击页面右上角的“![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/f6AyZSttSNuL68Hf5lI-dQ/zh-cn_image_0000002748529535.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F83093A09D56722B79A6972070F1916F952D2648B6D370AE424725C934912F5)调试面板”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/hsmAaV9vQDGncvsQpL8FXA/zh-cn_image_0000002719089656.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB9085116F928EE181883A678C2C05B4DEF44E808867A3CA34E9D4A448166E5A)
2. 页面右侧弹出调试面板窗口，默认进入“控制参数”页签，您可根据需要在该页面的不同列表页进行调试。
  - 剪贴板同步
    点击“剪贴板同步”列表页，通过“推送至远程真机”或“从远程真机获取”按钮，可实现本地PC与远程真机之间的剪贴板文本数据同步。
    - 推送至远程真机
      在应用登录、搜索、发送聊天信息或评论等场景下，手动在调试设备输入效率低。您可先在本地复制账号密码、搜索关键词、评论文案等信息，然后在输入框内粘贴，也可以直接在输入框中输入文本，点击“推送至远程真机”，即可将文本同步至调试设备的剪贴板。随后在调试设备的目标文本框中粘贴即可。
    - 从远程真机获取
      调试过程中若遇到调试设备报错，您可复制报错日志，然后点击“从远程真机获取”，可将调试设备剪贴板中的内容同步至文本框内，本地PC复制后进行问题定位。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/d_hIlqTHQrCvxYP4KCMMhQ/zh-cn_image_0000002718929756.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=00BC28E3E692C88E4335DCCCAE79B6F065804769957C9CEFE7BD33786836A121)
  - 打开网页
    H5链接、深度链接、App Linking等长链接字符较多，在调试设备手动输入效率低且易出错，您可以通过“打开网页”功能来提升输入效率。
    点击“打开网页”列表页，本地复制URL后，在网址输入框内粘贴，然后点击“打开网页”，系统将使用调试设备的默认浏览器打开该网址。
    **系统不会校验网址合法性，请确保输入正确的网址。**
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/4yfFy9f1RYuScK5D0QWxeQ/zh-cn_image_0000002719089668.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=10DDEADF144F5454826C425F6F1F4E7A69FC25490F9A12C773D0BE4DCDF7C29E)
  - 推送图片
    点击“推送图片”列表页，您可以将本地图片文件上传至调试设备，以测试应用的扫码直达、图片扫描以及相册图片读取等功能。
    1. 在图框内任意位置点击，选择本地图片（支持png、jpg和jpeg格式，单个图片大小不可超过2MB），系统将自动上传。
      每次只能上传一张图片，每个账号每日最多可上传100张图片。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/cCpUUbeTRgiwlLeexSGQxw/zh-cn_image_0000002748529533.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1636C28E71DF841B41515BF0A837DD3134007E45FBF4A4BC37B086F91B20F1F)
    2. 点击已上传图片右上角的叉号，可以继续上传其他图片。上传成功的图片将暂存于调试设备的“图库”中，您可以在图库中查看并管理已上传的所有图片。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/Yfv-lzzeSvqqHyRXjSQabw/zh-cn_image_0000002718929746.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E09C8CA3D2BCC41F3DBF77449D7EB8297F6C2EECCDACE7294CE1D9DA1176BD8C)
  - Shell脚本
    点击“Shell脚本”列表页，选择“执行设备”，在“执行命令”输入框中输入hdc shell命令，点击“执行”即可发送命令。
    - 由于安全限制，当前hdc调试不支持reboot、reboot recovery等命令。
    - 输入命令时，可不携带“hdc shell”前缀，当携带前缀时，系统会自动过滤前缀后再执行命令。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/Bvju5fooSli4rM9QErAgCA/zh-cn_image_0000002718929720.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A14542D6F9AE3DEBB5D97D543E8A96378B5F65FD693104E1F506DF256D46247)
    此外，云调试已支持识别持续打印输出的shell命令（如hilog），并新增了停止操作。当系统识别出您输入的为持续打印日志的hdc shell命令时，命令执行一段时间后，“执行”按钮将自动变更为“停止”，如下图所示，您可根据需要随时点击“停止”以暂停命令执行。点击“停止”后，按钮将恢复为“执行”，您可以继续执行当前命令，或点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/DYkOkea8ThiV13XdgFOpUA/zh-cn_image_0000002719089610.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B1804A06D5A8382D809B7BA01955D02905163BB74710CFDF061841FD59D7D58)清除按钮后执行其他hdc shell命令。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/5B6aSS2zTGC1Q2PkEnykVw/zh-cn_image_0000002719089674.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9E0683AD6F5E0A6FE659D271885C96683DECC58FE1B7C8DCE9221C9D54006B1)
  - 模拟定位
    您可以通过设置调试设备的地理位置信息，以模拟应用在特定位置的使用情况。
    点击“模拟定位”列表页，填写目标位置的城市、经度、纬度和海拔高度信息。填写完成后，点击“确定”，当页面提示设置成功时，即表示地理位置设置完成。
    如需测试其他位置，可点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/8XN1W2jOT1GtVLz7Am6fGQ/zh-cn_image_0000002748529565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFD547295421B16D294E94CDB1373EDEBCB203CCDABB0A93F29037AB7A3F6329)清空各项配置，重新输入其他位置信息进行测试即可。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/XctcRD0yQB-hQ0eBNXPIdA/zh-cn_image_0000002719089618.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7AECDAB08ACA8D7F7BABB485AB99ED40676EEEF3BEF3EC7CB23042DE3DB5EC3)

#### 截屏

云调试服务支持在调试过程中实时对设备进行截屏。当您在调试应用过程中需要保存特殊场景的信息时，可以通过截屏功能保存场景界面，以便您定位问题。操作方法如下：

- 截图：在“一帧多屏”控制台页面，点击左上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/aAqkFBMJQ5mAjLsu-6F1Zw/zh-cn_image_0000002748529579.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=35004D4D775141B4E03B6D0A7C4BE5EC1F9273EC58072C0E2C073F9B8DBC7426)，即可对调试中的多台设备操作界面进行截屏。
- 查看截图：在“一帧多屏”控制台页面，点击右上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/KL_6RVinQA29mgwfV_EH7Q/zh-cn_image_0000002748529525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A06CFB0F35FCCB7CF10B39E5D3D0A47BC51709D7E3885B642EDE1DD93373A4B0)，页面右侧滑出调试面板窗口。点击“截屏”页签即可查看截图，如下图所示，系统会按照截图时的时间戳分组展示每次的设备截图。

- 下载截图：进入调试面板窗口的“截屏”页签，可点击分组右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/f_XdO75SSiuGXrCKaVle3g/zh-cn_image_0000002748609649.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AA46C78E2D4257449E2FC7BECFFD8FBEEFC87E5203E6CAA962BB87A561EBF5C)图标下载整个分组截图，也可点击单张截图图框右上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/6On8tJMgQp6kXhjf0U-Zlg/zh-cn_image_0000002748609667.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4079A6A0803AF7E27FD7DCD660857D73F4210E285D89C13ED99FF89B7E361AA3)图标下载单张截图。点击“全部下载”可下载所有分组截图。
- 删除截图：进入调试面板窗口的“截屏”页签，可点击分组右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/gW9AaBdWSUe9YBag19Oh3Q/zh-cn_image_0000002718929700.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D9F240C1DCB87A2C178F5A5E0F7398248BC9CAAF6EAC1385FE937E5BAC612FA)图标删除整个分组截图，也可将鼠标悬停在单张截图图框上，点击右上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/6-ovilm-RdW1XEwVL2NKqQ/zh-cn_image_0000002718929758.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC960DE2ACD8F9C9373E6DB13D995EDBB70B58BEC4BA8CFDEA9CB890D7341BA6)图标删除单张截图。点击“全部删除”可删除所有分组截图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/gf5mxQsCSKaiFKejNdpORg/zh-cn_image_0000002748609659.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB2A5B9EEA0B514CB73DD7B818E78D19D61882BB02B551011BA0A59866E2DADC)

#### Hilog

1. 在调试面板窗口，点击“HiLog”页签。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/Gu7HlygxQ5mXZONXCSpuoQ/zh-cn_image_0000002719089662.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F63489F61F512E4FFFC3DE53B6F2EE480B5895B3F65BA2BD1D7D49B85F94D6FC)
2. 下拉框中选择目标设备和日志类型（目前支持的日志类型有verbose、debug、info、warn、error和assert），并可根据需要在输入框输入日志关键字，然后点击“获取日志”。
  日志可实时展示500条，下载25000条。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/3CJTxBLhSD2QftbeogvSmg/zh-cn_image_0000002718929762.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B575C800AFD3AF68D45E44AB8BFAF3F24EA2937FA66F64A797AA8D317FDE776)
3. （可选）获取到相关日志信息后，您可点击“停止”终止日志获取，或点击“导出日志”将获取的日志保存至本地。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/NLlEfeB4Rb6VUw4eW8KEpA/zh-cn_image_0000002718929734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=12761D7E864ECF04734EAA0C98C3E82C3B213D8D43333395A57481234617BE6E)

#### 释放设备

当您申请的调试设备的使用额度未用完时，您可手动释放设备。设备提前释放后，系统会按照实际使用额度进行结算。

#### 释放单一设备

当调试中的设备数量大于2台，且您不再需要对其中某一台设备进行调试时，您可手动释放该设备。

- 一帧多屏调试场景下，至少需保留2台设备进行调试。
- 不允许删除主机设备。如需删除主机，可先将某台从机设备切换为主机，再进行删除操作。

1. 在调试界面，点击待释放的设备图框上方的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/2x9_ZQ5oRCuG3jWmtkRXzQ/zh-cn_image_0000002718929730.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=80B0C0C0516B5BA2221C24087A7B39976DE3D21623D24FC2C43971EB37CB3DA5)图标。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/3sHj58NjT5OcDGUC5_64BQ/zh-cn_image_0000002748529529.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=690A3808A7CCACF57D5C8033CC02B726531B65E4677374B045A41E2F6915E740)
2. 在弹出框中点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/oo9J1NsCQs6D-Vm93L6E2w/zh-cn_image_0000002719089676.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FD0DE7344040A5C7167EC62364086A4465505779853F301D00848FB00EA1130)，即可释放该设备，您可看到释放的设备将从调试界面中移除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/9blSF63uRlOl4-GoXEB-yA/zh-cn_image_0000002719089646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=238AC5159A846BD5FC2F3ADA7BB35A41F0E000EBED6D103510DD61BA3E6EFEB9)

#### 释放所有设备

1. 在调试界面中，点击右上角“停止测试”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/mq0sd-_7QbGuDJhcujdaIQ/zh-cn_image_0000002748529527.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=050B283ABD1F35845F69BB0DFA14C7710B0BE2D76EA2019F01FEABB28682D2DB)
2. 在弹出的提示框中点击“确定”，即可结束调试并释放所有设备，页面随即跳转回云调试主界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/e4OH7og7QCq9l2KmDGvU5A/zh-cn_image_0000002748609621.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFCE2F6EC1A1F1103B6572AAEC50752715EBAF8D9C68B663D1EF038F66A37021)

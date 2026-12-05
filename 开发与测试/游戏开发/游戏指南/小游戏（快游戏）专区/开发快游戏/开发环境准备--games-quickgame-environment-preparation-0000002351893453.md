---
title: "开发环境准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-environment-preparation-0000002351893453
fileName: games-quickgame-environment-preparation-0000002351893453
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏"
updated: "2026-10-26 08:58:19"
---
# 开发环境准备

#### 硬件要求

| 硬件设备 | 说明 |
| --- | --- |
| 台式机或笔记本 | 支持Windows系统或macOS系统，其中Windows系统要求64位。 |
| 手机 | 用于真机调试的华为手机。 |

#### 软件要求

#### 开发工具

支持如下游戏引擎开发快游戏。

| 游戏引擎 | 说明 |
| --- | --- |
| Cocos Creator | 前往[Cocos官网](https://www.cocos.com/creator)下载并安装用于华为快游戏编译的Cocos Creator 2.x（2.0.7以上版本）。 |
| LayaAir | 前往[LayaAir官网](https://www.layabox.com/)，根据实际情况下载并安装版本包。 |
| Egret | 根据实际情况下载并安装EgretLauncher和Egret Wing版本包。 |

#### 运行/调试工具

请前往[下载快游戏开发者工具](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-tool-introduction-0000002317894812#section1301631582)，工具的使用指导请参见[快游戏开发者工具](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-tool-releasenotes-0000002317894960)。

#### 准备素材

开发快游戏的过程中需使用如下素材内容，您需提前准备：

| 素材 | 要求 |
| --- | --- |
| 快游戏图标 | 分辨率216px*216px、圆角大小为0px、大小不超过2MB的PNG图片。 |
| 健康游戏忠告页面 | 要求游戏在正式开始前，必须向玩家展示**健康游戏忠告**页面，页面上包括健康游戏忠告八句话、游戏名称、核准（备案）号、出版服务单位、著作权人、批准文号、出版物号，且该页面的停留时间不宜过短。示例如下： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/U2LWDDJaQS6OROOFhlDawA/zh-cn_image_0000002366164084.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B2293DB9C53559052462454814BDD1FAD4FADA547B498C73558DEA56DFB4BA8) |

#### 生成并配置证书指纹

证书指纹可以保证快游戏的完整性和安全性。在游戏引擎中生成，并在HarmonyOS 开发者中心中进行配置。

#### Cocos Creator

1. 在Cocos Creator菜单栏选择“项目 > 构建发布”，在“构建发布”页面，“发布平台”选择“华为快游戏”。在“certificate.pem路径”后面点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/h8_ViVmOSxedfFuHPI-g5Q/zh-cn_image_0000002399803921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=017D7BE063F3DE18E13E78DAF10F1D2B93F984DF46E3B523CFB3625EEEABC572)
2. 在弹出的窗口中填写信息，所有信息需填写为英文，“国家”需填写所处国家的国家码，例如中国填写CN，美国填写US，信息填好后点击“保存”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/KpIqQtAXQsylCu8Uj7QubA/zh-cn_image_0000002366004208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CC96F6C4A3CC40EDD4DA48E53CEF3BB48CB3F36F7315E826376D8E2F9DFDC26)
3. certificate.pem和private.pem文件已在指定路径下生成。点击“控制台打印证书指纹”，即可在Cocos控制台查看生成的证书指纹信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/ae9PchEdSRyqZJSvHQn9uw/zh-cn_image_0000002399684009.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=04FD59A3956F573F514982E829D930AD9C201A414C1603584ECC0D9164AC2409)
4. 登录HarmonyOS 开发者中心，进入开发者管理页面。在左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID”页面，左上角下拉选择“Android”。在APP ID列表中找到并点击选择待配置证书指纹的快游戏。
5. 在应用详情页面的“SHA256证书指纹”后面填写生成的SHA256指纹，完成后点击“保存”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/Pns0hE1eQSOkEd-eoj_sGA/zh-cn_image_0000002366164088.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A2D2A16DA992C052105CBD83C916EB2C09341ABDE266B39507A33BAC84B27D9)

#### LayaAir

1. LayaAir主界面的菜单选择“项目 > 发布”，在“发布”弹窗的“发布平台”选择“华为快游戏”。
2. 勾选“生成release签名”后填写相关信息。所有信息需填写为英文，“国家”需填写所处国家的国家码，例如中国填写CN，美国填写US，完成后点击“发布”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/9h2rcD88RQS3SLHTX3eyEg/zh-cn_image_0000002399803925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=15E611422DADEB2A24DF176A12DBC681F71D4B1FFC928FE2F2B9725F2FCD473E)
3. 发布后，生成的签名文件存放至项目工程的sign/release路径下。
4. 登录HarmonyOS 开发者中心，进入开发者管理页面。在左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID”页面，左上角下拉选择“Android”。在APP ID列表中找到并点击选择待配置证书指纹的快游戏。
5. 在应用详情页面的“SHA256证书指纹”后面填写生成的SHA256指纹，完成后点击“保存”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/Uj-2UzM_Rh64jmch252yzg/zh-cn_image_0000002366004212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF61CBED7D745D7EF490F39BAA1E72D506D4FB26498747FA013C6A0B4CC7545A)

#### Egret

使用快应用IDE生成证书指纹，详情请参见[生成并配置证书指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-certificate-fingerprint-0000002541510397)。

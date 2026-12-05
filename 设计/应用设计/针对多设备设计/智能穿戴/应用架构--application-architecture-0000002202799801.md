---
title: "应用架构"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/application-architecture-0000002202799801
fileName: application-architecture-0000002202799801
lang: cn
section: "设计 > 应用设计 > 针对多设备设计 > 智能穿戴"
updated: "2026-03-11 03:15:57"
---
# 应用架构

应用需遵循一定的系统规范进行应用架构、应用导航的设计。

#### 应用架构

智能穿戴产品的信息布局需要根据当前应用的实际内容进行设计，根据手表界面信息的有无可规范为两大应用架构：非空界面通用架构和空界面架构。其中空界面架构，无需展示其他标题等导航类信息，使用简单图文告知当前界面状态即可。

|  |  |  |  |
| --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/3stOTI8SRcKufyfKpW0O4g/zh-cn_image_0000002195049716.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D79A04ABF9389CA6C6BCFB53EAD5EECC741EA7F5D5B462B54AD7A4468192BCE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/4kca3TadR7y8sN938vRB7g/zh-cn_image_0000002230495329.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=56ED1F8D7D75689971ADC96B04F621CA234A206520D703FEB69B5798D2AF892B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ilonl_1VQquifhVfkM4_Tw/zh-cn_image_0000002230495729.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=43AF7957434762ACD32D181CD26DBD44CC4F6ACF4A17486639002AD7D736042D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/pdIizqQnQlab5_Hfbk71RA/zh-cn_image_0000002195210224.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC53B0DA1A3A1FEDF7A2739F322004D823144D5089E6F2FCA2B908B718FBD10E) |
| **标题栏+内容区** 一般情况下，每一级非空界面需要通过标题明确告知用户当前所处的应用或层级。 | **顶部按钮+内容区** 有需要新建、添加等功能操作时，可使用圆形按钮放在顶部，按钮可支持悬浮。 | **按钮+文字描述** 有操作的空界面，如新建、添加等，可直接在界面中提供操作和描述。 | **图标+文字描述** 不带操作的空界面，界面中心展示图标和描述。 |

#### 应用导航

导航主要用于引导用户路径以及告知当前的位置，目前智能穿戴产品的应用导航类型主要分为两类：层级导航、平级导航。

#### 层级导航

层级导航结构由父页面和子页面组成。父页面可以有一个或多个子页面。层级导航有利于我们呈现具有包含关系的复杂菜单内容，另外层级导航也承担入口引导的作用。根据应用功能的主次关系，手表的层级导航有两种

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/-sn3T1XsTjKTvtfVhhdsgg/zh-cn_image_0000002202806249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA32F1C4436C23EF69783E48C8729C68D80651BAC7F674209C01A9E14FD02EB5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/Kn2L-Ve5TMCb9DkT-9MDbA/zh-cn_image_0000002167479970.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=349A78C1E95F788F075FDC240E4461231591AA0A9E4EB8BD4C6E9D4AFC74B048) |
| **多功能菜单为首页** 应用可以向用户展示应用的功能列表，从父页面进入后，各个子页面互相不冲突。 | **主功能为首页** 应用可以清晰的向用户展示首页的主线功能，通过屏幕右滑至菜单页面，可快捷导航至次要功能页面。 |

#### 平级导航

平级内容展示超过一屏时，可考虑把更多内容切换至下一屏进行独立布置，以防止内容平铺导致的圆形屏幕边缘的信息丢失。根据智能穿戴设备的屏幕交互和空间延展特性，我们将平级导航分为三类：横向切屏导航、垂直切屏导航、垂直平铺导航。

|  |  |
| --- | --- |
| **横向切屏导航** 平级内容展示超过一屏时，可考虑横向把更多内容切换至下一屏进行独立布置，以防止内容平铺导致的圆形屏幕边缘的信息丢失。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/ZLV8EJxVSwGS2t8iLVK6UA/zh-cn_image_0000002202809865.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=528B76767884230DA465C5105589D6EA70ADBD7C2B1BB3C07D7B6B36FDDBAC17) |
| **垂直切屏导航** 平级内容展示超过一屏时，可考虑把更多内容垂直切换至下一屏进行独立布置，即使用垂直切屏导航。该导航类型极大拓展了手表上下信息承载的空间。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/pMo325dGS7iC6ZW5GmIgWQ/zh-cn_image_0000002167483590.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7067B6215A6CD4D65369A0C353CFA6468D62E9BD2C8AC0AF46AEE66F7246A0E) |
| **垂直平铺导航** 平级内容展示超过一屏时，可考虑把更多的内容平铺在延长的纵向页面，即使用垂直平铺导航。该导航类型区别于垂直切屏导航可以更连贯的展示信息内容。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/ojKnND6jTWmiI9XklPsIXQ/zh-cn_image_0000002229078205.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=229A548C842FCA8608D8C5F3D81C8506082B9FC2C4CDAD0BE1CB1285374BE079) |

#### 如何使用

在实际应用中，除了单一应用某种导航类型，组合使用也较为常见。部分复杂功能往往会使用一到两种导航类型，且较多使用层级导航与平级导航的组合。

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/9FgpsxUrS8Wif4RamEZkNw/zh-cn_image_0000002230580897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=4775BD0FE696D6C016AB88AAC8AF7502B7CDFD0D74EBDD5AF4FEF5DCAEDAEB69) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/82BXXVuFTEuYCXSqdQLoJw/zh-cn_image_0000002195053398.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=22725A7BAB7B94B87E824AC2FFB06A351235EE12CFB0A28CC9474CA269391450) |
| 以手表“锻炼记录”应用示例，“锻炼记录”应用使用了层级导航和垂直切屏导航两种类型。 | 以手表“华为音乐”应用为例，“华为音乐”应用的“推荐”页面为首页，右滑进入次要功能导航页面。 |

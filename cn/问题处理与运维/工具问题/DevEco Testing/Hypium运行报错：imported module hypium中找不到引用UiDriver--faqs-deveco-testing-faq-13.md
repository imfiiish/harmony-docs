---
title: "Hypium运行报错：imported module hypium中找不到引用UiDriver"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-deveco-testing-faq-13
fileName: faqs-deveco-testing-faq-13
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing"
updated: "2026-10-27 03:15:28"
---
# Hypium运行报错：imported module hypium中找不到引用UiDriver

#### 问题现象

伙伴Hypium脚本中使用“from hypium.advance.deveco_testing import UiDriver”进行导入，在运行脚本时报错：imported module hypium中找不到引用UiDriver，该问题如何解决？

#### 背景知识

[DevEco Testing Hypium](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/hypium-python-guidelines#section16890204264419)是HarmonyOS平台的UI自动化测试框架，支持开发者使用python语言为应用编写UI自动化测试脚本。

#### 问题定位

1. 查看运行环境上依赖的安装包是否存在，版本是否正确，执行pip list命令查看xdevice、hypium。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/FHdFU-HMRYaBuehA2NyPlw/zh-cn_image_0000002658923399.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F03740FF3D7B51DC7A9ACA05F4238318A663B124D25C6DA3CE081E46D40F144)
  安装成功后示例如下（具体版本号根据实际情况检查）：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/wC4W12THTHGUPkKEYv1Epg/zh-cn_image_0000002658803449.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB771B236D896AF9357E391F5D306683C897B8BF8A9311D9D36C3E0300A1B998)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/a-pJ_zRgQYaGALXaZv2xNg/zh-cn_image_0000002628404186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=954C3E8BDE21DBE94BA43C491169F74C02F6C4D3BFBB363E078E2C2B6F5D1930)
  而伙伴的xdevice版本显示为0.0.0。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/wsL-WIERRUW9XIiFl0tN0Q/zh-cn_image_0000002628564090.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=C107EBA6932AB82641EC4CB248F9F277C6B404CF01EB05DB80AAE0A9E2B707F3)
2. 检查import的导入方法使用是否正确。
  找到Hypium插件的安装包路径，打开hypium_api的md文件（举例D:\devecotesting-hypium-6.0.7.202\hypium-6.0.7.202\doc下的hypium_api_6.0.7.202.md）。
  在该文件中查找“import UiDriver”，未发现“hypium.advance.deveco_testing”。

#### 分析结论

1. xdevice未有效安装，显示为0.0.0版本。
2. import使用方法不正确，未在Hypium插件版本中找到“hypium.advance.deveco_testing”。

#### 修改建议

1. 使用“python -m pip uninstall xx”命令进行xdevice和hypium卸载，需要依次卸载hypium、xdevice-ohos、xdevice-devicetest、xdevice。
  python -m pip uninstall -y hypium
  python -m pip uninstall -y xdevice-ohos
  python -m pip uninstall -y xdevice-devicetest
  python -m pip uninstall -y xdevice
2. 按照安装向导中的“安装Hypium”指导，重新进行xdevice和hypium的安装。
3. 基于已安装的Hypium版本，使用“from hypium import UiDriver”或md文件中的“from hypium.action.device.uidriver import UiDriver”导入，举例：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/6ahj1zzgTVqYJUhrHaeBaw/zh-cn_image_0000002658923401.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=7077B8DDA3046F5F1DF45549C059E249EF0575B842479C3C1A5379BFC74412A3)

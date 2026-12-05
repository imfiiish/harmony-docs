---
title: "应用UI生成"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ui-generator
fileName: ide-ui-generator
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐）"
updated: "2026-11-28 01:32:37"
---
# 应用UI生成

UI Generator用于快速生成可编译、可运行的HarmonyOS UI工程，支持基于已有UI布局文件（XML），快速生成对应的HarmonyOS UI代码，其中包含HarmonyOS基础工程、页面布局、组件及属性和资源文件等。

#### 使用约束

建议使用DevEco Studio 5.0.3.700及以上版本。

#### 启用插件

1. 在DevEco Studio菜单栏，点击File > Settings...（macOS为DevEco Studio > Preferences/Settings）> Plugins，在Installed列表中找到UI Generator插件，点击Enable启用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/gWziSFkRSo-xD0LChWIQ1A/zh-cn_image_0000002793023884.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C40A1C88F846217905DC7CFDC624816214B45F29EEBA89364EFB32170089B1C9)
2. 单击OK并关闭设置窗口，插件启用成功。

#### 开始使用

1. 在DevEco Studio菜单栏点击Tools > Generate Project From...打开UI Generator工具，首次使用需要阅读并确认用户协议，确认后可继续使用。
2. 输入待配置项路径，点击Next进入下一步。
  | 待配置项 | 说明 |
  | --- | --- |
  | Installation package path | 待转换的APK应用包的路径，请提供未混淆的Debug版本应用包。 |
  | SDK path | 等于或高于编译应用包所使用版本的SDK路径。 |
  | Git Bash path | Git Bash工具存放路径。若本地已下载安装Git Bash，插件将自动获取其路径。 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/QICHTfw6QlaLshmAm-6wjg/zh-cn_image_0000002821823833.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4662B25D4E143C80EF3A93323373254FFF770307817860720CC64F36ABFA0D9)
3. 选择将要生成的XML页面（可在搜索框进行搜索），勾选后点击向右箭头将选中的XML导入至右侧。点击Next开始生成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/u1_LGCgNRqCjC-tM41T__g/zh-cn_image_0000002793023880.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=702A0B5B86458AF3BF475A73384329B48A93ADB749DE9722F0BA28EF0CF275D7)
4. 配置输出工程待配置项，点击Finish进行生成。
  | 待配置项 | 说明 |
  | --- | --- |
  | Destination Path | 生成新工程的保存路径（默认生成到用户目录下UIGenerationProjects，用户可根据需要自行更改） |
  | Compatible SDK | 生成的新工程所使用的SDK版本 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/gVGy1buFR9y-AFg_lOozxg/zh-cn_image_0000002792863924.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BF4524EB04C8D30A12B93DF053BC9C39120C4268F6EDE26578ACBAB818A3741)
5. （可选）如果所选XML无有效根节点，需要选择根节点信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/BhrpQSesQ-SW9XouvGyKdg/zh-cn_image_0000002821743827.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=702652AC799698E680C1D40AD3718658650ACBD1FD32393EB84318044F54B7B5)
6. 点击Finish，在弹窗中点击确认，打开新工程。
  生成的页面位于entry > src > main > ets > pages目录下，可以点击Previewer查看页面预览效果。不支持生成的组件、属性会以注释的形式给出，方便后续定位修改。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/GAtFFWA4STefZB4pUbFL_Q/zh-cn_image_0000002821823835.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7B5639621CD1672C0588CF469EB41CB6E1D83BD28D746C5D6A2F28E3B573C32)
7. 生成的新工程内的entry > src > main > resources目录包含文本、图像、颜色资源。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/0WpVRpqiRWKxKFJLFIf0WQ/zh-cn_image_0000002793023882.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=1354F77A5EC1109B6BB4D464C039FDE3BF616AB7C81C66EA9B28EFDA89CBB2B2)
  更多操作指导，请参考视频课程：[毕方HarmonyOS UI代码生成工具](https://developer.huawei.com/consumer/cn/training/course/live/C101731322888995220)。

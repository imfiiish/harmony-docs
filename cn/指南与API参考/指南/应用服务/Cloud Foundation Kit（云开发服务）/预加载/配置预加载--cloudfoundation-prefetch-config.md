---
title: "配置预加载"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-prefetch-config
fileName: cloudfoundation-prefetch-config
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 预加载"
updated: "2026-11-30 07:08:09"
---
# 配置预加载

安装预加载、周期性预加载和跳链安装预加载需分别进行配置，且三者均可通过云函数和开发者服务器（即HTTPS请求）两种数据来源方式来实现。

对于不同类型的开发者，支持的数据来源方式有所不同：

- 个人开发者：数据来源默认选择云函数，且仅支持通过云函数来实现预加载。需要开通云函数服务并创建函数才可以配置。
- 非个人开发者：数据来源支持云函数和开发者服务器两种。可根据实际需要进行选择。

下文介绍如何配置两种数据来源方式的预加载实现。

#### 数据来源为云函数

#### 前提条件

- 已[开通预加载服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-enable-prefetch)。
- 已[创建函数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-create-and-config-function)。

#### 绑定云函数

1. 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/)，进入“应用管理”页面。
2. 在左上角的应用列表中选择需要配置预加载的HarmonyOS应用/元服务。
3. 在左侧导航栏选择“开放能力配置 > 预加载”，进入预加载页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/M4vKLEK4Sv285UdluprZPg/zh-cn_image_0000002797992682.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1D74F59EA7412C14B2358EF56BD1ED3D350B2171955BE2F41CE979C95D81951)
4. 根据实际需要，在“周期性预加载”、“安装预加载”或者“跳链安装预加载”区域，“数据来源”选择“云函数”，然后点击“函数名称”后的“修改”。
  - 跳链安装预加载仅支持在HarmonyOS应用中调用。
  - 由于跳链安装预加载功能需要使用App Linking Kit提供的延迟链接能力，因此在配置跳链安装预加载之前，请务必先完成延迟链接的开发。具体请参见[通过延迟链接跳转至应用详情页](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/applinking-deferredlink)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/hygMN6gYTp-_2z8dPDnbKw/zh-cn_image_0000002826632549.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=A94EA1167228075AC5094DB7A4ACFFAB99F6C5904CD3C888B6847B2244BB6040)
5. 以“周期性预加载”为例，在“函数名称”下拉框选择实现周期性预加载的函数名称。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/Hm98I8tOQA2GRMgdy8ng4A/zh-cn_image_0000002826512609.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3AE1E6D77F345C8B94CC1A91E546AAA839126F78062275341669DDCBB2259C2)
6. 点击“保存”完成周期性预加载配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/yNNy-8zhRy-MTZiTaynJcg/zh-cn_image_0000002798152614.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=68D8484767B335FABEEBA2D41BA8F67EB17F880152862D05A5384532F1CC4D1B)
7. 若配置“安装预加载”或“跳链安装预加载”，重复步骤4-6即可。
8. （可选）若后续需要修改绑定的云函数，只需点击“函数名称”后的“修改”进行更新。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/h5LeaqBeQhC8D65QkwzemQ/zh-cn_image_0000002797992684.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEAF121DCB08E3DEDF181024BAF6E0C0D3BF1DD98B1B2849762696B4E8C33A0B)

#### 数据来源为开发者服务器

#### 前提条件

已[开通预加载服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-enable-prefetch)。

#### 配置服务器地址

1. 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/)，进入“应用管理”页面。
2. 在左上角的应用列表中选择需要配置预加载的HarmonyOS应用/元服务。
3. 在左侧导航栏选择“开放能力配置 > 预加载”，进入预加载页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/ncrU86VPS4mJIyOqJBznmQ/zh-cn_image_0000002797992682.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=3046367C9A52D5A6C9FE4CADC4304F579F3D745DA012FCD009A50BFB4745A8AB)
4. 根据实际需要，在“周期性预加载”、“安装预加载”或者“跳链安装预加载”区域，“数据来源”选择“开发者服务器”。
  - 跳链安装预加载仅支持在HarmonyOS应用中调用。
  - 由于跳链安装预加载功能需要使用App Linking Kit提供的延迟链接能力，因此在配置跳链安装预加载之前，请务必先完成延迟链接的开发。具体请参见[通过延迟链接跳转至应用详情页](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/applinking-deferredlink)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/Y9-e_FsATwOrUzwfiNfuDg/zh-cn_image_0000002826632551.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=11C84472C017EBEDF6112D803B307FE82B39362CB28D0FA04247018E3DDF05C8)
5. 点击“下载地址”后的“修改”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/PX9lEauSTge04IdUsPvAqw/zh-cn_image_0000002826512611.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB117612D510BB353005F2C244D09FA31D6619F21A8049F75246A39F710AB0D0)
6. 以“周期性预加载”为例，“下载地址”以“https://”开头，输入框中输入服务器地址，配置完成后点击“保存”。
  需要注意以下几点：
  - 仅支持填写一个服务器地址，需包含预加载资源接口路径，如图中示例：prefetchData。
  - 域名：须填写完整的域名。例如www.example.com，不可写为example.com。
  - IP地址：须填写准确的IP地址，确保没有输入错误。
  - 端口号：如果要指定端口号，可在服务器地址后面以冒号分隔，例如https://www.example.com:443。HTTPS协议的默认端口号（443）可以省略。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/HcrzkbRoRRSFLlFq-4AKfQ/zh-cn_image_0000002798152616.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=D55123E7433E71EB0CD8CA1B6BA984465F2ED2896F105DCBD0AAFDCF97C98191)
  后续HarmonyOS 开发者中心会周期性地向该处配置的开发者服务器（即下载地址）发起一个HTTP GET请求，其中包含的query参数请参考[开发者服务器接口规范](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-prefetch-cloud-interdev#开发者服务器接口规范)，获取到数据后会将整个HTTP body缓存在本地。
  - 开发者服务器接口返回的数据内容需仅包含文本、图片、视频、音频等供页面展示的静态资源，不支持包含代码、脚本等动态数据。
  - 开发者服务器接口返回的数据类型为其自定义格式的JSON或字符串数据，大小需限定在3MB以内。
7. 若配置“安装预加载”，重复步骤4-6即可。
8. （可选）若后续需要修改下载地址，只需点击“下载地址”后的“修改”进行更新。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/brj6Pk8jTYGGE9OXhJf_lQ/zh-cn_image_0000002797992686.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=128691B3CB58BD505542679138AFE3F1362FAD63DC1779D8E94AC0F392372A74)

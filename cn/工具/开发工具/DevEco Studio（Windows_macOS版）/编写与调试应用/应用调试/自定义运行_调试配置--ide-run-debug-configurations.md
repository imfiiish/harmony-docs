---
title: "自定义运行/调试配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-debug-configurations
fileName: ide-run-debug-configurations
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:33:00"
---
# 自定义运行/调试配置

#### 配置应用可调试

应用是否支持调试，根据app.json5的debug字段和build-profile.json5的debuggable字段综合判断，app.json5的优先级高于build-profile.json5。

1. 在app.json5中配置debug字段：
  - true：应用支持调试。
  - false：应用不支持调试。
2. 如果没有配置debug字段，则根据build-profile.json5的debuggable字段判断应用是否支持调试。
  - true：应用支持调试。当构建模式不是release时，debuggable的缺省值是true，即支持调试。
  - false：应用不支持调试。当构建模式为release时，debuggable的缺省值是false，即不支持调试。

#### 设置调试代码类型

点击**Run > Edit Configurations > Debugger**，选择相应模块，设置Debug type即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/lU8dc8KHTuK4vPt3LxXBcg/zh-cn_image_0000002821823331.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B19C144A5BD565F4FA08A7770CBAC0D9D5D696812334283DBBF2A908919CB123)

工程调试类型默认为

Detect Automatically

，关于各调试类型的说明如下表所示：

| 调试类型 | 调试代码 |
| --- | --- |
| **Detect Automatically** | 新建工程默认调试器选项。根据工程模块及其依赖的模块涉及的编程语言，自动启动对应的调试器。 |
| **ArkTS/JS** | 调试ArkTS代码调试JS代码 |
| **Native** | 仅调试C/C++代码 |
| **Dual(ArkTS/JS + Native)** | 调试C/C++工程的ArkTS/JS和C/C++代码 |

#### 设置HAP安装方式

在调试阶段，HAP在设备上的安装方式有2种，可以根据实际需要进行设置。

- 安装方式一：先卸载应用/元服务后，再重新安装，该方式会清除设备上应用/元服务所有的缓存数据。
  从DevEco Studio 4.1 Canary2版本开始，支持当代码无变化时，不进行推包安装。即根据模块有无变化来判断是否重新推送安装模块包，在运行调试时仅将有变化的模块及依赖它的模块重新推送安装至设备上。如entry依赖了HSP模块，当HSP模块有变化，运行调试时将同时推送安装HSP模块和entry模块。
- 安装方式二：采用覆盖安装方式，不卸载应用/元服务，该方式会保留应用/元服务的缓存数据。

设置方法如下：

单击**Run > Edit Configurations**，设置指定模块的HAP安装方式，勾选**Keep Application Data**，则表示采用覆盖安装方式，保留应用/元服务缓存数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/Y0DCCszPQQuEmstQJtx93g/zh-cn_image_0000002821823321.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C02581F074974D9D021350D3096D2BEBB3B8FB766DD9734DEB0C0DC34F74ABE)

#### 配置自定义调试参数

如果未进行自定义，将按默认配置安装和运行应用。如果开发者需要对应用安装、运行等流程增加参数配置，可在“Installation Options”和“Launch Options”下进行配置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/ja6s4dbISn6Q0sQJdOrWzQ/zh-cn_image_0000002793023372.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F60E0CF96707EADD365E485F5B35B2D1168C1DC78FAA9C64AE9A653CEFB90A2)

- Installation Options
  - DebugLine Support：勾选Enable DebugLine表示在构建产物中系统组件增加debugline属性，用于开启ArkUI Inspector源码跳转功能。
  - Install Flags：输入bm install命令相关的选项，请参见bm install 参数。如可以设置“-w 360”，表示将超时等待时间设置为360秒。
- Launch Options
  - Launch：指定在安装应用后启动的Ability。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/6rPXVC_IRu6IgGpZgvCmNA/zh-cn_image_0000002821823319.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEF65A7F7419402D60E74896A2B6DAA54F78622A65E8139B7646F931E4BB5E0C)
    - Nothing：只安装不启动任何Ability。
    - Default Ability：默认的EntryAbility。
      - Stage模型：module.json5文件中配置了“skills”属性的第一个ability；若无配置“skills”属性的ability，则取“mainElement”指定的ability（该ability需存在于“abilities”数组内）；若“mainElement”未指定，则取“abilities”数组内的第一个ability。
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/8qh5pZYZSWiyX1jcsVYBZg/zh-cn_image_0000002792863410.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=05BE65EDF414661B595D96DDFD11A77644AC5D71AE4EEFA1BF66D4F60A5B54C3)
      - FA模型：config.json文件中配置了“skills”属性的第一个ability；若无配置“skills”属性的ability，则取“mainAbility”指定的ability（该ability需存在于“abilities”数组内）；若“mainAbility”未指定，则取“abilities”数组内的第一个ability。
    - Specified Ability：工程中的UIAbility或ExtensionAbility。
      您可以在工程中添加UIAbility或ExtensionAbility，详细请查看[UIAbility开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability)或[ExtensionAbility开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/extensionability-overview)。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/RhUwHrirRlOLinZGRWVxFA/zh-cn_image_0000002821743317.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D606E36B0E851FF12A8397C9D28C7A832F147D423447F68D6041F7C4308666D)
  - Launch Flags：输入aa start命令相关的选项，请参见aa start 参数。

#### 配置环境变量

如果开发者需要配置和管理应用开发环境，以及控制应用程序的行为，可在**Environment Variables**下配置环境变量。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/oiCDOoozSze9PXdGqaxnzA/zh-cn_image_0000002793023376.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F70110A57621927E5111E2C764B5CCD2B1FE78D9F85ADC6C1F415222357B36D)

点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/cyhOl55wQBC04ORSHsFFWQ/zh-cn_image_0000002792863414.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA5E5AE8E0C3549C2035C71B09CA6ADE84744DA43A3FDF2C36D155100DDC8A38)按钮，新增一行配置项。当前支持以下配置项：

- ASAN_OPTIONS：在运行时配置ASan的行为，包括设置检测级别、输出格式、内存错误报告的详细程度等，具体可配置的value请参见配置参数。若开发者未配置log_exe_name、abort_on_error，DevEco Studio将自动填充。ASAN_OPTIONS是应用级别的，只在entry和feature模块中配置生效，HAR/HSP模块配置不生效。

当配置Environment Variables后，“Keep Application Data”覆盖安装不生效。

环境变量配置完成后，需确保环境变量已勾选，勾选后点击**Apply**才可生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/xbor3Tw5TJWaHwBDTz8mgQ/zh-cn_image_0000002821743319.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F9FEDDA765E672CFD32F015FEBF9F75E31555382DE15F102EAE21DC27607EC2)

#### 自动映射WebView调试链接

当应用中含有需要调试的WebView组件页面时，可以通过浏览器的DevTools工具进行页面调试，具体可参考[使用DevTools工具调试前端页面](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/web-debugging-with-devtools)。调试WebView组件需要执行转发端口等繁琐的命令行操作，因此可以在DevEco Studio中勾选**Auto WebView Debug**，该操作会在应用启动后两分钟内自动监听可调试的WebView进程并完成端口转发。

该功能从DevEco Studio 5.0.5 Release版本开始支持。

设置方法如下：

单击**Run****>****Edit Configurations**，在**General**中，勾选**Auto WebView Debug**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/K1em9RpfQCe5PGbjtKQbpg/zh-cn_image_0000002821823309.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=73132006B6FAEB7EBB4DC73BEBD2434D963D90C2D3C9A4F8733904D085B5D200)

开启后，当检测到设备上有可调试的WebView组件进程时，会在Run面板中打印转发成功的端口，通过浏览器的DevTools工具连接该端口即可进行WebView调试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/KAsUeEhNQi6mZd3ysmKNrA/zh-cn_image_0000002821743327.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E731EFE23FC830DE4EBB54B963354861B91D6290A35D1216318EAD91B7B3E66C)

#### 多模块调试

#### 安装多个模块

如果一个工程中同一个设备存在多个模块（如存在entry和feature模块），且存在模块间的调用时，在调试阶段需要同时安装多个模块的Hap包到设备中。此时，需要在**Deploy Multi Hap****/Hsp**中选择多个模块，启动调试时，DevEco Studio会将所有的模块都安装到设备上。

设置方法如下：

单击**Run > Edit Configurations**，在**Deploy Multi Hap****/Hsp**中，勾选**Deploy Multi Hap/Hsp Packages**，选择多个模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/z6usdDDjQieG639mMOxyWA/zh-cn_image_0000002792863398.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AE95C2405634B5D5EB7944A4A7525B6B0D64C629CEE4B629874988AA68E40B7)

#### 自动安装依赖

如果一个工程中entry/feature/HSP模块直接依赖其他HAR/HSP模块（如entry模块依赖HSP模块）及间接依赖其他模块（如entry模块依赖HAR模块，HAR又依赖HSP模块），在调试阶段需要同时安装模块包及其所有依赖模块的包到设备中，此时，可以设置**Auto Dependencies**，启动调试时会自动将所有依赖的模块都安装到设备上。

设置方法如下：

单击**Run > Edit Configurations**，在**General**中，勾选**Auto Dependencies。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/Z2MHhJzpQNaRbtrbqbF2IQ/zh-cn_image_0000002821823329.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F2E09DCECE44F29DFB4C84329C423153A4DD976A9440256932BCCC5B6DBCAB7)

在Before launch窗格中，您可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/mrAqwtWPSW-uvrSA18O57Q/zh-cn_image_0000002792863416.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF6DAC25379529A999EFB1AD27C088F273508F3D60EB243D11E711B38D7BD98E)添加应用启动前的任务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/1uVl_-q1RASM8wxKAcEkvw/zh-cn_image_0000002793023380.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF858DA56D4A49FC58E732768444D09438B1CEA658CED9E9FEFFF3972EC2FC1D)

也可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/cXfQt9jgTRexe8TmflLAxw/zh-cn_image_0000002793023382.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FB910EA3932DABB7EEA71F75957301C12DEDDEFCA0F5303A9764F8CC6AAE37E)移除任务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/V9AtV7z-TSyghc6_qyG85A/zh-cn_image_0000002793023368.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2EB33A0B6552151B24FB433B674EF0204820F7ED155326E3F30732B2DC374CD)

在勾选**Auto Dependencies**后，可以同时勾选**Deploy Multi Hap/Hsp Packages**，从而达到推送所有包的效果。

#### 多设备运行

从DevEco Studio 6.0.2 Beta1版本开始，支持同时在多个设备上运行应用，包括真机和已启动的模拟器。

1. 在设备选择框中，点击Select Multiple Devices，弹出多设备选择框。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/DHOPKOzvQaK1PaGcmlapQw/zh-cn_image_0000002792863402.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=637FEBEE2D3AFD37A38EB4C0DAA5BB264193C3ADE5F3DEA3059050E5C24C530B)
2. 选择需要推包运行的设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/DAH5hPOWRE6qVOvxiiM41g/zh-cn_image_0000002793023384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CD098BF95C68E5E547FC0EEE601FB7928B6819234F9858311594CFD474B530D)
3. 设备栏会出现Multiple Devices(N)，表示选中N个设备，点击运行按钮即可同时在选中设备上运行应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/qzR6bM23RIC_t5aQAK_OMg/zh-cn_image_0000002821823327.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=87371D8B8A2E6C436E5CF0A8F9A432D470FF475B99FCECE0A87BE3CA6CEDBFAE)

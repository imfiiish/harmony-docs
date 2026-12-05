---
title: "string资源可视化编辑"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-string-editor
fileName: ide-string-editor
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑"
updated: "2026-11-28 01:33:31"
---
# string资源可视化编辑

#### 功能介绍

在应用开发中，string资源分散于多个目录（如 resources/base/element/string.json、resources/zh_CN/element/string.json、resources/en_US/element/string.json 等），手动切换文件查看和编辑资源效率较低。

string资源可视化是以表格形式统一展示所有string资源的名称和值、所在资源目录等，提升可读性。同时，支持在可视化界面新建资源，在可视化表格编辑资源值、复制/粘贴资源、删除资源等，提升开发效率。该功能适用于多语言/多设备、跨工程/跨模块共享string资源、资源定位相关场景。

#### 操作步骤

1. 双击资源文件中的string.json文件后，点击编辑界面的**Open editor**，即可进入string资源可视化编辑页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/KKivL-mcQXm3trdQkzP-4Q/zh-cn_image_0000002821823237.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=564EA1CFB058D36188232DCBC50A4452B54F331608418E9957C25C7E21AB44FF)
2. string资源可视化表格的示例如下，其中Name列为资源名称，Resource Folder列为资源目录，base列为默认资源目录的资源值，base后的列（如aa_ET-wearable列）为限定词目录的资源值。
  限定词目录以字母顺序依次排列在base列之后的各列中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/E1E1S4zxRh-odiDH32alqg/zh-cn_image_0000002821743233.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD017AD8B330B70845A74098B8CA5D51C082D36106974E0D7D9E102B0AC28581)
3. 在可视化界面可以执行新建string资源、新建限定词目录（Qualifier）、筛选限定词目录、编辑表格内容等。
  - 新建base目录资源
    点击顶部 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/rDlj_dgGQe-ix9si3NNcgQ/zh-cn_image_0000002793023296.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E00702BCF5FA14887203D40DFB21306D246A03C46D8997EEBD89936DD92BCD0) 按钮，打开新建string资源向导，填写**Name**（资源名称）和**Value**（资源值），选择**Resource folder**（资源目录），点击**OK**。新建完成后，资源会写入相应的string.json文件以及在可视化表格中同步展示。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/sGZ1As4hRsuiu0-OSAEPxg/zh-cn_image_0000002792863330.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7C52BD76D215A490C18E238FE7C115E2108000DEA94830D2382C33DCB2125E7)
  - 新建限定词目录资源
    点击顶部![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/MfNgP5iWT8uR-dSB6hkBEw/zh-cn_image_0000002793023298.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FA5167CFA2020A5A1CA2F705CE1D359CA793B725C531DAD2CF60A971529442C)按钮，打开新建Qualifier向导，选择**Source set**（资源目录路径），在**Available qualifiers**下选择[限定词](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/resource-categories-and-access#限定词目录)，点击**OK**。新建完成后，限定词资源会在工程目录和表格中同步展示。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/IayZ5Q4VQ_-ofdpje__iyQ/zh-cn_image_0000002821743249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=7804BC51BE98C7FDADD0A1BD8DC80FA497A394D20EC0BF256B32B81ECA93F7AF)
  - 筛选限定词资源目录
    顶部筛选框支持过滤限定词目录，默认为Show All Qualifiers。选择某个Qualifier后，表格会展示Name列、Resource Folder列、base列和筛选的Qualifier列。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/B7sInVn5Q46UNzH-1_bFYA/zh-cn_image_0000002821823243.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDBC978638034BC4BEF61874157DD52A36B486C4BA03771B82FF40A5585C63A4)
  - 编辑资源值
    选中base列或限定词目录列中的单元格后，顶部输入框会显示当前值并支持编辑，或双击资源值单元格直接进入编辑模式，编辑后鼠标离开失焦或点击回车进行保存，资源值会写入对应的string.json文件以及在可视化表格中同步展示。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/INIkLigXRoqa0hIbwmbSWw/zh-cn_image_0000002792863334.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6C45998D9FDC9151E0F92E22DD3AD4F37F2EDBE779793E95731D863E95A8BCA)
  - 选择多个资源
    从26.0.1版本开始支持。通过如下键鼠组合可同时选中表格多行，选中多行后可执行批量复制和粘贴、批量删除等操作。
    - Ctrl+单击（macOS中为Command+单击）：选中某行或取消选中某行，实现切换该行选中状态。
    - Ctrl+Shift+单击（macOS中为Command+Shift+单击）：从当前点击行至目标行连续选中。
    - 单击：取消多行选择，切换为单选单元格模式。
      点击刷新![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/8C4ZuqvVTlidSzsw9fX3Ig/zh-cn_image_0000002793023302.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A6965CF824782806F0244736EBDAAB52B9D5259626E71351DA9F985AAB44B6C)按钮，会取消多行选择。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/ie7MGNAmTT6x1o__C2X8oA/zh-cn_image_0000002821743251.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0E24DBEF9CA4BEAE6BEC51E8093289715885B3C338D5EAA3CF50A5D0FC5D6D0)
  - 复制资源
    从26.0.1版本开始支持。选中表格单元格或行后右键，点击**Copy Line**会将选中的数据序列化为JSON格式并写入系统剪贴板，支持单行复制和多行复制。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/gSrEPjZeS6Kq6MOdvImoyg/zh-cn_image_0000002821823235.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=D73542C9B51BC0CD55ABF32BD5327B0ED126F7F98B418F9198B912B111EEE164)
  - 粘贴资源
    从26.0.1版本开始支持。在目标模块或工程的可视化表格中右键，选择**Create & Paste Line**，即可粘贴已复制的资源内容。粘贴时，资源仅会添加到目标模块或工程中已有的限定词目录下。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/-hq8eyVoRIS00ldtE6noTw/zh-cn_image_0000002821823247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=F108FCECFEB4FB3EA880ABCD6661934F135099816948344458ACF125A2BF639D)
    当粘贴数据中存在与当前表格同名资源时，会有弹窗提示：
    - Cancel：取消粘贴。
    - Ignore：只创建无冲突项，跳过同名资源。
    - Overwrite：用新值覆盖同名资源。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/z28XUmhjSluR_w-K7cUTDQ/zh-cn_image_0000002821823245.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5BD64E47CFDDD2FEDBB92D05614665CA65B9C0DE88A71DB0C28B13058A88CAA)
  - **跳转至****string.json源文件****和资源声明位置**
    选择非空单元格后右键，点击**Go to Declaration**，可打开对应的string.json源文件并定位到string声明的位置。
    其中，选择Name列、Resource Folder列和base列单元格，会跳转至base目录下的string.json文件中；限定词目录列（如aa）会跳转至限定词目录下的string.json文件中。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/rzSM0bGVSSG6tjq4QTrjdQ/zh-cn_image_0000002792863340.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F50695A08B7F53959DD119E259BF79BAC2807875F6D6621C880F68E42EBB692)
  - 删除资源值
    选中base目录或限定词下的资源值后右键，点击**Delete string**，即可删除选中的资源值。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/Nzduh2L0Sv2Q0SZtBD4TYQ/zh-cn_image_0000002792863338.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF6331FFF35132F940E8E5949C0AAD1896794643F040DA9457D3112231599414)
  - 删除资源
    选中Name列或Resource Folder列某个单元格后右键，点击**Delete key**，在弹出的确认对话框中点击**OK**，即可删除base目录和限定词目录下的对应资源。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/GXVGKIIwQFGLkRP-yYUEIw/zh-cn_image_0000002792863342.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5701616A674F0AB1276C6862CAB74EFCFFE80520312FC23EC05A9CA9CFE5625)
    从26.0.1版本开始支持。选中可视化表格多行后右键，点击**Delete key**，在弹出的确认对话框中点击**OK**，即可批量删除base目录和限定词目录下的对应资源。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/3-YT89vZSqi0m_sqP2f-FA/zh-cn_image_0000002821743247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B8C430C7ED0D92C3882B1D32A1DF36A9BAC4D653DAF221F8C80A2FC7B231B11)

---
title: "使用多设备预览器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-previewer-use
fileName: ide-hmos-previewer-use
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 使用多设备预览器运行应用"
updated: "2026-11-28 01:35:47"
---
# 使用多设备预览器

#### 前提条件

- 在2in1设备上查看设置 > 系统中开发者选项是否存在，如果不存在，可在设置 > *具体的设备名称*中，连续七次单击软件版本，直到提示“开启开发者选项”，点击确认开启后输入PIN码（如果已设置），设备将自动重启，请等待设备完成重启。
- 在多设备预览器上运行应用/元服务需要根据配置调试签名章节，提前对应用/元服务进行签名。

#### 快速启动

1. 点击鸿蒙电脑DevEco Studio顶部的设备选择框，选择多设备预览器中的设备类型，支持单选或者多选，点击运行![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/VVW32uSdTJG3c_dtNejBdA/zh-cn_image_0000002820721193.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=262BECF3E1795F871B4D30068C95EBD45132B6AD35E4A13369F20CE5DEB35B1D)或调试按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/0W1C2vEZSAm17I_Yi86TAw/zh-cn_image_0000002792001212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3B2F174189F93C98694FA668B71E59491C32BCC61374BE5A1D9C1BA4DB9FFD4)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/XqYR7x2oRrKammo_z3tKFA/zh-cn_image_0000002820681179.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EB68BB187E496C0A1D842AA73A95F45EF62E47BE293EA16EAACCA81877C9CCC)
2. 等待项目编译安装完成后，拉起多设备预览器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/H6pY3Gb2TzunjwVSmFHjmQ/zh-cn_image_0000002792001220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=671A19C7D558B5F2CD880948845E960871B2D0A1B931743150911BBE14881469)
3. 点击设备栏中的设备图标可以切换设备，滚动鼠标滚轮或使用左右箭头可以在设备过多时进行翻页。点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/XFeAhYaKRt-4r9iIHn2Mrw/zh-cn_image_0000002820681181.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=868785695F67A8DB7DB827AD38C59A43E420228268C852EFD54046209B101AC5)按钮可以查看所有设备详情。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/9z0DgO45T5igfofzfwfzHw/zh-cn_image_0000002820721189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C579EEF528BC88A586CF32AA58D499E9A76B7F5F0D1CF562E540BA26636E65DE)
4. 多设备预览器窗口下方为设备操作按键，具体如下。
  | 按键 | 功能描述 |
  | --- | --- |
  | 返回![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/Slutl0yfRtafxThTkK08iw/zh-cn_image_0000002792001214.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F91A49FA963DA9A33253EBFD16EFA9AF063012170F1C57FEFA33C38F01BC4C1B) | 将应用返回至上一页面，直至返回到首页。 |
  | 截屏![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/jm3MluntQzWrBlps6KidIg/zh-cn_image_0000002792001216.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7428A9ECB70B6D145BF002DA54A7E1EC147EF251825BF285B5C1BB0C830904D) | 对拉起的应用进行截图，截屏尺寸与当前选择的设备分辨率一致。 |
  | 折叠展开![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/evHDjmsDQ0a9SSPOdglIEg/zh-cn_image_0000002820681173.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=745DFA640809C3B4B1CA15F1C3786B2710147267C3D5F0AD0A83D61326100C2F) | 仅支持折叠设备，切换设备形态至折叠/展开态。 |
  | 预览模式![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/XeNTDM5oQF-_PECoc9ISGQ/zh-cn_image_0000002791841236.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=CABD505086DA30EA1E2FBD2C7B5CAB50FD03397A26F9F271CB52002BEE0F1325) | 切换至预览态，用于实时[查看应用组件树](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-previewer-arkui-inspector)。 |
5. 支持使用鼠标操控屏幕、使用键盘输入等，具体参考下文介绍。

#### 操控屏幕

当多设备预览器运行时，支持使用鼠标来模拟手指和设备屏幕进行交互。

| 常用操作 | 描述 |
| --- | --- |
| 点击 | 将鼠标放置屏幕上方，按住鼠标左键，然后释放。 |
| 长按 | 指向屏幕上的一个项目，按下鼠标左键，保持一段时间，然后释放。 |
| 滑动 | 将鼠标放置屏幕上方，按住鼠标左键，在屏幕上轻扫，然后释放。 |
| 拖拽 | 将鼠标放置屏幕中的项目上方，按住鼠标左键，移动项目，然后释放。 |
| 物理键盘输入 | 点击输入框，使用2in1设备的物理键盘进行输入。 |

#### 使用工具栏

工具栏上集成了多设备预览器的各种调试工具和控制选项，以下对各个按键功能作简要说明。

| 按键 | 功能描述 |
| --- | --- |
| 更多![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/qZFKL-vgRU68cx2IWzKGNw/zh-cn_image_0000002820721183.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=25172874BD791F3C79BDE83FF42FAE2B78A22459C34D847C0E42061146896F29) | 展开更多选项，如报告、设置。 |
| 报告![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/--VIJSazSXGwBHwecZDSRQ/zh-cn_image_0000002792001224.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=96FD5E58D53C076969BF3C28E193476435859077B7EA7CB8AA2143E2BF834ED9) | 打开Bug报告界面，保存或上传Bug日志信息。 |
| 设置![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/TkPLEf7HS6Sd7aDn0Lif-w/zh-cn_image_0000002820721187.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2301B1CC9A12CE556DE253C58915E84259C8DB23E1FB9BC1CAF3D1858EACAE3A) | 设置语言和截屏保存路径。 |
| 置顶![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/9MQ532tWR_6Wy4B0VVLUiA/zh-cn_image_0000002791841254.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2250E5F0A82D719B0E9BA1EF0B4774F90F1B23B33BEC4E5438FA186CAECA054) | 打开或关闭置顶功能，打开时使多设备预览器窗口始终保持在最上层，不会被其他窗口遮挡。 |

当多设备预览器运行出现错误时，可以向我们提交错误信息。打开工具栏的**Bug报告**界面：

- 界面左侧展示了Bug出现时的设备截屏。
- 右侧可以输入再现步骤和上下文信息，勾选是否包含日志或截图。
- 点击保存可以将Bug的相关信息保存至本地。点击发送可以在线提单，提交时，请在附件里上传保存的Bug信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/ZZ7L23dBQSGs1rfF6wvS7A/zh-cn_image_0000002791841242.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F102F0844D581032430F2F5D92D3B2AA09E60CE47D4FA3E95F6001EB613487A2)

#### 移动和缩放多设备预览器

- 移动多设备预览器
  开发者可以使用鼠标拖动多设备预览器到屏幕的指定位置。
- 缩放多设备预览器
  如需改变多设备预览器大小，将鼠标悬停到预览器四角的任意一处，当鼠标变成![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/EHgXYnkaRMaqcxTX_IUH5w/zh-cn_image_0000002820681187.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2376C92B140901CB16D152C42A8094E653A0D2451A57012BC740F19BEDD4E3FE)，按住鼠标左键并移动即可缩放多设备预览器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/GXOFkjDNQZOzE6ffNuRMNQ/zh-cn_image_0000002791841238.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=16E711D04F6200B8A7628252A2C840F2C1CE10A36C9BEBCBEF1E1A67FA4073D1)

#### 自定义设备

除了使用多设备预览器预置的设备之外，也支持自定义设备，具体操作步骤如下。

1. 点击设备选择框，选择添加自定义预览器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/LbcT30BBSAScK8pCvLIZYw/zh-cn_image_0000002820681183.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=368C526EA7CE426B883D20EB396E9A68C37C4D0F82C957C96560F913237C1068)
2. 设置设备名称，选择设备类型。如果是Phone类型，还支持选择设备子类型。
  | **设备子类型** | **说明** |
  | --- | --- |
  | Phone | 直板机 |
  | Foldable | 双折叠 |
  | WideFold | 阔折叠 |
  | TripleFold | 三折叠 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/dLv9o6ZiSYGkTd3GkFWkmg/zh-cn_image_0000002791841244.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=744803F8954C5E5B084E6BC548C69ECB4E0905E3081132008BCEA1FB2D520425)
3. 设置屏幕尺寸。如果选择预置的机型配置，会自动填充各块屏幕的分辨率和DPI。也可选择Custom手动输入各块屏幕的分辨率和DPI，点击确认完成创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/E7Cbq7ekSnKknppCLFMqBg/zh-cn_image_0000002820681191.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAF418664CA027A90952D784209133ADD27A55E00229014401515435164E8430)
4. 新创建的预览器会显示在设备列表中。如需删除，可点击删除按钮，即可删除该自定义设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/8qgjfpeXRWy60CH--0CM5g/zh-cn_image_0000002792001228.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC9A8C0BF6CFB39FD960945755B5361B16C77041D9B9789C25B9C8D5380CA7D0)

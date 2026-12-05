---
title: "多页签组件用法"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/multiple-tabs-component-0000002762846661
fileName: multiple-tabs-component-0000002762846661
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 卡片 > 自定义卡片编辑"
updated: "2026-11-02 09:09:46"
---
# 多页签组件用法

一、子页签个数允许设置固定个数和绑定变量。

切换子页签数量的类型会导致页签组件的所有子页签内容清空，请提前考虑好页签数量类型，谨慎切换。

点击切换子页签数量模式时，将弹出提示框确认是否更改：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/qQ38yjDlT0CvbpTnysymrA/zh-cn_image_0000002762846839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=A82210095F66A81D4E623E1E55968AA45F39D9C6104607CDB3D10983C31FF0D2)

1、固定个数

需要手动输入每个子页签的名称，点击编辑按钮可以配置子页签的交互属性和图标内容，图标内容非必填。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/QyFRz_rFRgmYrBl3AQMZjQ/zh-cn_image_0000002763006723.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=98C380574FC2B787DB6593FDB0BDA65005E74DE68870E1D920AB36E3A3D9F09E)

允许每个子页签下配置不同的内容，拖入组件配置即可，点击切换按钮，可以切换当前编辑的子页签。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/_yBQ00m1QEaayYmZgICiCw/zh-cn_image_0000002733447198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1E13CDBAD5459404538590DF4EC71AF9DFF84D90790D065E5B218045F2BE575)

允许删除和新增子页签。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/3IN6aRvQQnejqe53A3pt7g/zh-cn_image_0000002733287320.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FBA5D23B825A042356173D17A6CD03D3CCA05D793BD4AEE9ADF5DD4BBFC8E35)

默认选中子页签指的是卡片在端侧展示的时候的初始子页签，仅用于下发给端侧的字段，不影响云侧显示。

2、绑定变量

整个页签绑定一个数组变量，然后每个子页签的名称、可交互属性、图标、子页签具体内容绑定数组里的子元素的属性，类似列表，每个子页签的构成组件完全相同，具体值不同。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/qq90hTqtRiKTCb5kyjiFyA/zh-cn_image_0000002762846841.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEF017A4F6A0BF666EFF6463D73C9A4BB9AFBAFC36560C51B0C8A91EF1362463)

编辑子页签选框，等同于固定个数类型的切换按钮，用于切换不同的子页签预览。

默认选中子页签，等同于固定个数的默认选中子页签，用于卡片在端侧展示的时候的初始子页签，仅用于下发给端侧的字段，不影响云侧显示。

二、组件配置

1、胶囊型和下划线型

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/mJk5UsIzQfm2wP5o2uEJew/zh-cn_image_0000002763006725.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8E66DBD85C330CB785D14C928825E0238581C1CD23F0864397AAC3929EC17C0)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/w7dRM2S0Q7qoEu8vDphtZQ/zh-cn_image_0000002733447200.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=80DE00373C18743D8E4DCD8BC7AA41301AA8F02F7A38D627203623776082E744)

胶囊型允许配置选中和未选中时的填充颜色、边框颜色、字体颜色，类似标签。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/yn7EcnfeRQeGKz0mgVpLaw/zh-cn_image_0000002733287322.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F51FE7B86F183C51057FD402D706D92E28CFF864601886325F7D9F4236E3934)

下划线型只允许配置选中和未选中时的字体颜色。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/HOustPZRQ_2W23x0mA5Z6Q/zh-cn_image_0000002762846843.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AC159546FC3F50716EAAE2ACBA40C7BFB5318D272609522C870D77F89067E7C)

2、背景颜色

指的是整个子页签的背景颜色。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/Qv1BppNnTX--xLh5_Y0yzA/zh-cn_image_0000002763006727.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C23079B47DA92D780B40DEDDE098255BC1575C1598845DF831E3F139191E1B1)

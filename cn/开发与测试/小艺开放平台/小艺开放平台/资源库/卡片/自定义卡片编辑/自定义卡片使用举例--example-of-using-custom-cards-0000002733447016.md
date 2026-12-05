---
title: "自定义卡片使用举例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/example-of-using-custom-cards-0000002733447016
fileName: example-of-using-custom-cards-0000002733447016
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 卡片 > 自定义卡片编辑"
updated: "2026-11-02 09:09:39"
---
# 自定义卡片使用举例

**华为商城卡片**

构建思路：将卡片分为顶部栏和商品栏上下两部分依次绘制

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/RFiLXRl0SX-OVB8JO1KEnQ/zh-cn_image_0000002733447130.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EA2E786821A8F0CE54E6839D6715D6C0D35AE291ADA9FF3B8FE077EDC570DF0)

**顶部栏效果实现**

框架搭建效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/Two5oWAnRJGQ26kJalowYQ/zh-cn_image_0000002733287256.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AB178CE6D3195D543DF77AA8F46C61E130E3BA9EB79F9389B8861F955A4B926)

框架搭建实现步骤

1、选择外层行布局（将元素横向排列的容器），在右侧属性栏中内部组件位置找到水平对齐方式，选择两端对齐。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/3xXh-lvcQg2k-68mlZ6D0Q/zh-cn_image_0000002762846773.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F7F2597D107C01307A435F27B18FDF7793AB9CAFCB0505D29134CB926CC102F)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/uAf5DwIiTC2ISAXWhkZ51A/zh-cn_image_0000002763006659.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE402A4DA237DAB35379E32DCACAAD80CB1290A55D4D2951D48C9DAE326DF62D)

2、插入新的行布局，在其内依次插入图片组件和文本组件后，宽高设为自动。再次插入新的行布局，依次插入文本组件和图标组件，将其宽高设为自动。

（将行布局作为容器，把两个基础组件绑定为一个小单元）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/iGun2rXxTuKjZUN1Bz1R6w/zh-cn_image_0000002733447132.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=A268C91EA62BA27439317CF805DD9353E94EEAAAD74F3991F88F1CAAE6B011C6)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/KZJ62bjgSpqgdlNOVxguGQ/zh-cn_image_0000002733287258.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A178ABE2E8FD57056CAD6116EAADF6E22B37989C3059986825CD8C34382C5BD)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/yOvwOsNNRJSuQk05CbSJMg/zh-cn_image_0000002762846775.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F4CC62337557892207FD5FF70FE4A3FD3357E9A9EB6CB8C16FEB7FBB2216C5E)

3、然后将上述三个行布局内边距设为0。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/mrAPZprhRvy_xdyXi_Y88g/zh-cn_image_0000002763006661.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8971BCE18381EF5CBE7132351E99ABC8878AF436FB23260C0EA418E2D54B0C6)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/6nQqzVNgRTiNB5M0L2io5Q/zh-cn_image_0000002733447136.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC455A01B4D62687F312814A4F068899A13B61D7CAA1E2DA31CAEE8B6E4137D0)

样式配置效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/WANUdooyQm-yHAfzXdKLVQ/zh-cn_image_0000002733287260.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAB6CB6805FF230681B4C8B4B05AC76BBAF888FF819AFE17BD4DDCE55C10E456)

样式配置实现步骤

1、通过变量绑定的方式，给图片组件绑上变量globalContent.logo对应的图片地址

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/qemNBJIRTxOc8nGoc5vHgg/zh-cn_image_0000002762846777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=A824554CD95B8F99214FF6B6A550B50C818DAD4373C4C9718BD98A5536BE684D)

2、进行样式配置，图片尺寸选择自定义、宽高比选择1:1、宽度设为20px、图片缩放类型为等比缩放。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/Y3UH8oedRF2mmKagTaOR3w/zh-cn_image_0000002763006663.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B3DCC56C17901B5418E2BE0F3304D2D792269E000E82754B2695BF768EC04D4)

3、文本组件“商城”：字体大小：12、字体粗细：700、不透明度：100%；文本组件“更多”：字体大小：10、字体粗细：500、不透明度：60%。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/Pj_0_8oAT5uYfW5HA-ltsw/zh-cn_image_0000002733447138.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F24E6BBC40EC77636DC7D7B9D073ED479EDB28B6C0AED8D7E6CBEE13F3A49B1)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/QQYY6gXMS3SBc_h8V2hc-w/zh-cn_image_0000002733287262.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=707594BC5BF64BA10112C8CD591F20096334472647C9132BF3952E312905C812)

4、图标标签：“向右”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/uDSGIScgT4GvXuZJUnJx1w/zh-cn_image_0000002762846779.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E7E96BA6BEB46E780696907FB3D56323B814EB47C134F6E5372D6A88A384DB2)

**技巧：组件间距设置方法**

1、在行布局组件的默认设置下，可能会出现这种组件间距过小而影响视觉体验的情况：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/-I_Rei_ERz6FmbYKpY4aOA/zh-cn_image_0000002763006665.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=36AB3754A1090191151D6146768A1658B271FDA64E62B9D1A47383AC9CDF83FC)

此时，您可以通过改变该行布局组件的组件间距属性来调整相关效果。首先，在画布或结构页面中选中该行布局组件：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/91Bew1apTYSLL2Xkqulvbw/zh-cn_image_0000002733447140.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=205E8D9EB8365A3354E384B2E842DD3DBCCA043B8EF76727D16832F4849D3F6A)

行布局设置组件间距为4，图片组件和文本组件外边距设为0，即可改善视觉效果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/ZYLq6Yw8RNOzyaNBQTIF6w/zh-cn_image_0000002733287264.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=D025EA9BC70602CA1D950B71248B7BAAE3E37A82601913402E1405629453468A)

2、类似的，将右侧的行布局组件设置为组件间距为0，图片组件的右侧外间距设为2，或者文本组件左侧外间距设为6（由于标签组件左右有留白，间距为2的效果大于第一点间距为4的效果）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/_ZbN_pmtSGi1jwqfgqwevA/zh-cn_image_0000002762846781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BCC2A9D86A9215C2460FFC941DDEE3350C38E8831A91022B9EA36FEF7E9D9F3) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/IpM-Vo_PRDKIjxihTd3KlQ/zh-cn_image_0000002763006667.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=2536374A3EB406515AC340949501B1F62F76109FD5EC7071E0D5C8CAAB18A427)

**商品栏效果实现**

1、动态列表组件的视觉效果与绑定的数组变量有关。例如，在变量页面选择添加变量选项，创建一个有3项内容的数组变量：

```
"listContent": [
    {
        "button3":"购买",
        "listLeftImage": "https://res.vmallres.com/pimages//uomcdn/CN/pms/202404/gbom/6942103121098/800_800_E02C87D685D08071877D20E410E8A04Emp.png",
        "listMainTitle": "HUAWEI Pura 70 Ultra",
        "listSubTitle1Sub1": "超聚光伸缩摄像头，超高速风驰闪拍，双卫星通信",
        "listSubTitle2Sub1": "新品",
        "listSubTitle2Sub2": "12期0分期利息",
        "listSubTitle2Sub3": "赠积分",
        "listSubTitle3Sub1": "￥9999.0"
    },
    {
        "button3":"购买",
        "listLeftImage": "https://res1.vmallres.com/pimages/uomcdn/CN/pms/202404/gbom/6942103121081/800_800_E01463FFB1D9208814652C56045C5234mp.png",
        "listMainTitle": "HUAWEI Pura 70 Ultra",
        "listSubTitle1Sub1": "超聚光伸缩摄像头，超高速风驰闪拍，双卫星通信",
        "listSubTitle2Sub1": "新品",
        "listSubTitle2Sub2": "12期0分期利息",
        "listSubTitle2Sub3": "赠积分",
        "listSubTitle3Sub1": "￥9999.0"
    },
    {
        "button3":"购买",
        "listLeftImage": "https://res.vmallres.com/pimages//uomcdn/CN/pms/202404/gbom/6942103120374/800_800_606AD050130CDD9F17DBBB7EECDD9B4Amp.png",
        "listMainTitle": "HUAWEI Pura 70",
        "listSubTitle1Sub1": "超高速风驰闪拍，第二代昆仑玻璃，双超级快充",
        "listSubTitle2Sub1": "新品",
        "listSubTitle2Sub2": "12期0分期利息",
        "listSubTitle2Sub3": "赠积分",
        "listSubTitle3Sub1": "￥5999.0"
    }
]
```

然后为动态列表组件绑定该数组变量，系统便会自动遍历数组并绘制对应的动态列表组件，其中动态列表的区块数量与数组长度相同：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/tEOQy-b3QGW-oH2SEgFLUw/zh-cn_image_0000002733447142.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=95E1E08F45164EF4F96929DF388A6E96DAF479D6031860098DD18068FB6043A2)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/7dJUoneUSGuNFcZfVz4QuQ/zh-cn_image_0000002733287266.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F80A053D86C1EECB913300D57C959E90E8DA22B1392ECFF363DB8BAB53F5F3F)

2、给图片组件绑定对应的变量，由于listContent数组中，每项的listLeftImage的内容不同，因此系统生成卡片时，每一区块中的图片组件会对应地根据不同的图片地址生成对应的图片。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/XIXQLbbeS2uN-9qYtQpTqQ/zh-cn_image_0000002762846783.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=85DA77BAB8223B2D773314FB804CF0FFF0DFEEC8EDC1105D8C74EFE9132EF166)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/uKNj8J00QxqeauggWMFqeQ/zh-cn_image_0000002763006669.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=84DDD5F5DC45458A1AF50602D97DC18B45D117A14ECE7B49B3F7AEEE470B1F1B)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/nbUHPtKsR223hEgMDrXi0g/zh-cn_image_0000002733447144.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB325581D0695B09C6E6D9DC7F71D20AB14C3E3C1F94EB9B425E425DD2FFC74D)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/L-tTSpSVQy6I4GXCQMIfTw/zh-cn_image_0000002733287268.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=607C75A5A11CCCBE488D0E6912BB71D91B13F87F7EFB242F3FC051EFF3030BC8)

3、标签组件可设置圆角大小，左上和左下圆角为20、右上和右下圆角为4，根据需求来调整。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/PLo9ENjqREmVG_DkQD_aAA/zh-cn_image_0000002762846785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=180C71822B2CE04E171D79A84B6C45B07390F80980A1141A77ECBDCDE500903E)

4、选择需要复制的组件，点击+按钮，再更换文本内容，能够提高开发效率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/wbqObv0QTv-1WrASCXzGGQ/zh-cn_image_0000002763006671.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=605AA9EB0A8C55A74666BF533042A7A7D11727B7748F4ACDEDA8766C6808AA92)

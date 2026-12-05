---
title: "Linear Layout (Row/Column)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-linear
fileName: arkts-layout-development-linear
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Component Layouts > Building a Layout"
updated: "2026-12-02 11:51:24"
---
# Linear Layout (Row/Column)

#### Overview

Linear layout is the most frequently used layout in development, implemented using the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) or [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) linear containers. As the foundation for other layouts, linear layout arranges child elements sequentially along either the horizontal axis (in a **Row** container) or vertical axis (in a **Column** container). You can choose between **Row** and **Column** containers based on your desired arrangement direction.

When nesting multiple components in a complex UI, excessive nesting depth or too many nested components in layout containers will incur additional overhead. It is recommended to optimize performance by removing redundant nodes, using layout boundaries to reduce layout calculations, and properly applying rendering control syntax and layout component methods. For details, see [Layout Optimization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-optimization-guidance).

**Figure 1** Child element arrangement in a Column container

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/DH6pwE4CSxKHCmpaKi95Yg/en-us_image_0000002800108976.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD25D2D39796074A311261B57B0B47CDDA9B396ABE40C806C3C6F6D7970DA29E)

**Figure 2** Child element arrangement in a Row container

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/MsKf0Ue2QMSvlageAQtB4Q/en-us_image_0000002828548873.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA0B7331F6D4923406E3DBA2EC6E5D57300FCF4C5C88CF2EC8764ECD41177A63)

#### Basic Concepts

- Layout container: container component that is able to lay out other elements as its child elements. The layout container calculates the size of its child elements and arranges the layout.
- Layout child element: element inside the layout container.
- Main axis: axis along which child elements are laid out by default in the linear layout container. The **Row** container's main axis is horizontal, while the **Column** container's main axis is vertical. (For details, see [Basic Concepts](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-flex-layout#basic-concepts).)
- Cross axis: axis that runs perpendicular to the main axis. The **Row** container's cross axis is vertical, while the **Column** container's cross axis is horizontal. (For details, see [Basic Concepts](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-flex-layout#basic-concepts).)
- Spacing: distance between child elements.

#### Spacing Child Elements Along the Arrangement Direction

Inside a layout container, you can use the [space](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row#rowoptions18) attribute of the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component or the [space](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column#columnoptions18) attribute of the [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) component to set the spacing between child elements along the main axis, creating an evenly spaced effect.

#### In the Column Container

**Figure 3** Layout child element spacing in the arrangement direction in the Column container

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/TEThdqIES_usV6z2x3yU8g/en-us_image_0000002828668797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6497A610D923460273862152DE457AEA4503B0D128459FEA575062609A76D4D)

```
Column({ space: 20 }) {
  Text('space: 20').fontSize(15).fontColor(Color.Gray).width('90%')
  Row().width('90%').height(50).backgroundColor(0xF5DEB3)
  Row().width('90%').height(50).backgroundColor(0xD2B48C)
  Row().width('90%').height(50).backgroundColor(0xF5DEB3)
}.width('100%')
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/FLKr0x1vSGCy-CgEmIzUfw/en-us_image_0000002800268918.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=129387D9473AF716BE4432F1C5259B5BE07526496106E1F1A094DC8E076C0DE2)

#### In the Row Container

**Figure 4** Layout child element spacing in the arrangement direction in the Row container

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/QWbdvq8JQLOKc2xdOxiBSQ/en-us_image_0000002800108978.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=9271E5C7CB6DC264F0760A717258EB09C119826F7DA2CBF689F4527EBA601F6F)

```
Row({ space: 35 }) {
  Text('space: 35').fontSize(15).fontColor(Color.Gray)
  Row().width('10%').height(150).backgroundColor(0xF5DEB3)
  Row().width('10%').height(150).backgroundColor(0xD2B48C)
  Row().width('10%').height(150).backgroundColor(0xF5DEB3)
}.width('90%')
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/VeXTv9rXQ-6dcZ2hBVuFIA/en-us_image_0000002828548875.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C7E32149BDD9B1C7D881A2DD3CDC87BAB52751D3B75835F1F37D60508D0CBE0)

#### Arranging Child Elements Along the Main Axis

In the layout container, you can use the [justifyContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column#justifycontent8) attribute to set the arrangement mode of child elements along the main axis. The arrangement may begin from the start point or end point of the main axis, or the space of the main axis can be evenly divided.

#### Vertical Alignment of Child Elements in the Column Container

**Figure 5** Vertical alignment of child elements in the Column container

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/m9oGwmmFTiOLE11OOH9Yag/en-us_image_0000002828668799.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4CE5F1177E83B076BA28B84C81E37E1B44667E3B0B2F1FAF38363FBCD1EC2CB)

- **justifyContent(FlexAlign.Start)** (default value): The elements are vertically aligned with each other toward the start edge of the container.
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.Start)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/OgzIDAHCRfuwcf15t_ORJw/en-us_image_0000002800268920.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=297E63A093A679A8CC01E5BE13EA85F587606D0D4F60C75BEC060F41702236E1)
- **justifyContent(FlexAlign.Center)**: The elements are vertically aligned with each other toward the center of the container. The space between the first component and the start edge is the same as that between the last component and the end edge.
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.Center)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/5zL1U3mXTPSFOtrKlIuMbA/en-us_image_0000002800108980.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=60E6DE9E66C74A6BEF7FB4336A6540B0424B38843C72B52D76816B6B535D91D9)
- **justifyContent(FlexAlign.End)**: Aligns elements to the end in the vertical direction. The last element is aligned with the end of the line, and the other elements are aligned with the one after them.
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.End)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/_nqr6YhiTlSfKChRlyWpvA/en-us_image_0000002828548877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=D55C155253807FB3B36F881632491D312BA912E20FB38BD157FCE5B1CA18A98E)
- **justifyContent(FlexAlign.SpaceBetween)**: The elements are evenly distributed vertically. The space between any two adjacent elements is the same. The first element is aligned with the start edge, the last element is aligned with the end edge, and the remaining elements are distributed so that the space between any two adjacent elements is the same.
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceBetween)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/FO_1Lik8R9GueGRlZNIqvw/en-us_image_0000002828668801.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEB6545E95BF0732C8B1D2770526C4074A7900EFE0438C0C6D6840BA33D8DD49)
- **justifyContent(FlexAlign.SpaceAround)**: The elements are evenly distributed vertically. The space between any two adjacent elements is the same. The space between the first element and start edge, and that between the last element and end edge are both half the size of the space between two adjacent elements.
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceAround)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/Znk5qxtNTc-0Umttjb5ENw/en-us_image_0000002800268922.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BE523BF84F6DBC6A00145AFB8BDA350932B7095E6A0AA0101175C07E7FC3EBE)
- **justifyContent(FlexAlign.SpaceEvenly)**: The elements are evenly distributed vertically. The space between the first element and start edge, the space between the last element and end edge, and the space between any two adjacent elements are the same.
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').height(300).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceEvenly)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/zzqEdHJCQrKZAIGZnw8Bzw/en-us_image_0000002800108982.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=2417ED5FC526121526397E8329B4E4198B833A32263812E7F29329F41E3E88C9)

#### Horizontal Alignment of Child Elements in the Row Container

**Figure 6** Horizontal alignment of child elements in the Row container

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/cQ14rHujT4ySSu09jPVr2Q/en-us_image_0000002828548879.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D53D5023381E407B745CA81FF340F71A82207089EBE1D286DB9551C82D023D9)

- **justifyContent(FlexAlign.Start)** (default value): Aligns elements to the start in the horizontal direction. The first element is aligned with the beginning of the line, and the subsequent elements are aligned with the one before them.
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.Start)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/uUUMBzI_T9-Mf4SN8RjsSw/en-us_image_0000002828668803.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7A7C1B6BA15E43D9EA558A8ACDE930F570F9E836DC11CDEA651E805099D4881)
- **justifyContent(FlexAlign.Center)**: The elements are horizontally aligned with each other toward the center of the container. The space between the first component and the start edge is the same as that between the last component and the end edge.
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.Center)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/QTmbNHhwThGSFclVBODBbA/en-us_image_0000002800268924.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4720AD4C87551FA0E67385E230D3C6E4F5F6E54EDD3A3FBB38C8CA7153AE742)
- **justifyContent(FlexAlign.End)**: The elements are horizontally aligned with each other toward the end edge of the container.
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.End)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/pU-UCc28T0Szo_VpB_BlTg/en-us_image_0000002800108984.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=26CDC97853FFF437AFD2A08B0A6E3FF11D37B2BB334304D5B4CDFC15E346C112)
- **justifyContent(FlexAlign.SpaceBetween)**: The elements are evenly distributed horizontally. The space between any two adjacent elements is the same. The first element is aligned with the start edge, the last element is aligned with the end edge, and the remaining elements are distributed so that the space between any two adjacent elements is the same.
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceBetween)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/IsGqNDcNSmugmQW8gHOyDQ/en-us_image_0000002828548881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DDDF4AD14A816F2D901051064328174297AA931B9418A6BA2621B9D25B05C23)
- **justifyContent(FlexAlign.SpaceAround)**: The elements are evenly distributed horizontally. The space between any two adjacent elements is the same. The space between the first element and start edge, and that between the last element and end edge are both half the size of the space between two adjacent elements.
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceAround)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/9m9D__UcSSWUmhBHY-_EDQ/en-us_image_0000002828668805.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=01D390FD2FEEB620FBE077781D4F9B73128B5CB59BEAABD4C3B7B5398BC255EF)
- **justifyContent(FlexAlign.SpaceEvenly)**: The elements are evenly distributed horizontally. The space between the first element and start edge, the space between the last element and end edge, and the space between any two adjacent elements are the same.
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).backgroundColor('rgb(242,242,242)').justifyContent(FlexAlign.SpaceEvenly)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/v9R3W1MJS4q6LwQK6w6pIA/en-us_image_0000002800268926.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BDE921396B49ED4143732AF817D76255D8A9A9713DD9E36DBB149D9CD8F0F22)

#### Aligning Child Elements Along the Cross Axis

You can use the [alignItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column#alignitems) attribute to configure the alignment of child elements along the cross axis (perpendicular to the arrangement direction) within the layout container. This alignment remains consistent across screens of different sizes. The value is of the [VerticalAlign Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#verticalalign) type when the cross axis is in the vertical direction and the [HorizontalAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#horizontalalign) type when the cross axis is in the horizontal direction.

The layout container also provides the [alignSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-flex-layout#alignself) attribute to control the alignment mode of a single child element along the cross axis. This attribute has a higher priority than the **alignItems** attribute. This means that, if **alignSelf** is set, it will overwrite the **alignItems** setting on the corresponding child element.

#### Horizontal Alignment of Child Elements in the Column Container

**Figure 7** Horizontal alignment of child elements in the Column container

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/_4TBecc6SCedwc5Qtl7JKA/en-us_image_0000002800108986.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD37DEB8AADDA7BEA8DF0E62BD10CB499172F83AE76EF092AA0AD02BB0143ECE)

- **HorizontalAlign.Start**: Child elements are left aligned horizontally.
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').alignItems(HorizontalAlign.Start).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/Sa0R1Yw2S_yJ-QSmAsWPfg/en-us_image_0000002828548883.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=F137FC77FD36D94237763685EA482D82C9D087900953E904BACC7F9ADD61D9C1)
- **HorizontalAlign.Center** (default value): Child elements are center-aligned horizontally.
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').alignItems(HorizontalAlign.Center).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/DZv22Xv_S8-M-4n4NIlFkg/en-us_image_0000002828668807.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF8FB6A6EB494C8D26185462657325C3056BBE8D5143FD159B6839B64968AF96)
- **HorizontalAlign.End**: Child elements are right-aligned horizontally.
  ```
  Column({}) {
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('80%').height(50).backgroundColor(0xF5DEB3)
  }.width('100%').alignItems(HorizontalAlign.End).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/Emf7TzpJSPmOdSt7V4a1tA/en-us_image_0000002800268928.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=712F0589234304CD42FFB8177810B9768939DE3A4BE80CD01B5073AEF85C4FA1)

#### Vertical Alignment of Child Elements in the Row Container

**Figure 8** Vertical alignment of child elements in Row container

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/Bc1BowuvQ5iioha4VTg1qg/en-us_image_0000002800108988.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=92AB671BC4CE5DF9E7142C69D9EE678AA297D23F0396A54B1C426942F1A74370)

- **VerticalAlign.Top**: Child elements are top-aligned vertically.
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).alignItems(VerticalAlign.Top).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/Fw3zgdtVSreAjrmykDG7kg/en-us_image_0000002828548885.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=126D4C15B114BA0A0FE4F84FFCBE3040F228C790B00E8A35CFBA97466116C03D)
- **VerticalAlign.Center** (default value): Child elements are center-aligned vertically.
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).alignItems(VerticalAlign.Center).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/KRrpXAeXTFaf6Yy4SkxVnQ/en-us_image_0000002828668809.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E6C6F289290D8F9DE79A35FC6EFC6BEA3A4F69513D7612B92DD8054F283B27C)
- **VerticalAlign.Bottom**: Child elements are bottom-aligned vertically.
  ```
  Row({}) {
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xD2B48C)
  
    Column() {
    }.width('20%').height(30).backgroundColor(0xF5DEB3)
  }.width('100%').height(200).alignItems(VerticalAlign.Bottom).backgroundColor('rgb(242,242,242)')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/uPrV5XbTSL6FxN9wvfKIcQ/en-us_image_0000002800268930.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E242BFD81127A98E198B1618837BF4C46437BC24C48F835D0446BAC79C278DA)

#### Implementing Adaptive Stretching

In linear layout, adaptive stretching is achieved by using the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component, which automatically fills the empty spaces in the container – **Row** or **Column** – along the main axis. Just add the width and height as a percentage, and then adaptive scaling will take effect once the screen width and height change.

```
@Entry
@Component
struct BlankExample {
  build() {
    Column() {
      Row() {
        Text('Bluetooth').fontSize(18)
        Blank()
        Toggle({ type: ToggleType.Switch, isOn: true })
      }.backgroundColor(0xFFFFFF).borderRadius(15).padding({ left: 12 }).width('100%')
    }.backgroundColor(0xEFEFEF).padding(20).width('100%')
  }
}
```

**Figure 9** Portrait mode (adapts to the screen's narrow edge)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/AjFdCtPHRRilVtOXirBubg/en-us_image_0000002800108990.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A4B1C4EAE72C0C060CE6A550932DB1A626F7CB6B1522D075048A4C4926E7919)

**Figure 10** Landscape mode (adapts to the screen's wide edge)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/_kYI3q1kTnibf09A52ybnA/en-us_image_0000002828548887.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1C544CAB185A59EC5343EA9C6B160E43A5622AAECB9E7C196B9130DF6AFC1F0)

#### Implementing Adaptive Scaling

Adaptive scaling means that the size of a child element is automatically adjusted according to a preset ratio to fit into the container across devices of various screen sizes. In linear layout, adaptive scaling can be achieved using either of the following methods:

- When the container size is determined, use [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) to set the weight of a child element during layout. The container space is then allocated along the main axis among the element and sibling elements based on the set layout weight, ignoring the size settings of the elements themselves.
  ```
  @Entry
  @Component
  struct LayoutWeightExample {
    build() {
      Column() {
        Text('1:2:3').width('100%')
        Row() {
          Column() {
            Text('layoutWeight(1)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(1).backgroundColor(0xF5DEB3).height('100%')
  
          Column() {
            Text('layoutWeight(2)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(2).backgroundColor(0xD2B48C).height('100%')
  
          Column() {
            Text('layoutWeight(3)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(3).backgroundColor(0xF5DEB3).height('100%')
  
        }.backgroundColor(0xffd306).height('30%')
  
        Text('2:5:3').width('100%')
        Row() {
          Column() {
            Text('layoutWeight(2)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(2).backgroundColor(0xF5DEB3).height('100%')
  
          Column() {
            Text('layoutWeight(5)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(5).backgroundColor(0xD2B48C).height('100%')
  
          Column() {
            Text('layoutWeight(3)')
              .textAlign(TextAlign.Center)
          }.layoutWeight(3).backgroundColor(0xF5DEB3).height('100%')
        }.backgroundColor(0xffd306).height('30%')
      }
    }
  }
  ```
  **Figure 11** Landscape mode
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/mervU6g4TYuEhRxyEVQEuw/en-us_image_0000002828668811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DAC06CB9319BCC397E78C5414B0BA33D93A5ADBA738E68DE373E5D25C91B921)
  **Figure 12** Portrait mode
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/V-NGLtE3RpGjN9MG_8GixA/en-us_image_0000002800268932.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3CAD3304EF15E4172085E27ABDCDB9C6DBA4AF4BBB2198D134C47F9DDE632B1)
- When the parent container size is fixed, use percentages to set the widths of child elements and sibling elements, so that they maintain a fixed adaptive ratio on devices of any size.
  ```
  @Entry
  @Component
  struct WidthExample {
    build() {
      Column() {
        Row() {
          Column() {
            Text('left width 20%')
              .textAlign(TextAlign.Center)
          }.width('20%').backgroundColor(0xF5DEB3).height('100%')
  
          Column() {
            Text('center width 50%')
              .textAlign(TextAlign.Center)
          }.width('50%').backgroundColor(0xD2B48C).height('100%')
  
          Column() {
            Text('right width 30%')
              .textAlign(TextAlign.Center)
          }.width('30%').backgroundColor(0xF5DEB3).height('100%')
        }.backgroundColor(0xffd306).height('30%')
      }
    }
  }
  ```
  **Figure 13** Landscape mode
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/CUlXIlLCTC6CRwP39VKzNg/en-us_image_0000002800108992.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=89498C19E53D006047AFDC1967386105D49E93FBE57E3158383483AD31A80B53)
  **Figure 14** Portrait mode
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/jkkf3czwQPi79bwIwF58vg/en-us_image_0000002828548889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=81EC0DF5B15BC4A7CB66EAB7B99D06626E76E62151CF1A46A0B008DE0A7F0ED3)

#### Implementing Adaptive Extension

Adaptive extension allows users to drag the scrollbar to access content beyond the visible screen area. This feature is particularly useful when container content exceeds the available screen space. Below are the methods to implement adaptive extension in linear layout:

- [Add a scrollbar to a List component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-list#adding-a-scrollbar): If the list items cannot be fully displayed on one screen, you can place the child elements in different components and employ a scrollbar to display them. Use the [scrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollbar) attribute to set the scrollbar status and the [edgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#edgeeffect) attribute to set the rebound effect when the scrollbar has reached the edge.
- Use a [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) component: When one screen is not able to accommodate the full content, you can wrap a **Scroll** component at the outer layer of the **Column** or **Row** component to implement a scrollable linear layout.
  Example of using a **Scroll** component in the vertical layout:
  ```
  @Entry
  @Component
  struct ScrollVerticalExample {
    scroller: Scroller = new Scroller();
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
  
    build() {
      Scroll(this.scroller) {
        Column() {
          ForEach(this.arr, (item?:number|undefined) => {
            if(item != undefined){
              Text(item.toString())
                .width('90%')
                .height(150)
                .backgroundColor(0xFFFFFF)
                .borderRadius(15)
                .fontSize(16)
                .textAlign(TextAlign.Center)
                .margin({ top: 10 })
            }
          }, (item:number) => item.toString())
        }.width('100%')
      }
      .backgroundColor(0xDCDCDC)
      .scrollable(ScrollDirection.Vertical) // Vertical scrolling.
      .scrollBar(BarState.On) // The scrollbar is always displayed.
      .scrollBarColor(Color.Gray) // The scrollbar color is gray.
      .scrollBarWidth(10) // The scrollbar width is 10.
      .edgeEffect(EdgeEffect.Spring) // The spring effect is produced when the scrollbar has reached the edge.
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/zyrkBt5vSGGIOBpCZsqO3Q/en-us_image_0000002828668813.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=72072A5635C43B034B3F83DC55DFB3D1AB0F97AD755DD79B59C24BD1C96245D7)
  Example of using a **Scroll** component in the horizontal layout:
  ```
  @Entry
  @Component
  struct ScrollHorizontalExample {
    scroller: Scroller = new Scroller();
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
  
    build() {
      Scroll(this.scroller) {
        Row() {
          ForEach(this.arr, (item?:number|undefined) => {
            if(item != undefined){
              Text(item.toString())
                .height('90%')
                .width(150)
                .backgroundColor(0xFFFFFF)
                .borderRadius(15)
                .fontSize(16)
                .textAlign(TextAlign.Center)
                .margin({ left: 10 })
            }
          })
        }.height('100%')
      }
      .backgroundColor(0xDCDCDC)
      .scrollable(ScrollDirection.Horizontal) // Horizontal scrolling.
      .scrollBar(BarState.On) // The scrollbar is always displayed.
      .scrollBarColor(Color.Gray) // The scrollbar color is gray.
      .scrollBarWidth(10) // The scrollbar width is 10.
      .edgeEffect(EdgeEffect.Spring) // The spring effect is produced when the scrollbar has reached the edge.
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/k2gAu5wwS_ypA3M_0RzacA/en-us_image_0000002800268934.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=654B0C519DAD5E05EF0E6365531BABB99A9B1FF6069EBA6B2E7A3BB3B156EC8E)

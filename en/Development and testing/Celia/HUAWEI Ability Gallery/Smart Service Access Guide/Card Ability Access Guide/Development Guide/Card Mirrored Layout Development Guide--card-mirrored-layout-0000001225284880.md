---
title: "Card Mirrored Layout Development Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/card-mirrored-layout-0000001225284880
fileName: card-mirrored-layout-0000001225284880
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Card Mirrored Layout Development Guide

Card Mirrored Layout Development Guide

In the card engine for versions 1060 or later, components support the common attribute **dir**, which implements the mirrored layout function through its three enumerated values: **ltr** (left-to-right layout), **rtl** (right-to-left layout), and **auto** (default layout). The default value is **auto**, indicating that the system layout is used.

**Development Procedure**

**1. Adding the dir Attribute to the Root Layout of a Card**

```
<template>
  <div dir="{{mode}}">
       <text class="text1">Text</text>
    ...
  </div>
</template>
```

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162840.21687899846049658254167155645756:50001231000000:2800:06CDEB85D2DE04013FCF08A8C8C4960937ACE880ED685130BAF14D1B73E8DB7A.png?needInitFileName=true?needInitFileName=true)

*mode* indicates the layout to be used by a card. The enumerated values are **ltr**, **rtl**, and **auto**.

**2.****Determining the Layout**

Use either of the following methods to determine whether to mirror the card layout based on the service requirements, and then set the **dir** attribute accordingly:

(1) Based on the system language setting. To obtain the layout used in the system language, call the **system.configuration**API as follows:

this.mode = configuration.getDirection();

(2) Based on the card language setting.

(3) Coding a Set of Mirrored Layouts

Code layouts with the **ltr** and **rtl** attributes respectively, so that they mirror each other.

Sample code:

```
.ltr .text1 {
  text-align: right;
margin-left: 20px
}
.rtl .text1 {
  text-align: left;
}
```

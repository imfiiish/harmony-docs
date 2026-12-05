---
title: "Grid-based Card Development Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/grid-based-card-development-0000001225764772
fileName: grid-based-card-development-0000001225764772
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Grid-based Card Development Guide

#### **1. HUAWEI Ability Gallery Card Grid**

To achieve the optimal display effects on devices with different dimensions, we have provided a set of card UX basic specifications in [Ability Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/content-0000001225764748#section54091314145516) . This document provides guidance during development, for the various adaptation rule requirements.

Cards may be displayed in different smart scenarios, and on devices with different dimensions. Therefore, cards should have adaptive layouts, so that they can stretch, scale, and extend to adjust for different media and device requirements.

#### **2. Stretch-based Adaptation**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162840.82729002022322196750685358393348:50001231000000:2800:DFFD4A82F66E531D4E98D7763F89B4D1D36BC4949CFF444C8B1B6042D0CE1066.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162840.12186868695345511080739631072771:50001231000000:2800:434AEB9DC6D28AE085C6BFB67BFFBC915DCC76DE2E6155DE17C690F4A67C7124.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162840.12228207150054982176398640528163:50001231000000:2800:A0C51A3E0E2AF24E3EAB165B64032F615C7ECBA577E0032B3EE0B91BCAF112E7.png?needInitFileName=true?needInitFileName=true)

Stretch-based adaptation dictates that the widths of all elements are flexibly arranged, based on the overall width of the card. For details about the Flex layout, see the [A Complete Guide to Flexbox](https://css-tricks.com/snippets/css/a-guide-to-flexbox/).

The following describes various stretch-based scenarios.

(1) Single-Element Structure

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.54701052677072784719090544996915:50001231000000:2800:80513B1B2AB86AC573F7CECE1B641534CBA3983BDE38EBD2DFB6CDE624EA57C7.png?needInitFileName=true?needInitFileName=true)

Sample code:

```
  <div class="container">
    <div class="div-first">div>
  div>
  .container {
width: 100%;
     height: 100px; 
  }
  .div-first {
width: 100%;
     height: 100px;
    background-color: #00bfff;
  }
```

(2) Left-Right Structure

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.35042025682153541149073417937537:50001231000000:2800:C90245C741120F07D50DD4CC74BF255210C9C0DC879EC0AB62400405A7A4FB60.png?needInitFileName=true?needInitFileName=true)

Sample code:

```
 <div class="container">
    <div class="div-first">div>
    <div class="div-two">div>
  div>
  .container {
    width: 100%;
    height: 100px;
    justify-content: space-between;
  }
  .div-first {
    width: 120px;
    height: 100px;
    background-color: #00bfff;
  }
  .div-two {
    width: 300px;
    height: 100px;
    background-color: #00bf00;
  }
```

(3) Two-pane Structure

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.07452316385059821296838933657822:50001231000000:2800:1B22ED5DF23F6E84C0FD5AF8E19B785CE384BE2FC964055EE5DA99D5973B99A4.png?needInitFileName=true?needInitFileName=true)

Sample code:

```
  <div class="container">
    <div class="div-first">div>
    <div class="div-two">div>
  div>
.container {
    width: 100%;
    height: 100px;
  }
  .div-first {
    height: 100px;
    flex-grow: 1;
    background-color: #00bfff;
  }
  .div-two {
    height: 100px;
    flex-grow: 1;
    background-color: #00bf00;
  }
```

(4) Three-pane Structure

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.67246950359615262713696113901755:50001231000000:2800:10096F781509471FA03EBCDE3795368F33FEAFF58E85AB3925C3D6DCBF98E0BC.png?needInitFileName=true?needInitFileName=true)

Sample code:

```
  <div class="container">
    <div class="div-first">div>
    <div class="div-two">div>
    <div class="div-three">div>
  div>
  .container {
    width: 100%;
    height: 100px;
  }
  .div-first {
    height: 100px;
    flex-grow: 1;
    background-color: #00bfff;
  }
  .div-two {
    height: 100px;
    flex-grow: 1;
    background-color: #00bf00;
  }
  .div-three {
    height: 100px;
    flex-grow: 1;
    background-color: #00baaa;
  }
```

(5) Left-center-right Structure

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.10860202384100319933468575876984:50001231000000:2800:0702D3C96967A9FEBAF442E942ACD62B4EF955ECE41AAEFEAAEB115C520AC03C.png?needInitFileName=true?needInitFileName=true)

Sample code:

```
<div class="container">
    <div class="div-first">div>
    <div class="div-two">div>
    <div class="div-three">div>
  div>
  .container {
    width: 100%;
    height: 100px;
    justify-content: space-between;
  }
  .div-first {
    height: 100px;
    width: 150px;
    background-color: #00bfff;
  }
  .div-two {
    height: 100px;
    width: 150px;
    background-color: #00bf00;
  }
  .div-three {
    height: 100px;
    width: 150px;
  }
```

#### **3. Extension-based Adaptation**

The number of elements displayed on a card varies depending on the number of grids.

For example, the portrait mode on a mobile phone has usually 4 columns. The music recommendation card displays three recommendations. The same card is on the foldable screen, displaying 720dp-8 columns. The music recommendation card displays N+1 (4 in this instance) recommendations.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.90240655422858083467475760321146:50001231000000:2800:4BC6D2FC9D9E02DACC385E397BD487D628066CDBB59CA5266D96254DF8845831.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.91446997452550949836131385548989:50001231000000:2800:EC37630190A238D6F804F334724B563C87F905E9B1073408902383B0463DCD4F.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.69592610615164148598268203684281:50001231000000:2800:379EB7EBC7145A35383D6A02535B41114ECC0220EA6809010909730A14D7F947.png?needInitFileName=true?needInitFileName=true)

Grid Structure

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162841.00333099022926692906000248855167:50001231000000:2800:4D688A8FD56EC3B535E55289EA4C6799D24EB9415819AF8E6DC5F529430CB4D8.png?needInitFileName=true?needInitFileName=true)

Sample code:

```
data: {
            // Configure the grid.
            gridConfig: {
                'resolution': 1080,// Baseline value of the screen width, which does not need to be changed.
                'screenDensity': 3,// Screen pixel density, which does not need to be changed.
                'spacingM': 8,// Column spacing, in dp, which does not need to be changed.
                "itemWidth": 0, // Width of a column.
                "screen-small": {// Small screen width, whose range is (0, 600) dp.
                    "itemNum": 3,// Number of squares that a card occupies. Set this parameter according to the UX specifications for grid layout.
                },
                "screen-middle": {// Middle screen width, whose range is [600, 840) dp.
                    "itemNum": 4,
                },
                "screen-big": {// Large screen width, which is not smaller than 840 dp.
                    "itemNum": 5,
                }
            }
        },
        onInit: function () {
            this.addMediaListener();
        },
addMediaListener: function () {// Listener for screen changes.
            try {
                var mediaquery = require("@system.mediaquery");
                if (mediaquery) {
                    var media = mediaquery.matchMedia('screen and (orientation: landscape)');
                    var self = this;
                    function landscapeDetect(e) {
                        self.resize();
                    }
                    media.addListener(landscapeDetect);
                }
            } catch (error) {
            }
        },
        resize: function () {
            this.deviceInfo = Device.getDeviceInfoSync();
var viewStatus = "screen-small";// Default small screen width in portrait mode, whose range is (0-600) dp.
// When the screen is in landscape mode, screen width fails to be obtained for app versions earlier than 1048. The following methods apply only to version 1048 or later.
            if (_.isNumber(this.deviceInfo.windowLogicWidth) && (!this.landscape || this.deviceInfo.platformVersionCode && this.deviceInfo.platformVersionCode >= 1048)) {
                var viewWidth;
                viewWidth = (this.deviceInfo.screenWidth / this.deviceInfo.pixelRatio);//pixelRatio(1020+)  
                if (viewWidth < 600) {
                    viewStatus = 'screen-small';
                }
                if (viewWidth >= 600 && viewWidth < 840) {
                    viewStatus = 'screen-middle';
                }
                if (viewWidth >= 840) {
                    viewStatus = 'screen-big';
                }
            }
            this.setItemWidth(viewStatus);
        },
/** Calculate the column width based on grid specification requirements and the number of squares.*/
        setItemWidth(viewStatus) {
            var posterMargin = Math.ceil(this.dpConvert(this.gridConfig.spacingM, this.gridConfig.resolution, this.gridConfig.screenDensity));
            var wrapperPadding = Math.ceil(this.dpConvert(16, this.gridConfig.resolution, this.gridConfig.screenDensity));
            var itemNum = this.gridConfig[viewStatus].itemNum;
            var width = (this.deviceInfo.windowLogicWidth - (wrapperPadding * 2) - (itemNum - 1) * posterMargin) / itemNum;
this.gridConfig.itemWidth = Math.floor(width);// Set the column width according to the calculation result.
        }
```

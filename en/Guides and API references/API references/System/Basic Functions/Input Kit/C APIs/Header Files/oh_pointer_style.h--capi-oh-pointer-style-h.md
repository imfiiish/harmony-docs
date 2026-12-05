---
title: "oh_pointer_style.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-pointer-style-h
fileName: capi-oh-pointer-style-h
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:27"
---
# oh_pointer_style.h

#### Overview

Defines the mouse pointer styles.

**File to include**: <multimodalinput/oh_pointer_style.h>

**Library**: libohinput.so

**System capability**: SystemCapability.MultimodalInput.Input.Core

**Since**: 22

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Input_PointerStyle](#input_pointerstyle) | Input_PointerStyle | Pointer style. |

#### Enum Description

#### Input_PointerStyle

```
enum Input_PointerStyle
```

**Description**

Enumerates the pointer styles.

**Since**: 22

| Enum Item | Description | Legend |
| --- | --- | --- |
| DEFAULT = 0 | Default | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/oU8LwCCPRPqO6jTQdsBAFw/en-us_image_0000002828671837.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACD029E616DE14456E1453E1EB8D8DA3CB8ACF5FBA6D4C17C49779E4127D5C70) |
| EAST = 1 | East arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/uo1qJdpTTsigU8msWZrJkw/en-us_image_0000002800271950.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=6501AA9F70C14D71BEFD379FCEF2564321AFB50400934E21C0B8ABCA4EA437DF) |
| WEST = 2 | West arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/oXD2F7EfTzSJBnJM4Jz2Cw/en-us_image_0000002800112014.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FA4438816E08444EB14FC1145B9832B81FF5C72F5C6F63313B112532073C966) |
| SOUTH = 3 | South arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/VT91mBlJS6-Og07SXTmwVg/en-us_image_0000002828551903.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1872D10A481D727BED1573129C0E320AEBA06BA1C243127312A946D5BE951A8) |
| NORTH = 4 | North arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/W2BhnQQcQeaTibuzydUpjw/en-us_image_0000002828671839.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=88906563CF98B55977FA8D4AAD438578878B771ED4E327DD5D18181B53D3B143) |
| WEST_EAST = 5 | West-east arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/m9q_j5jQRceb3a9-wkC6UA/en-us_image_0000002800271952.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9EC33D3A84DBEE5765CE7355A1ADA0D624189BA55DE5142E7C4F2CB78935CB0) |
| NORTH_SOUTH = 6 | North-south arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/pfU5KCtfSnWNFmScanW52g/en-us_image_0000002800112016.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3915F88ECBE5DABBAE88E844EB9AF48FA97EEE775F93E9074319BA718A9AC8B) |
| NORTH_EAST = 7 | North-east arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/r0T04H-QQrGIOjWawOj0zA/en-us_image_0000002828551905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF15C17F8EE00BEBBE47E029C0C42485F3F468674628F3D8B87256426621C88D) |
| NORTH_WEST = 8 | North-west arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/w9XSl_WaRi-39efKM364jw/en-us_image_0000002828671841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3FF732917B1305393CA7989CD2B9063EEAEB49B953B6FD85ABEC3A48B373F3B) |
| SOUTH_EAST = 9 | South-east arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/bsWsIe-jTSucW0GlBWXChA/en-us_image_0000002800271954.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=594092A393EA0D5A4736786512C741754F924C19A7CC46719C43B8DF311E7899) |
| SOUTH_WEST = 10 | South-west arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/igbUVhp4Q8Ganu7Iha48GQ/en-us_image_0000002800112018.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=379289DB0ABBD60BB505E19900B04EDC96F4717B06BE23EF72BA2BA6FF09FBA5) |
| NORTH_EAST_SOUTH_WEST = 11 | North-east and south-west adjustment | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/2phRSaptSXqemTh-aiG3Bw/en-us_image_0000002828551907.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=50480EDCB5E77A5C50C03FEA824D3CAED24830A130C726834D88B718CBD4D090) |
| NORTH_WEST_SOUTH_EAST = 12 | North-west and south-east adjustment | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/vWdRAZKXS9y8EUe8ECSslg/en-us_image_0000002828671843.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=48AB5B1EAFE43F9E463A88E97A92254B2ACEEA2D2E7A731BF10839F0C6B73C8A) |
| CROSS = 13 | Cross (accurate selection) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/Ck85ZTtzTTqwsCDNxmTGNg/en-us_image_0000002800271956.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=158B2E41174C73DF92D5E7C58E7FABA17036F0F1D183E6A226AB24F7051059A8) |
| CURSOR_COPY = 14 | Copy. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/0juSoSuNTLCjmxYlQ3gCsw/en-us_image_0000002800112020.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A0747C0B99DB37974BD86D946F97E6F24629A2AF035D3B1D2DF80FA7D450E83) |
| CURSOR_FORBID = 15 | Forbid | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/0O5ernqkTAOf9SMnT7CqCg/en-us_image_0000002828551909.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=A632C4AC0D3D72051DCA8375FF3EAEB96D4CE2421D217B212FF290E2D1DC812D) |
| COLOR_SUCKER = 16 | Color picker | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/flHg-0eESN2JPbiECIAG9g/en-us_image_0000002828671845.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=432852F4471A68A1869E711B0057EAE8E4F88043237E0C85AC1A9E8B0B4E8BAD) |
| HAND_GRABBING = 17 | Grabbing hand | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/bgJjkUQuSbiK67QxT3hYUQ/en-us_image_0000002800271958.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0C310AD248464BD9CD394E946A3E415F3CF724673DC08EE9D16955B7ED03188) |
| HAND_OPEN = 18 | Opening hand | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/ZU-ypO6QTHSnr9xptxbtCA/en-us_image_0000002800112022.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=757222D6FC2CD9AD074120117BB38421D6D12E0B652808A35E23B4CC25225CE8) |
| HAND_POINTING = 19 | Hand-shaped pointer | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/LhKQxT8oRje2rC0JQ-z4Fw/en-us_image_0000002828551911.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=98FB448270BFE1FD6586F8CD5011463E46910A3FBC7FD475F95555F84C046CBE) |
| HELP = 20 | Help | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/HaGAIovdTFSICFY_Xe0clw/en-us_image_0000002828671847.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB36E57C73E2661EE18F58E846AA56888C33FE62A23DD6D2A6A52B821A4416DC) |
| MOVE = 21 | Move | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/EqhFDN2KTeWG3jjsXR5zow/en-us_image_0000002800271960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=B33D78F907B9CF5EFAA9EF804F126ED48DB46B0CE89195D0C8406B7B6FBA5BBE) |
| RESIZE_LEFT_RIGHT = 22 | Left and right resizing | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/V31Abp7fS7iLC3zDWbe6kQ/en-us_image_0000002800112024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=D874CED5148344ED6377A9DB9549105CA51A5B68E2561C3BC9FF839C7823DB5D) |
| RESIZE_UP_DOWN = 23 | Up and down resizing | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/4xCKi9e4Q7qXLBXebIhQJA/en-us_image_0000002828551913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3D1DEB3626F158BABE606A96763C35F56E444B3ED1AD96084B660C84EFC4209) |
| SCREENSHOT_CHOOSE = 24 | Screenshot crosshair | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/w60kwpwIRfSLmFyrNhBo6g/en-us_image_0000002828671849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=568C40286756D9F54648E53B4013E83064899C2E482E1334F9BD23577F306568) |
| SCREENSHOT_CURSOR = 25 | Screenshot | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/49-shkEBT26Q9YGoQgQaow/en-us_image_0000002800271962.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=75E65A8A36AE4251389F2D81D1C02184F48D0F39D0D4EC92D67DE87BFCD7BC37) |
| TEXT_CURSOR = 26 | Text selection | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/RfFJDJAnRwO0O_uRbF1_ig/en-us_image_0000002800112026.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=398FA40F639AA6EADB533EFC134DAF85658F2387AF0482DC3E0F233AF99ED6C9) |
| ZOOM_IN = 27 | Zoom in | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/3IoVU-N2QTq4mCsnY4g-DQ/en-us_image_0000002828551915.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=5001976AFEDCF305B46E9FC579ED05202FA7A3413B59EC2397E732CDDFE6B52F) |
| ZOOM_OUT = 28 | Zoom out | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/poOQEXCORlqqvs7tIqOXZg/en-us_image_0000002828671851.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=874E271A0D76E9D27A47E31E378DCD7134FC281C7E9DFBC2535098E905C13BB0) |
| MIDDLE_BTN_EAST = 29 | Scrolling east | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/CX_pxGFYSDughvwTIqfFKg/en-us_image_0000002800271964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=F30425FC47B9A3BB94D90288D41DBBE486F47C35CA1126B723A62490A8F0E561) |
| MIDDLE_BTN_WEST = 30 | Scrolling west | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/eYX_GMsETPezk86byj7i8Q/en-us_image_0000002800112028.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=97D38AF6C4ADC648557F0C2E842D309B8792A82A037C4C7E7CE9E4D731B5C429) |
| MIDDLE_BTN_SOUTH = 31 | Scrolling south | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/hD_qObhqRVmV8LbWX9mHBQ/en-us_image_0000002828551917.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8C5FEFA4D362E8D3C4EF82575BC2D65BCF431E559F29C42EE961B9772290CDB) |
| MIDDLE_BTN_NORTH = 32 | Scrolling north | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/3h7H5jFsQ_uCrrPQG4c9Uw/en-us_image_0000002828671853.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=92D04A66FEFA1DF7D6A672434C70307B81A39FEA0BE2D6E3147B0B18080A5CEF) |
| MIDDLE_BTN_NORTH_SOUTH = 33 | Scrolling north-south | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/nnRWUciSS9SbxJNlzB2ZEw/en-us_image_0000002800271966.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C59D5563618C653780E3D2184D4173E6CD212F6C4887EE28B2F412A5B78577E) |
| MIDDLE_BTN_NORTH_EAST = 34 | Scrolling north-east | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/n0u9dSNcQgKdMkCEwTUm5A/en-us_image_0000002800112030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1FDAA8D456E51A7DE8F397350FC6220AC9999E47AE419DDCAC53E7A698C78F6) |
| MIDDLE_BTN_NORTH_WEST = 35 | Scrolling north-west | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/iSoyR_c0RKW8z33lVo4JNw/en-us_image_0000002828551919.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=73E7B16B4C5573A13C5DAE965134594381704E430DEE1B4DB6540893E3166677) |
| MIDDLE_BTN_SOUTH_EAST = 36 | Scrolling south-east | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/TBZPbsFJQ662DiCZEr-iRA/en-us_image_0000002828671855.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2B67E670B54192D4BE63E4C2D0D215439895A7025E07D27747D428A1D0070AD) |
| MIDDLE_BTN_SOUTH_WEST = 37 | Scrolling south-west | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/0R7hrqTqSD-dKfAE6CtcOw/en-us_image_0000002800271968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D486F6D6BB34C7804A7E3B498FCDE70372E615E691DDAEDA4E69E6C16B1624D) |
| MIDDLE_BTN_NORTH_SOUTH_WEST_EAST = 38 | Moving as a cone in four directions | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/j9LN9d87R-KXWxM3S2-YFg/en-us_image_0000002800112032.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=11B7A620494A51B76C4FC8785500F3ECF5E574B61E888E228313B97E985BDC3E) |
| HORIZONTAL_TEXT_CURSOR = 39 | Horizontal text selection | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/Q5jsU5hLSxqhcomG6arrZQ/en-us_image_0000002828551921.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=914580181DE08524DCDEEE82C85D2B078D8A6518B8651A0C4D0C00D8CC13E3C3) |
| CURSOR_CROSS = 40 | Cross | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/qywYAicvQ6arxL7ydxnCgQ/en-us_image_0000002828671857.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F30F5FC3F5E93BF00F153D7DE609A8375A04046982CC3CC72C1CBBD439184C1) |
| CURSOR_CIRCLE = 41 | Circle | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/L4LgtchDR2WLXTeBbNIqVQ/en-us_image_0000002800271970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=A45A189248A207CBBFBB61CA16EEE83F8D0A0A724A289088B3A98DF1548DF942) |
| LOADING = 42 | Loading | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/Xbksikm6R_KiGJwYsyG5IQ/en-us_image_0000002800112034.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=7550706FBB917E035892594A7AD0AE72EAD9F6BB8CB0A718642EC30E21D1997A) |
| RUNNING = 43 | Running in the background | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/8HzuAW55QhmMdkvgg836XA/en-us_image_0000002828551923.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=366EE825703C55E6D05C58CCE81CB314DED0F8953B1D485B7C67FC95D37EDD1B) |
| MIDDLE_BTN_EAST_WEST = 44 | Scrolling east-west | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/W4V0XROUSl-Akli5q5EHqw/en-us_image_0000002828671859.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=45D00AAA8F6E6AEEC59F0DFF31E02C64019FA2FBC42DF5D482949E2543002816) |
| RUNNING_LEFT = 45 | Running in the background (extension 1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/nMVlLazjTX69b1Dsx6u1Cw/en-us_image_0000002800271972.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=28F00ABE835ADD0A290B7D822A2BABFC733AA9BE1016749D20BEA7ECA63FCF48) |
| RUNNING_RIGHT = 46 | Running in the background (extension 2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/Av-vSbEpQRazI3K9-hRRtg/en-us_image_0000002800112036.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=27347B4659082B15E332D94017CD6820CD0AA271619BD45DC93C1CD016571F50) |
| AECH_DEVELOPER_DEFINED_ICON = 47 | Custom circular pointer | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/wZT90__oTmKeAAqDJlZ87w/en-us_image_0000002828551925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=91A3327496D21130E02EA87E20E609C104E284A00709DF33E8C5152D47F8C1A3) |
| SCREENRECORDER_CURSOR = 48 | Screen recording | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/lP7wKqsXQBG7Yd5jG5_zog/en-us_image_0000002828671861.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=54BEE4D074D4E5F4001831954E705236C688CF555401061A8E406BBA70703AE9) |
| LASER_CURSOR = 49 | Floating This pointer can be used only when the stylus enters the air mouse mode and cannot be directly set. In air mouse mode, you can rotate the stylus in the air to control the movement of the virtual pointer on the screen and press the button on the stylus to turn pages up or down. This mode is used PPT presentation and air gesture control. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/EMCIO89qSLOYpJBaJaWGfQ/en-us_image_0000002800271974.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EF81E132E45C60294CFDB7B103B85D9345DFD242DA0C6FB94A7B3E5BA473370) |
| LASER_CURSOR_DOT = 50 | Click This pointer can be used only when the stylus enters the air mouse mode and cannot be directly set. In air mouse mode, you can rotate the stylus in the air to control the movement of the virtual pointer on the screen and press the button on the stylus to turn pages up or down. This mode is used PPT presentation and air gesture control. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/Z-F425dzRsCcoYZKYtlyJQ/en-us_image_0000002800112038.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=03DF73BFA7D347A77291949EA7DB91147357B75E76A436F7875077B206844F56) |
| LASER_CURSOR_DOT_RED = 51 | Laser pointer This pointer can be used only when the stylus enters the air mouse mode and cannot be directly set. In air mouse mode, you can rotate the stylus in the air to control the movement of the virtual pointer on the screen and press the button on the stylus to turn pages up or down. This mode is used PPT presentation and air gesture control. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/uDUG8NhXSFazz_3Y5DxSMw/en-us_image_0000002828551927.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=2055B3E41B7E2134D57EC1FB611E6C18B211C850F0D321C437D0ED1B33B32889) |
| DEVELOPER_DEFINED_ICON = -100 | Custom pointer. You can use the [OH_Input_SetCustomCursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setcustomcursor) to set a custom cursor, but not the [OH_Input_SetPointerStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setpointerstyle). | You can customize pointers as needed via API. |

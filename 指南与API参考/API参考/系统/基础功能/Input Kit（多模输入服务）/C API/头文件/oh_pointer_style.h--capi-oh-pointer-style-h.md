---
title: "oh_pointer_style.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-pointer-style-h
fileName: capi-oh-pointer-style-h
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Input Kit（多模输入服务） > C API > 头文件"
updated: "2026-11-30 07:26:20"
---
# oh_pointer_style.h

#### 概述

鼠标光标的样式。

**引用文件：** <multimodalinput/oh_pointer_style.h>

**库：** libohinput.so

**系统能力：** SystemCapability.MultimodalInput.Input.Core

**起始版本：** 22

**相关模块：** [input](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input)

#### 汇总

#### 枚举

| 名称 | typedef关键字 | 描述 |
| --- | --- | --- |
| [Input_PointerStyle](#input_pointerstyle) | Input_PointerStyle | 鼠标光标样式。 |

#### 枚举类型说明

#### Input_PointerStyle

```
enum Input_PointerStyle
```

**描述**

鼠标光标样式。

**起始版本：** 22

| 枚举项 | 描述 | 图示 |
| --- | --- | --- |
| DEFAULT = 0 | 应用未设置时显示的光标样式。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/3DmrOftWTPWfZ-qJvWznXQ/zh-cn_image_0000002826514483.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=950FDE64139DA799CC562ECDEFD1D775D10D8419D8ED82C00146591AB3B40086) |
| EAST = 1 | 向东箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/O4l-6FgTROmQcR-ubFpvtw/zh-cn_image_0000002798154486.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0C67CF33F6C418E35F59B756DD9DDE230C26019C63BFD8682287BD740DE473C) |
| WEST = 2 | 向西箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/iM5rhK8cS5O62dlyOfIZLQ/zh-cn_image_0000002797994554.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=9ECD4BAD393ADFC5CE7630E05131AED1EDCDB5C26942ED96338EBCDA3B232192) |
| SOUTH = 3 | 向南箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/S9I04KBXTpec9uTQcQPUcw/zh-cn_image_0000002826634423.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=9981BC6E5B0EA576661FEE44F5F4BB481519C7BB9390D519C72A349E5CE830BB) |
| NORTH = 4 | 向北箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/Q7TH_W6BR9SbXrkhdJOsSg/zh-cn_image_0000002826514485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECEED0C62A174D6401E4D20DE14C06AEA8A5DB62D2ADEBEF4999134EF7DCB12D) |
| WEST_EAST = 5 | 向西东箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/B6Ub_R_GS_qK9b6oOy2_5g/zh-cn_image_0000002798154488.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C2F5DE999A0B52EA7F6D6CDC5103BB7B074262D99A1DD087C521A737FA39C72) |
| NORTH_SOUTH = 6 | 向北南箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/9M5Bp9O6RheA19hfbc2ZXg/zh-cn_image_0000002797994556.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D98ECA026A2074FC8AC6FF9565EEF0CA3EA3C3ABD994F73D795482B5CB7D730) |
| NORTH_EAST = 7 | 向东北箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/JVxImJBbQeiZhFQ9Plgv4Q/zh-cn_image_0000002826634425.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=49E154AE7C1907E34C3B59FDA5E629A64FD41CB16F63904A3A0944DB6D52BB8B) |
| NORTH_WEST = 8 | 向西北箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/Crxl2ToISQa8NuHZgQTv3A/zh-cn_image_0000002826514487.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=33D36B006F085083E738A2BB34E286645D13AFF26E5A57BE27C2DC0838979C3E) |
| SOUTH_EAST = 9 | 向东南箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/k8tyPTekSeehYhYGLn4SfQ/zh-cn_image_0000002798154490.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=E00EEF8F69076B5D02A56BEB493FE8277F7C068E05F408901F45B588782D4098) |
| SOUTH_WEST = 10 | 向西南箭头 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/fRMoa0NyRoqcm3ilM6TN3g/zh-cn_image_0000002797994558.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=39EAA6895E5D4C3575E7711C66424684ADB46250B3A644B3B5298DC192C4C3B9) |
| NORTH_EAST_SOUTH_WEST = 11 | 东北西南调整 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/hLUhAE0RQnesq_CFRyO8aw/zh-cn_image_0000002826634427.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B6DD2B4860975DE6574A1C1AEFB91962A9BF1603DB44EB1530FE6AD37328F80) |
| NORTH_WEST_SOUTH_EAST = 12 | 西北东南调整 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/_aT0Hw44SpuAf4z8tpE47A/zh-cn_image_0000002826514489.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BC056E07B52EF40E94E72011C9C9E235E22C2081E7B9209B1F2DC9ABB259F36) |
| CROSS = 13 | 准确选择 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/Uso30bniQyCF1bzIN_4MDw/zh-cn_image_0000002798154492.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EBE31858F180ED07A45E975C4021964D46BB4E6087F96AF79A8FF80C7141608) |
| CURSOR_COPY = 14 | 复制 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/nOkOfbQyQPSakVXTRDUE6A/zh-cn_image_0000002797994560.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=B941367D840E4B232688CF8CF48E2E00838376CF2DFAC689B71A931D388A241B) |
| CURSOR_FORBID = 15 | 不可用 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/JOaXs9JGSmu2r5tY--M8Ew/zh-cn_image_0000002826634429.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C4477926E70E1D6BE431D504654A517FB0E6F2EEF72090F95326DEBEC32E4ED) |
| COLOR_SUCKER = 16 | 取色器 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/QnmxAV3zSGmdkvQCylUZNw/zh-cn_image_0000002826514491.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=E815AB89D904945576D877D4C1C12998A4903AE3B6BF21A96E13A13D98652E9A) |
| HAND_GRABBING = 17 | 并拢的手 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/vjSUQVmTRcO2yBsRSOVt3Q/zh-cn_image_0000002798154494.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=24C4D140D030D1C7029A3AC5C89639A6DC66E6CFF59EB3202C598E8A40DFBD15) |
| HAND_OPEN = 18 | 张开的手 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/v1WTya_3SAOYsZIBpfSaeA/zh-cn_image_0000002797994562.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B18498592DE5FFB0BC03EB6C69DF9B549F892F029F5C8A056E106A882B8F5A5) |
| HAND_POINTING = 19 | 手形指针 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/5dyGn3O5Tvqx7Yy7LB1jLQ/zh-cn_image_0000002826634431.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB2AE74A15076B6A2AC7D8B807AF72A01ABE68D17036623C38A2FA979A347BC2) |
| HELP = 20 | 帮助选择 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/KuDWmyK_Qxa4iacxpqQJ0A/zh-cn_image_0000002826514493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C4DAF2632ED5B45644D6688A74830FD40BF1F5B3A02284FD7DC779159566D2C) |
| MOVE = 21 | 移动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/oawgVOOUR2i20Ht7oPb5WA/zh-cn_image_0000002798154496.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=04D711C322C266E9D709C63776BB0D6C3A6AB1274D1C0F5FF145F0A1B06D81A4) |
| RESIZE_LEFT_RIGHT = 22 | 内部左右调整 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/ldVC3I9LTtSx_igL66f36g/zh-cn_image_0000002797994564.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=270CE9585588B9F9D7A4C6686E098B539BAEAFA6327693441AB5EF2D09A4D112) |
| RESIZE_UP_DOWN = 23 | 内部上下调整 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/P6PPxCmrSya06YmyUkryCg/zh-cn_image_0000002826634433.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=D459561009DC88CA462CF279AD96E8A63E263669B048E4E18ED65A03B2C9A217) |
| SCREENSHOT_CHOOSE = 24 | 截图十字准星 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/b-3SLJ4_TuGCV9ZxsxSqzg/zh-cn_image_0000002826514495.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D6A102A135810EB049A462E6299195F58A1D1341936113B524104EDE60737E6) |
| SCREENSHOT_CURSOR = 25 | 截图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/BDxU1mOVS4mPNQn9jLjb3Q/zh-cn_image_0000002798154498.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=224EBFAE0FAB5633351DE32799036997859FC615DBB176E0DC430DF84A0D3AAD) |
| TEXT_CURSOR = 26 | 文本选择 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/IMIHfW39RSujVzNNxMivww/zh-cn_image_0000002797994566.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=9427F97C2284D85E5922ECC53CF5EF9B22AEAA2FEB91C83999F7E5BE5C550883) |
| ZOOM_IN = 27 | 放大 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/455z6HQCQbOinfn7hN_WZw/zh-cn_image_0000002826634435.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DD27105507F15E20B784EBE29FDE3CFE7624D64D8DA19DCF5BD8128228C3986) |
| ZOOM_OUT = 28 | 缩小 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/ZVOFyvfXQ6modyuxAqQtHw/zh-cn_image_0000002826514497.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BBB418B7BE1CF44F1AF92459BF4F6B360D3AADBD0D8C8BB38C755BEDD684761) |
| MIDDLE_BTN_EAST = 29 | 向东滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/06sBefMRQjiahUCw9qXJ0Q/zh-cn_image_0000002798154500.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BE960E321A2EAFC82A40674FC9AC3EC091AED011F592B7744A9E813E09891B4) |
| MIDDLE_BTN_WEST = 30 | 向西滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/Tuc7lcIaQLefDA_9WEWTDw/zh-cn_image_0000002797994570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=42C173FE468C18E55065B5846E3914587324F6A79013A97E3BEB636BC66A4150) |
| MIDDLE_BTN_SOUTH = 31 | 向南滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/tKy-v3aFQnmdJcpU_S5bgA/zh-cn_image_0000002826634437.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=C55CB09C9404EADF169F519D628F8B7C5A64234B85260CD9C76A177C0D338E42) |
| MIDDLE_BTN_NORTH = 32 | 向北滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/Pcb6QHUIRnWhQSwdJsNq6g/zh-cn_image_0000002826514499.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=1083A838AFDEA51538EED41F6F006D68F8177FF3CB83D4CB84192E1B4036F48C) |
| MIDDLE_BTN_NORTH_SOUTH = 33 | 向南北滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/Pqc9PnVZTVWQw4XbNhVWMg/zh-cn_image_0000002798154502.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=74111DBA9897C6AB0060B3BABCCA4BCBB9C65D890F339ACD4FAF21C552EB343E) |
| MIDDLE_BTN_NORTH_EAST = 34 | 向东北滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/Yyt798J0Tdumzu8gleeIuQ/zh-cn_image_0000002797994572.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=D89C24721153AFED5552FE4FC27AA65A50169B0005EC9D8B2522EB6C9B827901) |
| MIDDLE_BTN_NORTH_WEST = 35 | 向西北滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/xQtxwnWpTJCbOPBW9RkDmg/zh-cn_image_0000002826634439.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=F35E9DCB40FB15600929CD9566B51E211A7EBCC51257F3B23D8E4C9CEDFF633C) |
| MIDDLE_BTN_SOUTH_EAST = 36 | 向东南滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/957XJDE9SPS4qBnToAo4Jg/zh-cn_image_0000002826514501.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=E47C99DEA291D71FA9414BF31275FBF688F75B743965FDADAA1365155ED64CE0) |
| MIDDLE_BTN_SOUTH_WEST = 37 | 向西南滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/M1zSVkvpRhSRvfahUSzZCQ/zh-cn_image_0000002798154504.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=D08DD15FEE6F7DAB5FB737850D3073AEE98A8607AF440B2DDB748DF847103D7D) |
| MIDDLE_BTN_NORTH_SOUTH_WEST_EAST = 38 | 四向锥形移动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/6k7TcofVTOuVnDvRNJmsGA/zh-cn_image_0000002797994574.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E61206171917FD5307BB4FAD7B450F2454CF5161529B61AB26E82DB1E1D3386) |
| HORIZONTAL_TEXT_CURSOR = 39 | 水平文本选择 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/H1kTprquQeS6QS_Qnwu-ig/zh-cn_image_0000002826634441.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EEFED01710B92F49A5C2F58C2564DD6E33E3050EDE25DA41E36C4E685B32381) |
| CURSOR_CROSS = 40 | 十字光标 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/WSjllos9Qu2z8X9CpuhwIQ/zh-cn_image_0000002826514503.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A03DB98CC6564EA927C4407AB866FF8581F7392C4AEDCCA94423EC4982D3435) |
| CURSOR_CIRCLE = 41 | 圆形光标 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/2-7ga5OPR4aqPBJGy_knsA/zh-cn_image_0000002798154508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=404E806F8E2DF07576FCA09F9A0FE99601F7417964CDD17F7583D7EFD718C033) |
| LOADING = 42 | 正在载入动画光标 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/vxf9vlX5RB-jBbZQLCQrpA/zh-cn_image_0000002797994576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E2F01FDBDAA1F91BAD8F46830F86F74789FC5DF2C3DCDD0E73FE770D55D6400) |
| RUNNING = 43 | 后台运行中动画光标 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/2dOkGWQ3Sqqkj2Ldm8Z5QA/zh-cn_image_0000002826634443.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=13D70A697296DB4A6A2DC3DD3098EA019E801F565AB21D31E413B9C6E4589B0A) |
| MIDDLE_BTN_EAST_WEST = 44 | 向东西滚动 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/ficg0ezWTTeCntLuihehXg/zh-cn_image_0000002826514505.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EB4F133C06A7194272BFDB3F12F3095B5B8D60C68076B6995D1C50AC6584253) |
| RUNNING_LEFT = 45 | 后台运行中动画光标（拓展1） | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/5t2EmU8RSBKw3s-ae8NOog/zh-cn_image_0000002798154510.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=5403AB40C6284C3ADF1A856E819F7ED14B51D534ACBE24F0EECB1A0C64E590C5) |
| RUNNING_RIGHT = 46 | 后台运行中动画光标（拓展2） | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/B4Ec14vMQ4iBdFeuKRG1Nw/zh-cn_image_0000002797994578.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=625A659ABC9BF1FD8FEA90EA34D9756CB102C1A8AFF29EA262FC6F856C188C6B) |
| AECH_DEVELOPER_DEFINED_ICON = 47 | 圆形自定义光标 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/WWC0rYUkS7-B9O-jBpzHHw/zh-cn_image_0000002826634445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=81E177F471DBF6104AA6BC54F10EA393C2F2BDC981E1E0627AD225FC3C90B95E) |
| SCREENRECORDER_CURSOR = 48 | 录屏光标 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/7o1O5-inTkyC0tV5Az0iog/zh-cn_image_0000002826514507.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF138D38D59E81122F039E3C092321DB581D4C6D22514740B2FDF90E7EFB454B) |
| LASER_CURSOR = 49 | 悬浮光标。手写笔进入空鼠模式时使用该光标，无法直接设置。 空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/gxcSjZeGQNGBFwdsEEZuQg/zh-cn_image_0000002798154512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=E198C8F3057AD1687FE45004221E0A8B64D1FD1359375D5196CDE2CCAC28C455) |
| LASER_CURSOR_DOT = 50 | 点击光标。手写笔进入空鼠模式时使用该光标，无法直接设置。 空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/9wldpyisSnCBzFoVOoR3vw/zh-cn_image_0000002797994580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=66CBD5894EDBDF1724192BC529A38D42BE923FF001B8B033808657ABAC22FE23) |
| LASER_CURSOR_DOT_RED = 51 | 激光笔光标。手写笔进入空鼠模式时使用该光标，无法直接设置。 空鼠模式支持通过手写笔在空中转动来控制屏幕上虚拟光标的移动，并借助笔身按键实现上下翻页功能，用于演示PPT、隔空操作等场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/6mUIvixrSrm4aB5gY6c5Bg/zh-cn_image_0000002826634447.png?HW-CC-KV=V1&HW-CC-Date=20261205T121255Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB6220E40CA7034EAB5243EF20872B51D34E5E90B21C93E1F111A7F37082D31F) |
| DEVELOPER_DEFINED_ICON = -100 | 自定义光标，开发者可使用[OH_Input_SetCustomCursor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setcustomcursor)设置自定义光标，不支持使用[OH_Input_SetPointerStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_setpointerstyle)直接设置。 | 自定义光标样式，通过接口设置。 |

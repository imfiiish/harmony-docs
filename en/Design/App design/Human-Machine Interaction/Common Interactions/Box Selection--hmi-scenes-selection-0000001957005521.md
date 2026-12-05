---
title: "Box Selection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-scenes-selection-0000001957005521
fileName: hmi-scenes-selection-0000001957005521
lang: en
section: "Design > App design > Human-Machine Interaction > Common Interactions"
updated: "2025-10-31 08:48:53"
---
# Box Selection

Box selection refers to the process of using a pointer to drag a selection box, so that the text or files that are enclosed by the box are selected. After the objects are selected, users can use the keyboard and mouse to perform operations such as drag and drop, pop-up menu, and selection addition and subtraction. The selected object may be a single component, or may be components of the same type or different types.

Box-selection components are classified into content components and text components. Content components are mainly container components such as lists and grids. Text components include single-line text, multi-line text, search box, and rich text.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164853.95464626191867396991724522982093:50001231000000:2800:447699C4EE892C7079C7663712D5C69500F55026B015F4388A4F4DC1E7E181C8.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164853.98713194036570245529655313225346:50001231000000:2800:073ACB9DEC5BD98DB2379A4DDE1CA322D1675BC1AEB52DF42A82422A1B2215DC.png) |
| Content component | Text component |

#### Initiating Box Selection

Press and move to initiate selection. After users lift the hand, the selection is complete. Drag and drop can be initiated in multiple input modes. The interaction between the mouse and touchpad is a refined operation, which is applicable to content and text components.

Mouse

Press the button and move the mouse to initiate selection. After users lift the hand off the mouse, the selection ends. When users select a content object, a selection box is displayed. When users select a text object, no selection box is displayed.

Content Object Selection

A content object can be selected from a blank area. That is, the initial position for initiating selection is not on the object. Objects with large hot zones can be selected by area. For example, if the list is long, the blank area on the right is the hot zone, and the icon and title areas are the drag hot zones.

Text Object Selection

When the cursor hovers over a text object that can be selected, the pointer changes to the I-shaped pointer style. If no selection box is displayed after a text object is selected, the text is selected.

#### Selection Addition and Subtraction

In keyboard and mouse operations, **Ctrl** and **Shift** are usually used to implement selection addition and subtraction, which can be implemented by a collaborative operation of a touchscreen or touchpad and keyboard.

#### Discontinuous Selection Addition and Subtraction

Discontinuous selection addition and subtraction means that discontinuous selection of objects may be implemented through a combination operation.

For content objects

Press and hold **Ctrl** and click-left or click-left to select for discontinuous addition and subtraction.

For text objects

Press and hold **Ctrl** and click-left to select for discontinuous addition and subtraction.

#### Successive Selection Addition and Subtraction

For content objects

Press and hold **Shift** and click-left or click-left to select for successive selection addition and subtraction.

For text objects

- After a text is selected, press and hold Shift, and click or scroll to other positions in the text for successive selection addition and subtraction.
- Click: Click outside the text. The text between the selected text and the click operation position is added. Click inside the text. The text between the endpoint of the selected text near the click operation position and the click operation position is subtracted.
- Swipe: Drag the pointer with the left button to swipe on the text. When the pointer is swiped outside the text, the selection is dynamically added based on the swiping position. When the pointer is swiped inside the text, the selection is dynamically reduced based on the swiping position.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164853.37763200125717480701901247653013:50001231000000:2800:EFFAD20E528EC481786AA4560941572160902615D6DEEB559ED1919E171BB325.png) Selection addition | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164853.74883137446166814057740599774398:50001231000000:2800:7598FC805CE7D54BBE434DC9245603EA3BFED256FADF51660C39EA7C24D56C45.png) Addition completed |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164853.43676798705609204519740934000337:50001231000000:2800:9A99B0ADC760DB48920D4E66D9131B3C5B797DDDE3B5887414411389A6068018.png) Selection subtraction | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164853.35862764779005909376462956379738:50001231000000:2800:9FC8188A2DE97397FE2DC2446A1F7C181D2C0037BC8BEB5F3C44AB1DF8DAF2B9.png) Subtraction completed |

#### Focus Selection Addition and Subtraction

After the content is selected, press and hold **Shift** and an arrow key on the keyboard to add from the last item in the corresponding direction of the list.

#### Visual Rules

#### Box-Selecting the Background Color Using a Mouse

Fill color of the check box:

Reference ohos_id_color_component_normal (#000000) and overlay ohos_id_alpha_normal_bg.

Stroke color of the check box:

Reference ohos_id_color_foreground_contrary and overlay ohos_id_alpha_highlight_bg.

Stroke width of the check box: 1 vp

Background color of the selected text:

Reference ohos_id_color_text_highlight_bg (#0A59F7)

and overlay ohos_id_alpha_highlight_bg.

#### Position of the Box-Selected Back Board

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164853.34910069626857119061068191327234:50001231000000:2800:72CF3CE4D4588FAE897794887A0513D16466F6AAAC1D2112D1496D7F251F734B.png)

Leave 1 vp for each of the upper and left edges of the cursor.

Leave 1 vp for each of the lower and left edges of the cursor.

Leave 1 vp for each of the upper and right edges of the cursor.

Leave 1 vp for each of the lower and right edges of the cursor.

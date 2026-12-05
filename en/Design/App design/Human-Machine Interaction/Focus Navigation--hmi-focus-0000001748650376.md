---
title: "Focus Navigation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-focus-0000001748650376
fileName: hmi-focus-0000001748650376
lang: en
section: "Design > App design > Human-Machine Interaction"
updated: "2026-01-27 09:42:53"
---
# Focus Navigation

When a user indirectly interacts with an application by using input devices such as a keyboard, a television remote control, or a vehicle-mounted joystick/knob, focus-based navigation and interaction are important input means. This section describes the general design principles and specifications based on focus interaction. For details about the focus interaction methods for each input mode and component, see the corresponding sections. For details about how to develop, see [Focus Event](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V5/arkts-common-events-focus-event-V5#focus-traversal-guidelines).

#### Built-in Support and Multi-Device Consistency

When a user indirectly interacts with an application program by using the following non-pointing input devices, focus-based navigation and interaction are important input means. The focus interaction of each device must be unified, so that the user can quickly learn and understand when switching a device.

| Operation Category | **Operation Description** | **Standard Keyboard (Tablet/PC)** | **Remote Control (TV)** | **Knob (Vehicle)** | **Watch Crown (Smart Watch)** | **Arrow Key/Joystick/Handle** |
| --- | --- | --- | --- | --- | --- | --- |
| **Activation** | **Activate the focus state.** | Tab | Activated by default | Activated by default | Activated by default | Activated by default |
| **Movement** | **Move to the next focus/next region.** | Tab | Arrow key/Touchpad swiping | Clockwise rotation | Clockwise rotation | Arrow key/Joystick/Handle movement |
| **Move to the previous focus/previous region.** | Shift + Tab | Arrow key/Touchpad swiping | Counterclockwise rotation | Counterclockwise rotation | Arrow keys/Joystick/Handle movement in the opposite direction |  |
| **Move the relative focus position.** | Arrow keys (not connected at the beginning and end except in special marked cases) | Arrow key/Touchpad swiping | N/A | N/A | Arrow key/Joystick/Handle movement |  |
| **Move to the first focus in the region.** | Home | N/A | N/A | N/A | N/A |  |
| **Move to the last focus in the region.** | End | N/A | N/A | N/A | N/A |  |
| **Interaction** | **Activate the current focus.** | Space | Confirm key | Confirm key | Touchscreen/Crown | Confirm key |
| **Enter the current focus.** | Enter | Confirm key | Confirm key | Touchscreen/Crown | Confirm key |  |
| **Cancel the current operation.** | Esc | Back button | Back button | Right-swipe from the left edge | Back button |  |
| **Open the context menu of the current item.** | Shift + F10 | Menu key | N/A | N/A | N/A |  |

**Connect to a standard keyboard and press Tab to activate the focus frame.**

When a standard keyboard is used on a tablet or PC, pressing the Tab key activates the focus frame while pressing arrow keys does not.

The selected state and the focused state are two distinct states. They can coexist without conflict in both single-selection and multi-selection scenarios.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174252.23675422894946812466172683966475:50001231000000:2800:3F8E83CC003A156074F5A7CA35E5E8CE0D4691C309951C652A0EBBA74CDAA534.png)

Coexistence of the selected state and the focused state in the single-selection scenarios

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.17153622073027528285783949467574:50001231000000:2800:DDC9FCA2591302FC361772A2544374F1285E1E432045F5BF295BCF3EE1062C50.png)

Coexistence of the selected state and the focused state in the multi-selection scenarios

#### Providing Default Initial Focus Position

The initial focus position needs to be clear and highlighted so that users can effectively identify the position and the focus moving operation can be successfully started.

The default focus position is determined by the screen hierarchy and content. The basic rules for determining the default position are as follows:

1. Screens at the top hierarchical level are preferred.
2. Content is preferred. The default focus position is determined by combining the top-down and left-right Z-shaped rules. The first focus can be customized. If the first focus is not defined, the default rule is used. The first position in the upper-left corner of a page is the default first focus.
3. Do not display the default focus in the area where the loading is not complete.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.98089147717601812643936384468446:50001231000000:2800:1E3DAB44B6108045AD86E47DFB52B8555577C3E3E3F0567D0403B7D38C2F358E.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.00630439570780114456589296687600:50001231000000:2800:70BF7EF7D318A5161EA486DA67A3C920537F61284273B90157955AD459E02DA5.png) |
| Level first | Content first |

#### Traversing All Focusable Elements

1. To complete all interaction tasks, the focus must be able to traverse all UI elements that can obtain the focus to ensure the integrity of the function.
2. The principle of the overall absolute focus sequence is as follows: Traverse UI elements in the Z-shaped sequence from top to bottom and from left to right.
3. If the focus sequence is not customized on the page, the Z-shaped sequence is used for traversal by default.
4. The focus cannot be obtained across page levels.
5. Ensure that the UI can be moved to all focused elements by using arrow keys. When the focus is moved by using the arrow keys, the system preferentially responds to the event where the element uses the arrow keys for interaction. If the element uses the arrow keys for shortcut operations, the arrow keys cannot be used for focus movement.

#### Traversable by Default

By default, the focus is able to traverse all UI elements that can obtain the focus to ensure the integrity of the function.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.69047813853472910252844326531937:50001231000000:2800:35AF3825488E430C837BCC8B6221F3AB38D35D2158A69171A907C29CAF6F1129.png)

#### Absolute Focus Moving Sequence

1. The application enables customization of the focus moving sequence. All focusable elements enter the focused state in accordance with the sequence displayed on the screen or a specified sequence.
2. When designing an app, you can reorganize the focus sequence based on rules such as function partitioning and visual presentation.
3. The user can move the focus only according to the specified focus sequence.
4. Two operation sequences are provided: ascending order and descending order. When using a keyboard, press Tab to move to the next focus, and press Shift and Tab to move to the previous focus. When using a vehicle-mounted knob, rotate the knob rightward to move to the next focus and leftward to move to the previous focus.
5. Generally, the first and last focuses are connected.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.33066325833741913397534826079529:50001231000000:2800:978ED569B5AFEA6392BFA32E8DE922BF558945EC350AD5F6F9051BBA18C83801.png)

#### Relative Focus Moving Sequence

1. Input using the arrow keys, which include up, down, left, and right.
2. Starting from the direction of the current key, the available focus is searched for line by line based on the current focus, and the target focus closest to the current focus is selected based on the distance.
3. If there are multiple focuses, the system filters the focuses from top to bottom and from left to right. The reverse order is from bottom to top and from right to left.
4. Focus in the cross direction takes priority. Focus in the vertical direction takes priority over that in the oblique direction.
5. In reverse focus moving mode, when a component in the selected state is encountered, the focus returns to the last component in the selected state in the normal sequence. If no component is selected, follow the proximity principle.

**Forward order**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.04242471707845765513621432873265:50001231000000:2800:8CDDF407814FF2C8EFE5580C9BA3D12AC7147D57E180C94E4C5C59C3190BEE65.png)

In Figure 1, press the right arrow key at location A, and search for an available focus B in the next row in that direction. If there are no other focusable elements, the focus proceeds to B. In Figure 2, press the right arrow key at location A, and search for an available focus B in the next row. Press the down arrow key at location A to search for available focuses B and C below, and the focus proceeds to B following the left-to-right principle.

**Reverse order**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.38052639509135839599732361887600:50001231000000:2800:B934C045DD5B000A2B2FED6D46AAA3B8751E31B99EDD7768513F13083724A9D0.png)

Press in position 9 to search for available focus points (4, 5, 2, or 6) in the next row of the direction. If the vertical priority and right-to-left principle (2 > 6 > 5 > 4) are used, position 2 is focused.

#### Region-based Focusing for Improving Focus Navigation Efficiency

On the UI that consists of multiple components and can be clearly divided into several regions, you can reduce the number of focus groups to improve the focus efficiency. Generally, the first item in a region is the default focus of the region. You can press **Tab** to quickly jump between the first items of regions.

In this way, the focus moving sequence is more logical, partitions are organized based on functions, and the logical sequence is matched with the visual partition, so that the user can learn more easily.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.20478797368769885076951984238386:50001231000000:2800:1E253C231AF59FFAF17B68161628EE96A426135EDF2CE785499520DD30BB5D36.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.54139674171164953678803050215334:50001231000000:2800:DEA51AB555107DC8560C5D40BA08ECED8AD7EDDD059B077A65B69A232D327C7E.png) |
| Pressing **Tab** to quickly move between focus groups | Pressing **Tab** to traverse all elements when no focus group is configured |

**Combination of absolute order and relative order**

1. The focus groups are traversed only at the same level. Pressing Tab will traverse different focus groups, which helps users quickly focus.
2. If a focus group is configured for only part of the content, press Tab to traverse the elements that are not configured with a focus group in the default sequence.
3. If there is no special definition, the focus is moved in the sequence of the internal regions of the component when users press Tab, and then the focus is moved in the sequence of the components.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174253.33569857273899925710870686645347:50001231000000:2800:B74831511A1F49C73A383D23641229D965E1BFFDB640CD428BBAF29B09F41B64.png)

#### Default Focus Display/Trigger Disappearance/Location Memory

1. When the device is connected to an input device such as a joystick or knob, the focus is displayed by default and does not disappear.
2. When other interaction modes, such as the touch control and mouse, are triggered, the focus interaction should end and the focus disappears.
3. When the focus interaction is triggered again, the system or program should remember the position of the last focus operation.

#### Interactive to Get Focus

If a component element can receive user input and trigger screen status change, such as jumping, moving, and switching, the component is interactive and focusable. By default, the element bound to the tap event can obtain the focus. The space or enter response event is a tap event by default.

For the display content, if no interaction event is bound, the content cannot be focused. No additional function can be added because the focus state is added to the component.

#### Interactive Components

**Navigation components**

| Component | Focusable or Not |
| --- | --- |
| **Side navigation bar** | Yes |
| **Side tab** | Yes |
| **Bottom tab** | Yes |
| **Subtab** | Yes |
| **Title bar** | Yes |
| **Navigation point** | Yes |
| **Step navigator** | Yes |
| **Breadcrumb** | Yes |

**Display components**

| Component | Focusable or Not |
| --- | --- |
| **Help tip** | Focusable in some scenarios |
| **Badge** | No |
| **Data visualization** | No |
| **Range chart** | No |
| **Text** | No |
| **Text clock** | No |
| **Separator** | No |
| **Subheading** | Focusable in some scenarios |
| **Progress bar** | Focusable in some scenarios |
| **Instant tips** | No |
| **QR code** | Focusable in some scenarios |
| **Blank** | No |

**Operation-related components**

| Component | Focusable or Not |
| --- | --- |
| **Button** | Yes |
| **Index bar** | Yes |
| **Menu** | Yes |
| **Text selection** | Yes |
| **Drop-down button** | Yes |
| **State button** | Yes |
| **Operation block** | Yes |
| **Scrollbar** | Yes |
| **Toolbar** | Yes |
| **Pull-to-refresh** | No |
| **Number addition and subtraction** | Yes |

**Media components**

| Component | Focusable or Not |
| --- | --- |
| **Image** | Focusable in some scenarios |
| **Slide** | Yes |
| **Video** | Yes |

**Selection-related components**

| Component | Focusable or Not |
| --- | --- |
| **Checkbox** | Yes |
| **Switch** | Yes |
| **Option button** | Yes |
| **Check box** | Yes |
| **Rating bar** | Yes |
| **Slider** | Yes |
| **Selector** | Yes |
| **Color picker** | Yes |
| **Checkbox text** | Yes |

**Container components**

| Component | Focusable or Not |
| --- | --- |
| **Popup dialog** | Yes |
| **Slidable panel** | Yes |
| **Widget** | Yes |
| **List** | Yes |
| **Grid** | Yes |
| **Table view** | Yes |
| **Tree view** | Yes |
| **Column layout** | No |
| **Row Layout** | No |

**Input components**

| Component | Focusable or Not |
| --- | --- |
| **Text field** | Yes |
| **Pattern lock** | Yes |
| **Search bar** | Yes |

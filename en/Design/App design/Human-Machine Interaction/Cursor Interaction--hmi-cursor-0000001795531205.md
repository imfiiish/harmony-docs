---
title: "Cursor Interaction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-cursor-0000001795531205
fileName: hmi-cursor-0000001795531205
lang: en
section: "Design > App design > Human-Machine Interaction"
updated: "2025-10-31 08:48:45"
---
# Cursor Interaction

When a user indirectly interacts with an application using a pointing device (such as a mouse, a touchpad, or an AR/VR handle), an object to which the cursor points and the cursor itself must be visually appropriate to deliver the interactivity of the object. In addition, the cursor supports refined operations and hovering state, which improves application productivity, simplifies interactive tasks, and optimizes information display. The specifications in this section are applicable to scenarios where the mouse and touchpad are used to operate the plane cursor. The basic design principles can be extended to spatial interaction scenarios such as AR/VR handles.

#### Design Principles

Cursor interaction differs from touch interaction in refined operations and hover operations. You can consider how to use this feature to work with a specific cursor form to simplify interaction tasks and improve productivity.

**Placing the cursor in the top layer of all elements on the page**

A cursor can be used to interact with the components in scrolling, swiping, or hover mode. The cursor's hover over the screen always responds to the currently active interface. Inactive interfaces generally do not need to respond to the cursor's hover actions when the mouse pointer passes over interface elements. When the cursor is hovered over a specific UI object or area, the standard cursor style set defined by the system can be used to express the interaction status.

**Consistent experience**

To ensure the consistency of global interaction experience, the cursor style set defined by the system should be preferentially used. Consistent experience needs to be provided in different operation manners. A user usually performs operations by using a pointer and a keyboard at the same time. Results of moving an object by using the pointer when the keyboard is pressed and held and results of moving an object by using a finger when the keyboard is pressed and held should be consistent.

**Preferentially using the system pointer shape**

The system pointer effect is preferred for solutions similar to system functions. The pointer shape is customized only when a new pointer style is required. The shape of the pointer represents the operations that can be performed by the user in the current environment. For a customized cursor style, the operations that can be performed by the user in the current interface state and the required precision should be as concise and intuitive as possible, and the style should not visually distract the user too much.

**Automatic hiding and display**

For a terminal device mainly based on touch interaction, if the cursor does not move within a period of time or the user uses touch interaction, the cursor is automatically hidden to ensure clean and tidy interfaces.

#### Pointer Styles

When the cursor is used for refined interaction, proper feedback can be provided to the user by using a pointer style, and auxiliary information that the user cares about can be further provided by using a pointer in different scenarios. The system provides pointer styles for selection, movement, adjustment, dragging, system status, and some common scenarios.

#### Pointers for Selection

| Name | Pointer Legend | Application Scenario |
| --- | --- | --- |
| **Arrow** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.68894633073788983782275122824041:50001231000000:2800:4BA5E7081F054C88D7EC33EC11AE92208D4511AADA51BE9FCF7083D79E038399.png) | Pointing to and selecting an item, and moving the scroll bar. |
| **I-shaped cursor** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.00448858398898274217595916507487:50001231000000:2800:126C1E1B4D6B4C19B17F5097816C060A254A45EC2F270C8FA88E67FD54548AFC.png) | When the cursor is moved to a text box component, the pointer automatically changes from an arrow to an I-shaped cursor. |
| **Hand-shaped pointer** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.55145000239757957436929439659305:50001231000000:2800:751DAE53B2D50DA17A243B7115AFF4419D0107B4B472F6A90AC6EAD735032785.png) | When the cursor is moved to a clickable link or object, the hand-shaped pointer is displayed. |
| **Crosshair** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.44773947333327200094268430309253:50001231000000:2800:8D6EC4B2F696739DD0D8F6EA0F375ACD03B2A964D5C115A8205EF5D1C256F96C.png) | When a user selects a rectangular area in an image, the cursor is displayed. |

#### Pointers for Movement

| Name | Pointer Legend | Application Scenario |
| --- | --- | --- |
| **Opening hand** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.07988700330867387964384670510710:50001231000000:2800:6D01E4A03AF9BB41CEE85497FCB526563E10A0A20ACFABAC86A7DCDBEF3AD4AF.png) | This pointer appears when a user hovers the mouse over an object that can be dragged on the screen. |
| **Grabbing hand** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.89974073755289876755763189257799:50001231000000:2800:21C92CF4E87DC6506FA2850CB82A5FB9A75307A324EB73999DC65FA42E6BCC37.png) | This pointer is usually displayed when a user drags an object on the screen. It indicates that the user can drag the object in the view to adjust its position. For example, a user can drag the map around on a map. |
| **Cross** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.08143111554764034179456807663266:50001231000000:2800:DCE2D8BF60BA9B88703DA3A1C218432206E96850DF4CCAA27D79D83B9536F238.png) | It indicates that the currently selected object can be moved, such as a selected rectangular area in a photo viewer can be moved with the mouse. |

#### Pointers for Adjustment

| Name | Pointer Legend | Application Scenario |
| --- | --- | --- |
| **Internal bidirectional adjustment** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.59533565258716449331932567395150:50001231000000:2800:69B2DF618D0E2682E306EBC200586439DF32BE5543D4928FF0CB610F821AA572.png) | It indicates that the size can be internally adjusted bidirectionally. |
| **Internal unidirectional adjustment** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.92428463961602067291570315011476:50001231000000:2800:7F0DC3F6E32078145236D07720A484B0560CFE3CA9541A8834CFBEAB6F006EC1.png) | It indicates that the size can be internally adjusted unidirectionally. |
| **External bidirectional adjustment** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.09532145035536598328747442098688:50001231000000:2800:FCABDC4E4C0F310CEE938AC954865ED8629708593220F9E263B01AF45DEF471B.png) | It indicates that the size can be externally adjusted bidirectionally. |
| **External unidirectional adjustment** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.10473417521953430136434774538521:50001231000000:2800:3CDF82711A36A82D7436DBBE61B20D80A81393F6840B0AF45BC97C7FA5268F4F.png) | It indicates that the size can be externally adjusted unidirectionally. |
| **Tapered scrolling** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.67523254785545175590697905771376:50001231000000:2800:3B689EF1377656CAB70FDAE9B1F7278B8414D02520B2766633789C4B1895012A.png) | It indicates that the scrolling function of the mouse is enabled. The triangles indicate the available scrolling directions of the current window. |

#### Pointers for Drag and Drop

| Name | Pointer Legend | Application Scenario |
| --- | --- | --- |
| **Single-object copy** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.33864235503533757243133174141624:50001231000000:2800:1E17AC0321B16249A42C56647AAB54DFA8687C11D9C9DFB603646CA95ADA8227.png) | Copying a single dragged object. |
| **Multi-object copy** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.34893615642718899197989362978841:50001231000000:2800:99B56EF98F166A781152094C8A5AB71FBDCB597C37ADB4A39BC5A10FD0447F02.png) | Copying multiple dragged objects. |
| **Single-object movement** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164844.67081373713772180434630592095097:50001231000000:2800:3B15366EB4169325955B8E57B36277359E73D8B507F67F8E40B83308391DED52.png) | Moving a single dragged object. |
| **Multi-object movement** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164845.34373453741983572751993008836221:50001231000000:2800:9C1D27F41D60D02D1FFAE0A645CE0DF6FC6DB33A008F6465843D291433F4084E.png) | Moving multiple dragged objects. |
| **Prohibited** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164845.89685080978058156352673571036972:50001231000000:2800:5652D026F699CFADAA699EA23033E0B01884E193187EE3E2ABBF5AE602B58377.png) | The dragged object cannot be accepted. |

#### Other Pointers

| Name | Pointer Legend | Application Scenario |
| --- | --- | --- |
| **Screenshot** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164845.04354623543794488748907375735398:50001231000000:2800:989EAA582C5FE9AB83E4D0B9232C3F2C0F64F4C0655C466E2020EDE8A384BA5F.png) | It is displayed when a user takes a screenshot of the window or home screen. |
| **Screenshot crosshair** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164845.58888324874459712196925411341882:50001231000000:2800:3C0D75F298151C6A9B0446EBC44B82A43DDB2680F7D9511DD18F612EF55DDF2D.png) | It is displayed when a user takes a screenshot of the rectangular area. |
| **Color magnifier** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164845.57164223035194783687614085940989:50001231000000:2800:D37B5C1EDFEE97ABE07BCA9BC523D9C0D3CF45742D7905C77F02E20F1E36ADD7.png) | It is displayed in the magnifier shape when the color is sampled at a specified pixel position. |
| **Image zooming** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164845.06460025712138943247326117675879:50001231000000:2800:204054D85E99872A7B3D4AB6196CF33D1E64F35089D647238A1B8E95A540CFA7.png) | It indicates that the area view can be zoomed in. The legend is displayed when a user clicks the function menu or holds down Ctrl and scrolls the scroll wheel up or down. |

#### Hover Object Styles

When the cursor enters and hovers over an interface element, the interface element can focus on the user and improve pointing efficiency through appropriate visual and behavioral feedback. Elements that use the hovering state should not rely on a hand-shaped cursor to indicate interactivity. UI elements need to respond to the cursor hover action to clearly convey their interactivity. Under the cursor paradigm, users move the cursor over interface elements to perform corresponding operations. In this case, it is necessary for the UI elements to provide feedback on their interactivity when the cursor hovers, to avoid users feeling frustrated after clicking and discovering that the element is not interactive. To express the interactivity of UI elements, the following design principles should be considered:

**Prominence**. Compared with elements in the normal state and the surrounding interface elements, elements in the hovering state has clear function visibility.

**Subtlety**. Visually, interface elements in the hovering state should not be overly emphasized or differ too much from their normal state to avoid distracting the user's attention.

**Consistency**. The interactivity expressions (visual and animation effects) of components of the same type must be consistent. When the usage scenario is extended from tablets or PCs to TVs or AR/VR devices, components in the hovering state between different devices should be consistent to some extent.

**In the hovering state, an interface element needs to express its interactive hot zone.**

There may be many interface elements in a graphical interface, and the visible part of the interface elements is greatly different from the hot area that can be actually (touched) interacted. In this scenario, when the cursor hovers, the interactive hot zone is accurately expressed, so that the user can perceive an effective trigger region of the element, thereby improving interaction efficiency.

**Hovering effect types of a UI element.**

HarmonyOS provides two types of hovering effects for UI elements: floating and highlight.

1. Floating: When the cursor enters an object, the object is zoomed in. When it leaves, the object size is restored. An animation can be used to present the change in the object size to give users smooth experience. The floating effect is applicable to components whose visible parts are of the similar size to the actual hotspot, having a background, and not adjacent to other elements in the layout. Typical components include buttons, navigation dots, and check boxes.

2. **Overlaying back board**: When the cursor enters an object, a color block appears at the bottom layer of the object. There are two types of highlight effects based on the component type:

a. For components whose visible parts differ greatly from the actual interactive hotspot: When the cursor enters a component, a light-painted rounded rectangle is added to the bottom layer of the component to better show the hotspot. This effect applies to components that have no background, such as text buttons, toolbars, and tabs.

b. For container components with obvious boundaries, such as lists, widgets, and menus: When the cursor enters a component, the color of the component backplane changes.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164845.84016368043907758449765417820285:50001231000000:2800:8261457A98C684C12C6E7865059E0A1C692F881FF49058EC873AB465F007297A.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164845.25414860778590164849639158868882:50001231000000:2800:D9480D8D1C38F45E92B33C2986348E4C1CC8F95B6C380D2A91C4F624116F0C2F.png) |
| Floating | Overlaying back board |

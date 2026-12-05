---
title: "Drag and Drop"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-scenes-drag-0000001795410277
fileName: hmi-scenes-drag-0000001795410277
lang: en
section: "Design > App design > Human-Machine Interaction > Common Interactions"
updated: "2025-10-31 08:48:53"
---
# Drag and Drop

#### Definition

Drag and drop is a visual operation mode for transmitting data inside an application and between applications. The function allows users to use a standard gesture (press and move with a finger, press and move with a mouse, or press and move with a stylus) to transmit data between applications or inside an application. The drag and drop operation is used for moving and copying an object. For example, when the content is dragged to a folder in the file manager, the content is moved; or when a photo on a web page is dragged to the notepad, the content is copied. For details about how to develop, see [Drag Event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-drag-event).

| **Scenario** | **UI** | **Example** |
| --- | --- | --- |
| **Same application page** | Drag an object from an input area to another area or from a position of an input area to another position of the same area on the input editing interface. | Moving text or images in Memo, Notepad, Contacts, or Email. |
|  | Sort or move positions. | Home screen editing interface or weather city editing interface. |
| **Different pages of an application** | Drag an object across pages in column layouts. | Moving the text from one note to another. |
| **Cross-module** | Drag an object across split screens or floating windows. | Drag an object from an application to another application. Drag an object from one split screen to another split screen. Drag an object from a floating window to the full screen. |
| **Cross-system** | Drag an object from a PC to other devices (or vice versa) during collaboration with them. | Drag an object from a PC to a smartphone or from a smartphone to a PC. |

#### Objects to Be Dragged

Objects that can be dragged include text, images, videos, files, links, list items, grid items, widgets, and browser tabs.

Users can drag an object or multiple objects. Users can also drag different data objects at the same time, for example, the text and images or images and videos. The objects that can be dragged are defined based on the service scenario.

The following components can be dragged. There are two types of components: text components and content components. When system components are called, the entire interaction process of drag-and-drop event initiating, dragging, and dropping is supported. Applications only need to adapt the data processing capability to it. The following table describes the drag-in and drag-out capabilities of components.

|  |  |  |
| --- | --- | --- |
| Component | **Support for Drag-in** | **Support for Drag-out** |
| Text | No | Yes |
| Textinput | Yes | Yes |
| TextArea | Yes | Yes |
| Rich Editor | Yes | Yes |
| Search | Yes | Yes |
| Hyperlink | No | Yes |
| Image | No | Yes |
| List | No | Yes |
| Grid | No | Yes |
| Form | No | Yes |
| Context menu | No | Yes |
| WebView | No | Yes |

#### Drag-and-drop Process

|  |  |
| --- | --- |
| The drag-and-drop process consists of drag-and-drop event initiating, dragging, and dropping. A user can initiate the drag-and-drop event by using various input sources, and the operations vary according to different input sources. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164850.32330175015659787041648539141901:50001231000000:2800:AE4F88558DC27E91BDDD6BA31CBF0E73DFB5ACABAEC24D551C09746612CA3F9E.png) |

#### Initiating Drag-and-drop

The commonly used input modes for drag and drop are touchscreens and mouse pointers. A drag-and-drop event can be initiated after the object is selected.

#### Touchscreen-based Drag-and-drop Operation

To initiate a drag-and-drop operation on the touchscreen, select the target object, and then touch and hold and start moving the object. Once the movement exceeds 10 vp, the drag-and-drop operation is triggered, during which the object automatically scales to avoid obscuring the underlying content. In case of a failed drag, the initial selected state remains intact.

|  |  |
| --- | --- |
| **Selecting an object** A text object can be dragged only after it is selected. Touch and hold a content object to directly select and drag it. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164850.20417737355178810532487185805611:50001231000000:2800:81A5B9CD3ABF94417C475AE073431B94011E4B9D2DB2D394875D60568C1567E1.png) |
| **Long pressing an object to make it floating** Touch and hold the object to be dragged. The preview image of the object is floating, with vibration feedback. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164850.97570499630182638385041760823291:50001231000000:2800:A29A31B998F18D2DE06BADB7461E762187CBA0CDDD0B51EA9F7292A8BD436D4A.png) |
| **Dragging an object after the menu floats by long press on the object** 1. Touch and hold the content and wait it to float. Long press and move the object to initiate a drag-and-drop operation. 2. The preview content can be interrupted. Touch and hold to display the preview content. Users can interrupt the preview before it appears. 3. Touch and hold to display the preview menu. Users can directly drag the preview content without raising the finger or initiate a drag-and-drop operation after raising the finger. |  |
| **Initiating a drag-and-drop operation by movement** Moving the object initiates a drag-and-drop operation, where the original object is grayed out and haptic feedback is triggered once again. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164850.56563028179777533250714188517572:50001231000000:2800:4539A02C5FCE1BDF7ED5BB6835B9B5C49595208A6D161E8BD8C37D6D019F1A40.png) |

**Display and scaling rules of dragged objects**

To ensure that the dragged object does not block the content, a unified scaling rule is provided. The framework also provides a setting item for whether to scale an object. Generally, scaling is not required in sorting scenarios, for example, dragging and sorting of home screen widgets. You are advised to use the default scaling rules for copying and cutting dragged objects.

|  |  |  |
| --- | --- | --- |
| **The object moves with hands without scaling.** | **The object is zoomed out.** | **When an object is inserted into the text, it moves under the cursor.** |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.72784817490394855891795109804445:50001231000000:2800:70DB587006BB23FB96BC33C4E72D7B74F1D2F023DE8DCF5BAD61E2988FC2885F.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.86527093280120640749273807386885:50001231000000:2800:5C65211BD3EBF8299655BCDC45DF8B4DAD975510233EEE8036532AFEE1102069.png) |  |
| If an object does not need to be zoomed in or out, the object remains in the original size and moves with the hand during drag-and-drop interaction. | When the object is of large size, the object needs to be zoomed out proportionally. | The cursor is displayed above the object being dragged. The finger is positioned at the top center of the object being dragged. |

**Dragging out multiple objects**

Users can select multiple objects and drag them out at the same time.

- Touch and hold a selected item. The image is stacked on the top.
- Touch and hold an unselected item. The unselected item becomes selected and is stacked with the selected items.

|  |  |
| --- | --- |
|  | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.05898412966780385920041283292412:50001231000000:2800:DD385DDC2F2506EA3AF5A2D855DEFBDA8719F1F8C4158AB491B8E410E3C73721.png) |
| Multi-choice aggregation effect | Multi-choice aggregation with quantity badges |

**Cloud file processing**

If the object to be dragged is a cloud file, such as a cloud image or video, the object can still be dragged. Wait for the destination to download.

#### Mouse-based Drag-and-drop Operation

To initiate a drag-and-drop operation using a mouse, select an object, and then press the mouse button and move to trigger the drag-and-drop operation. After the object is moved, the object is zoomed in or out properly without blocking the page. Upon initiating a drag-and-drop operation, if the hand is accidentally released, the original selected state should still be preserved.

|  |  |
| --- | --- |
| **Selecting an object** A text object can be dragged only after it is selected. Press a content object to directly select and drag it. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.35234459792302208565711805300126:50001231000000:2800:9ABC9E467E4BA86C6CD2B35BB12E5BEF278882F574B1125C07485B56FE15803E.png) |
| **Initiating a drag-and-drop operation by movement** After an object is selected, move the mouse to drag it. The original object is displayed in gray. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.10205552768319755250907586246084:50001231000000:2800:AEDB1B0434BFDA2E825202D9C45D7065F638F0E82D637FA901ACEB54B2AC30A6.jpg) |
| **Selected state preserved if the hand is accidentally released** After the selected content is floated, if the hand is released, the selected state is retained. After an element is copied and dragged, the original element is still in the selected state. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.80524651038206288582133535719636:50001231000000:2800:871680B32954D265323915FD8BBF62B9F4EF0507B369EF50DAD60C5D5899D960.png) |

**Dragging multiple elements**

Select multiple elements and drag them. If automatic layout is enabled, the selected elements are aggregated.

Select multiple elements and drag them. If automatic layout is disabled, the selected elements are not aggregated. The selected element previews are displayed in tile mode for dragging.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.99491193233272469704626534107357:50001231000000:2800:D364CCF64DCD455055E0D512FF1AA005668CB824D8493EFFD76A6A4DE62146FA.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.71266624876645895873301794505122:50001231000000:2800:06A945148B87EE90F93F991FE9E9A463D6B54A2D678F5080C44FF33763F5BF21.png) |
| By default, multiple objects are aggregated and badge indicating the dragged object quantity is displayed in the upper-right corner. | The application can be configured to directly drag the objects without gathering them. The dragging status is displayed under the corner icon. |

#### During Dragging

#### Touchscreen-based Operations During Dragging

**Copy and movement**

An object can be copied or cut and moved. If an object is copied, the original object is displayed in gray.

|  |  |
| --- | --- |
| **Copy** | **Movement** |
|  |  |
| The original object is displayed in gray when the content is copied and dragged out. | When the content is cut, moved, and dragged out, the original object disappears, and the grid list component has the squeezing effect. |

**Multi-finger dragging**

Multi-finger interaction is supported during dragging. For example, a user can press an object with one finger and swipe the screen or switch between applications with another finger during dragging.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.08335382323148718768631951860381:50001231000000:2800:F3B05537A773975C763F86AD3E70AFF90B9E48AA62E2CFE53936950ED827ED8B.png) |  |
| Multi-finger scrolling |  |

**Screen scrolling triggered by dragging the object to the edge**

|  |  |
| --- | --- |
| Drag the object to the edge to trigger screen scrolling. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.30622597980770448318089334359628:50001231000000:2800:2CCCCF0F3528542807D93E174104354E5CE401F7FB498038D5BAF270A1585BB3.png) |
| When an object is dragged to enter a text editing interface, and the cursor is located in the first line or the last line of the visible area on the screen, the user continues to move up or down the object to scroll up or down the page, so that the user can insert the object to the position of the cursor. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164851.11590556526616502389458612094323:50001231000000:2800:43988D091B54E5E4A6265745DF6F62F128BA62B759518C0B2EDD41394828113C.png) |
| **Initiating a drag-and-drop operation by movement** After an object is dragged to the corresponding area, the status of the badge in the upper-right corner is switched based on the actual status, notifying the user of the status change. The states include move and copy for a single object or multiple objects. If the area rejects to receive dragged objects or cannot receive the currently dragged object due to format mismatch, the object is displayed in the moving state. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164852.94007975722662593450233106824212:50001231000000:2800:76C1B238E2100CA18BFAD70E948D0C41DC02E5BC3E04E647D23989122D423A3F.png) |

#### Mouse-based Operations During Dragging

|  |
| --- |
| **Dragging objects using the keyboard and mouse together** During dragging, press **Ctrl** to copy the content instead of moving it. Dragging between different windows is usually a copy behavior. The application scenario can be designed based on the actual experience. For example, when a user drags the same content across different levels on the document management or home screen, the content is moved to facilitate file management. |
| **Format changes during dragging** During dragging using a mouse, the object style changes to the target format of the accepted object according to the position of the pointer. |
|  |

#### Dropping

When the dragged object is in an acceptable state, a release action is performed to insert the object to a corresponding location. If the dragged object is not accepted, the insertion fails.

|  |  |
| --- | --- |
| **Drag-and-drop success** Releases the dragged object. The object is converted into the target window format. The format of the dragged object that can be accepted by the target object is defined by the acceptance scenario. In the editing input area, a thumbnail is inserted. In the non-editing area, the processing mechanism after hand-off is defined based on the service requirements. For example, if a user drags an image to the chat window, the image is directly sent. |  |

**Drag-and-drop failure**

When the dragged object cannot be inserted into the target object, a badge is displayed in the upper-right corner of the preview image.

|  |  |
| --- | --- |
| When the drag target object is in the visible range of the drag-and-drop operation, the dragged object is placed back to the original position after the hand is raised. | When the dragged target object is in an invisible range of the drag-and-drop operation, for example, during cross-window drag-and-drop, the dragged object is zoomed in and faded out after the hand is raised. |
|  |  |

**Progress processing**

When there is too much content to be dragged, the application receives the content after the user releases the hand. If there is a lag caused by the response, during this waiting period, a breathing zoom animation should be used on the object to help users alleviate the sense of waiting. If the target application takes too long to process, a waiting time prompt should be provided at this point.

---
title: "Handling Mouse Input Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-development-guide-mouse
fileName: arkts-interaction-development-guide-mouse
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Implementing Interaction Responses > Input Devices and Events"
updated: "2026-12-02 11:51:34"
---
# Handling Mouse Input Events

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/ErXLfsuARLGHBx4Vn7RjNA/en-us_image_0000002800269230.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=D324D46D05C41EE3310581A3024DC89ED489C60274DFE2151DDC461A3B1C2407)

A mouse is an essential input device for PC/2in1 and tablet devices. It allows click and swipe operations through buttons, scrolling through the scroll wheel, and also provides additional buttons. These events are reported to the app through [MouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key#mouseevent) and [AxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-axis#axisevent), respectively.

All touch events and gesture events that can be responded to with a single finger can also be operated and responded to with the mouse left button.

- For example, to implement the feature of tapping Button to navigate to another page, and to support both finger taps and mouse left-button clicks, you only need to bind a single click event (onClick).
- If you need to implement different effects for finger taps and mouse left-button clicks, you can use the source field in the callback parameter of onClick to determine whether the current trigger event originates from a finger or a mouse.

In addition, for applications on PC/2in1 and tablet devices that are not adapted for mouse operations, you can use a configuration file to control whether to convert events. Specifically, you can convert mouse left-button clicks, swipes, and scroll wheel events into touch events, and convert mouse right-button events into long press events.

#### Processing Mouse Movement

Mouse events are handled by registering a callback using the [onMouse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key#onmouse) API. When a mouse action occurs, the event is dispatched to the component located beneath the cursor. This dispatch process adheres to the event bubbling mechanism.

#### onMouse

```
onMouse(event: (event?: MouseEvent) => void)
```

Triggered when a mouse event occurs. If the mouse pointer performs an action (**MouseAction**) on a component bound to this API, the corresponding callback is triggered and receives a [MouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key#mouseevent) object as its parameter. This event supports custom bubbling settings, with parent-child bubbling enabled by default. This API is typically used to implement custom mouse interaction logic.

The **MouseEvent** object in the callback provides the following information: coordinates (displayX, displayY, windowX, windowY, x, y), button ([MouseButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#mousebutton8)), action ([MouseAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#mouseaction8)), timestamp (the timestamp property of [BaseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#baseevent8)), target area ([EventTarget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#eventtarget8)), and event source ([SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#sourcetype8)). The **stopPropagation** callback of **MouseEvent** can be used to prevent the event from bubbling up.

**MouseButton** indicates the physical mouse button (pressed or released) that triggers the mouse event. The values are **Left**, **Right**, **Middle**, **Back**, **Forward**, and **None**. **None** indicates that the event is triggered only when the mouse is moved without any mouse button pressed or released.

```
@Entry
@Component
struct MouseMove {
  @State buttonText: string = '';
  @State columnText: string = '';
  @State text: string = 'OnMouse Sample Button';
  @State color: Color = Color.Gray;

  build() {
    Column() {
      Button(this.text, { type: ButtonType.Capsule })
        .width(200)
        .height(100)
        .backgroundColor(this.color)
        .onMouse((event?: MouseEvent) => { // Set the onMouse callback for the Button component.
          if (event) {
            this.buttonText = 'Button onMouse:\n' + '' +
              'button = ' + event.button + '\n' +
              'action = ' + event.action + '\n' +
              'x,y = ' + '\n' + '(' + event.x + ',' + event.y + ')' + '\n' +
              'windowXY=' + '\n' + '(' + event.windowX + ',' + event.windowY + ')';
          }
        })
      Column() {
        Divider()
        Text(this.buttonText).fontColor(Color.Green).padding(5)
        Divider()
        Text(this.columnText).fontColor(Color.Red).padding(5)
      }
      .width('100%')
      .alignItems(HorizontalAlign.Start)
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
    .borderWidth(2)
    .borderColor(Color.Red)
    .onMouse((event?: MouseEvent) => { // Set the onMouse callback for Column.
      if (event) {
        this.columnText = 'Column onMouse:\n' + '' +
          'button = ' + event.button + '\n' +
          'action = ' + event.action + '\n' +
          'x,y = ' + '\n' + '(' + event.x + ',' + event.y + ')' + '\n' +
          'windowXY=' + '\n' + '(' + event.windowX + ',' + event.windowY + ')';
      }
    })
  }
}
```

In the preceding example, the **onMouse** API is bound to the **Button** component. The callback displays the values of callback parameters, such as **button** and **action**. Apply the same settings to the outer **Column** container. The entire process can be divided into the following two actions:

1. Moving the mouse pointer: Before the mouse pointer moves from outside the **Button** component to inside, only the **onMouse** callback of the **Column** component is triggered. When the mouse pointer enters the **Button** component, as the **onMouse** event bubbles up by default, both the **onMouse** callbacks of the **Column** and **Button** components are invoked. Because no mouse button is clicked during this process, the displayed information shows **button** as **0** (enumerated value of **MouseButton.None**) and **action** as **3** (enumerated value of **MouseAction.Move**).
2. Clicking the mouse button: After the mouse pointer enters the **Button** component, clicking the component twice (left-click and right-click) produces the following results:
  Left-click: button = 1 (enumerated value of **MouseButton.Left**); action = 1 (enumerated value of **MouseAction.Press**); action = 2 (enumerated value of **MouseAction.Release**).
  Right-click: button = 2 (enumerated value of **MouseButton.Right**); action = 1 (enumerated value of **MouseAction.Press**); action = 2 (enumerated value of **MouseAction.Release**)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/uG28a5bXQ1e3wXDcDujnUA/en-us_image_0000002800109292.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC10C8122BAE79C36465128903778458C44558108182615C555665F58BD2CB36)

To prevent the mouse event from bubbling, call the **stopPropagation** API.

```
@Entry
@Component
struct StopPropagation {
  @State buttonText: string = '';
  @State columnText: string = '';
  @State text: string = 'OnMouse Sample Button';
  @State color: Color = Color.Gray;

  build() {
    Column() {
      Button(this.text, { type: ButtonType.Capsule })
        .width(200)
        .height(100)
        .backgroundColor(this.color)
        .onMouse((event?: MouseEvent) => { // Set the onMouse callback for the Button component.
          if (event) {
            event.stopPropagation(); // Prevent the onMouse event from bubbling.
            this.buttonText = 'Button onMouse:\n' + '' +
              'button = ' + event.button + '\n' +
              'action = ' + event.action + '\n' +
              'x,y = ' + '\n' + '(' + event.x + ',' + event.y + ')' + '\n' +
              'windowXY=' + '\n' + '(' + event.windowX + ',' + event.windowY + ')';
          }
        })
      Column() {
        Divider()
        Text(this.buttonText).fontColor(Color.Green).padding(5)
        Divider()
        Text(this.columnText).fontColor(Color.Red).padding(5)
      }
      .width('100%')
      .alignItems(HorizontalAlign.Start)
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
    .borderWidth(2)
    .borderColor(Color.Red)
    .onMouse((event?: MouseEvent) => { // Set the onMouse callback for the Column component.
      if (event) {
        this.columnText = 'Column onMouse:\n' + '' +
          'button = ' + event.button + '\n' +
          'action = ' + event.action + '\n' +
          'x,y = ' + '\n' + '(' + event.x + ',' + event.y + ')' + '\n' +
          'windowXY=' + '\n' + '(' + event.windowX + ',' + event.windowY + ')';
      }
    })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/DQjZSXndRaesTybsUvhqYg/en-us_image_0000002828549189.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B93F66A2D2CB181A4D5A173479156A86F0852415B8D1B161ECC285ED36655F1)

To prevent mouse events from bubbling up from a child component (**Button**) to its parent component (**Column**), call the **stopPropagation** API using the **event** parameter in the **onMouse** callback of **Button**, as shown in the example above.

#### onHover

To detect when the mouse pointer enters or exits a component's boundary, you are advised to use the advanced [onHover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover#onhover) event. This approach simplifies your code and avoids the complexity of manually handling mouse move events.

```
onHover(event: (isHover: boolean) => void)
```

It is triggered when the mouse pointer enters or leaves the component. The **isHover** parameter indicates whether the mouse pointer hovers over the component. This event supports custom bubbling settings, with parent-child bubbling enabled by default.

If this API is bound to a component, it is triggered when the mouse pointer enters the component from outside and the value of **isHover** is **true**, or when the mouse pointer leaves the component and the value of **isHover** is **false**.

```
@Entry
@Component
struct OnHover {
  @State hoverText: string = 'Not Hover';
  @State color: Color = Color.Gray;

  build() {
    Column() {
      Button(this.hoverText)
        .width(200).height(100)
        .backgroundColor(this.color)
        .onHover((isHover?: boolean) => { // Listen for whether the mouse cursor is hovered over the button.
          if (isHover) {
            this.hoverText = 'Hovered!';
            this.color = Color.Green;
          } else {
            this.hoverText = 'Not Hover';
            this.color = Color.Gray;
          }
        })
    }.width('100%').height('100%').justifyContent(FlexAlign.Center)
  }
}
```

This example creates a **Button** component with an initial gray background color and the content **Not Hover**. The component is bound to the **onHover** callback, which updates the background color and text content of the component based on the **isHover** parameter.

When the mouse pointer moves from outside the **Button** component to inside, the callback is invoked. The **isHover** value becomes true, the background color of the component changes to **Color.Green**, and the content is updated to **Hovered!**.

When the mouse pointer moves from inside the **Button** component to outside, the callback is invoked again, setting the value of **isHover** to **false**. The component then reverts to its initial style.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/snLrpEWdQRCbbwWHLCCwdw/en-us_image_0000002828669115.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=910B0DD626EBF06C743AE47B92AEDBF9EE227ABBCDADEEFA0657E39DDAB2A526)

#### Processing Mouse Buttons

When a user presses a mouse button, a mouse down event is triggered. You can access key information about the event through [MouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key#mouseevent), such as the occurrence time and the mouse button (MouseButton: left button, right button, etc.). You can also use the getModifierKeyState API to obtain the pressed state of the **Ctrl/Alt/Shift** modifier keys on the physical keyboard when the user is using the mouse. By combining and evaluating these states, you can implement convenient operations.

The following example demonstrates multi-selection functionality using mouse button processing:

```
class ListDataSource implements IDataSource {
  private list: number[] = [];
  private listeners: DataChangeListener[] = [];

  constructor(list: number[]) {
    this.list = list;
  }

  totalCount(): number {
    return this.list.length;
  }

  getData(index: number): number {
    return this.list[index];
  }

  registerDataChangeListener(listener: DataChangeListener): void {
    if (this.listeners.indexOf(listener) < 0) {
      this.listeners.push(listener);
    }
  }

  unregisterDataChangeListener(listener: DataChangeListener): void {
    const pos = this.listeners.indexOf(listener);
    if (pos >= 0) {
      this.listeners.splice(pos, 1);
    }
  }

  // Notify the controller of data deletion.
  notifyDataDelete(index: number): void {
    this.listeners.forEach(listener => {
      listener.onDataDelete(index);
    });
  }

  // Delete an element at the specified index.
  public deleteItem(index: number): void {
    this.list.splice(index, 1);
    this.notifyDataDelete(index);
  }
}

@Entry
@Component
struct ListExample {
  private arr: ListDataSource = new ListDataSource([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);
  private allSelectedItems: Array<number> = [];
  @State isSelected: boolean[] = [];

  @Styles
  selectedStyle(): void {
    .backgroundColor(Color.Blue);
  }

  isItemSelected(item: number): boolean {
    for (let i = 0; i < this.allSelectedItems.length; i++) {
      if (this.allSelectedItems[i] === item) {
        this.isSelected[item] = true;
        return true;
      }
    }
    this.isSelected[item] = false;
    return false;
  }

  build() {
    Column() {
      List({ space: 10, initialIndex: 0 }) {
        LazyForEach(this.arr, (index: number) => {
          ListItem() {
            Text('' + index)
              .width('100%')
              .height(100)
              .fontSize(16)
              .fontColor(this.isSelected[index] ? Color.White : Color.Black)
              .textAlign(TextAlign.Center)
          }
          .backgroundColor(Color.White)
          .selectable(true)
          .selected(this.isSelected[index])
          .stateStyles({
            selected: this.selectedStyle
          })
          .onMouse((event: MouseEvent) => {
            // Check whether the left mouse button is pressed.
            if (event.button === MouseButton.Left && event.action === MouseAction.Press) {
              // Check the item selected state.
              let isSelected: boolean = this.isItemSelected(index);
              // Check the Ctrl key state.
              let isCtrlPressing: boolean = false;
              if (event.getModifierKeyState) {
                try {
                  isCtrlPressing = event.getModifierKeyState(['Ctrl']);
                } catch (error) {
                  console.error('Get modifier key state failed!')
                }
              }
              // If the mouse is clicked without the Ctrl key held down, forcefully clear other selected items and keep only the current item selected.
              if (!isCtrlPressing) {
                this.allSelectedItems = [];
                for (let i = 0; i < this.isSelected.length; i++) {
                  this.isSelected[i] = false;
                }
              }
              if (isSelected) {
                this.allSelectedItems = this.allSelectedItems.filter(item => item !== index);
                this.isSelected[index] = false;
              } else {
                this.allSelectedItems.push(index);
                this.isSelected[index] = true;
              }
            }
          })
        }, (item: string) => item)
      }
      .listDirection(Axis.Vertical)
      .scrollBar(BarState.Off)
      .friction(0.6)
      .edgeEffect(EdgeEffect.Spring)
      .width('90%')
      .height('100%')
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
    .padding({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/-4EKaE-1QWCK0FjhRt3v4A/en-us_image_0000002800269232.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BB167E4C04DC6E1954BE6ACC3A463CED9487E19246357F81FB0CD2F04DCD97F)

#### Processing Mouse Wheel Input

The mouse wheel is an input device that can generate vertical scrolling. When a user scrolls the wheel, the system generates a vertical [axis event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-axis) and dispatches it to the application. Components can handle this event using the [onAxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-axis#onaxisevent) API. The event includes the cursor position and the angle of wheel rotation, accessible using the **axisVertical** property of the [BaseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#baseevent8) object.

Mouse wheel axis events follow a structured lifecycle: Each scroll interaction begins with an [AxisAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#axisaction17).BEGIN event. When scrolling ends, an [AxisAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#axisaction17).END event is emitted. For slow or intermittent scrolling, multiple **BEGIN** and **END** events may be reported. When handling **axisVertical**, make sure you understand its value meaning and unit. Key characteristics include:

- It reflects the delta of one scroll action, not the cumulative scroll distance.
- The value is influenced by system-level wheel sensitivity settings.
- The sensitivity is specified by the AxisEvent parameter scrollStep in system settings.
- A forward scroll (wheel up) yields a negative value. A backward scroll (wheel down) yields a positive value.

Built-in scrollable components automatically handle wheel input. No additional configuration is required.

When [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) is used, wheel input maps to vertical offset values: For forward scrolling, **offsetY** is positive; for backward scrolling, **offsetY** is negative.

1. Wheel-generated vertical axis values only trigger vertical scrolling gestures.
2. If the system detects that only horizontally scrollable components are under the cursor, it may trigger horizontal scrolling.
3. When both vertical and horizontal scrollable elements are present, vertical scrolling takes precedence.

This example demonstrates how a **List** component responds to mouse wheel input in both vertical and horizontal orientations.

```
export class ListDataSource implements IDataSource {
  private list: number[] = [];
  private listeners: DataChangeListener[] = [];

  constructor(list: number[]) {
    this.list = list;
  }

  totalCount(): number {
    return this.list.length;
  }

  getData(index: number): number {
    return this.list[index];
  }

  registerDataChangeListener(listener: DataChangeListener): void {
    if (this.listeners.indexOf(listener) < 0) {
      this.listeners.push(listener);
    }
  }

  unregisterDataChangeListener(listener: DataChangeListener): void {
    const pos = this.listeners.indexOf(listener);
    if (pos >= 0) {
      this.listeners.splice(pos, 1);
    }
  }

  // Notify the controller of data deletion.
  notifyDataDelete(index: number): void {
    this.listeners.forEach(listener => {
      listener.onDataDelete(index);
    });
  }

  // Notify the controller of data insertion.
  notifyDataAdd(index: number): void {
    this.listeners.forEach(listener => {
      listener.onDataAdd(index);
    });
  }

  // Delete an element at the specified index.
  public deleteItem(index: number): void {
    this.list.splice(index, 1);
    this.notifyDataDelete(index);
  }

  // Insert an element at the specified index.
  public insertItem(index: number, data: number): void {
    this.list.splice(index, 0, data);
    this.notifyDataAdd(index);
  }
}
```

```
import { ListDataSource } from './ListDataSource';

@Entry
@Component
struct MouseWheel {
  private arr: ListDataSource = new ListDataSource([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);
  @State dir1: Axis = Axis.Vertical;

  build() {
    Column() {
      Button('Click to Change ListDirection')
        .margin(20)
        .onClick(() => {
          if (this.dir1 === Axis.Vertical) {
            this.dir1 = Axis.Horizontal;
          } else {
            this.dir1 = Axis.Vertical;
          }
        })
      List({ space: 20, initialIndex: 0 }) {
        LazyForEach(this.arr, (item: number) => {
          ListItem() {
            Text('' + item)
              .width('100%')
              .height(100)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0xFFFFFF)
          }
          .margin(20)
          // Bind a pan gesture to the ListItem. When the mouse wheel is scrolled over the ListItem, the ListItem's own pan gesture is triggered first.
          .gesture(PanGesture({ direction: PanDirection.Vertical })
            .onActionStart(() => {
            })
            .onActionUpdate(() => {
            }))
        }, (item: number) => item.toString())
      }
      .borderWidth(1)
      .listDirection(this.dir1) // Arrangement direction
      .scrollBar(BarState.Off)
      .friction(0.6)
      .divider({
        strokeWidth: 2,
        color: 0xFFFFFF,
        startMargin: 20,
        endMargin: 20
      }) // Divider between rows
      .edgeEffect(EdgeEffect.Spring) // Set the edge scrolling effect to Spring.
      .width('90%')
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
    .padding(20)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/aJzi8W0pRc6VhkivKc_Ilw/en-us_image_0000002800109294.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BDAF942C5284F4456B7635655DE858E9F7BA3076BE4AC230655E8D03CA196C8)

#### Mouse Event Conversion

If you only consider touch operation scenarios when developing an application and do not adapt it for mouse operations on PC/2in1 and tablet devices, the actual behavior of the application under mouse operations may be inconsistent with expectations, or the application may even become inoperable. To address this, you can add a configuration file to the application to control whether to convert mouse left-button clicks, swipes, and scroll wheel events into touch events, or convert mouse right-button events into long press events.

#### Adding a Configuration File

Create the configuration file easy_go.json in the entry/src/main/resources/base/profile directory of the application (this is a sample file name; you can name it as needed). In the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) configuration file, add the easyGo field and point it to the referenced easy_go.json configuration file. easy_go.json is a standard Object-type JSON file whose overall structure consists of two levels. The first level configures the [device types on which mouse event conversion takes effect](#configuring-mouse-left-button-or-axis-event-to-touch-conversion); the second level configures the related parameters of [mouse left button or axis event-to-touch](#configuring-mouse-left-button-or-axis-event-to-touch-conversion) and [mouse right-button-to-long-press](#configuring-right-click-to-long-press) under the corresponding device type.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/V3jMh5kTTzuCDv4QVUGk_Q/en-us_image_0000002828549191.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=213BABE93DA0A04EA6058004705026818F3F3C8C51D92D9ABDD6140BA8E242D1)

#### Device Types Where the Configuration Takes Effect

Via the first-level configuration in easy_go.json, select the device types on which mouse event conversion takes effect.

```
{
  "common": {},
  "phone": {},
  "2in1": {},
  "tablet": {}
}
```

| Value | Description | Optional |
| --- | --- | --- |
| common | Common device configuration, providing the basic default configuration for all device types. | No |
| phone | Configuration that takes effect on phone-type devices. After configuration, the common configuration no longer takes effect on phone-type devices. | Yes |
| 2in1 | Configuration that takes effect on PC/2in1-type devices. After configuration, the common configuration no longer takes effect on PC/2in1-type devices. | Yes |
| tablet | Configuration that takes effect on tablet-type devices. After configuration, the common configuration no longer takes effect on tablet-type devices. | Yes |

#### Configuring Mouse Left-Button or Axis Event-to-Touch Conversion

By configuring the second-level multiModalInputOptions field in easy_go.json, you can convert the mouse left-button events and axis events of the corresponding device type into touch events and send them to the application, achieving an effect similar to tapping and swiping on a phone screen.

The following example configures mouse left-button events not to be converted into touch events on PC/2in1 devices.

```
{
  "common": {},
  "2in1": {
      "multiModalInputOptions": {
         "mouse2TouchEventMode": "disabled"
      }
  }
}
```

The first-level 2in1 indicates that on PC/2in1 devices, mouse left-button events or axis events can be converted into touch events. The second-level multiModalInputOptions field under 2in1 is used to set the event input options. The internal fields are described as follows.

| Field | Type | Description | Optional |
| --- | --- | --- | --- |
| mouse2TouchEventMode | string | Configures the mode for converting mouse left-button events into touch events. | Yes |

The configurable fields of mouse2TouchEventMode are described as follows.

| Enum Value | Description |
| --- | --- |
| "all" | Indicates that all mouse left-button events are converted into touch events. |
| "xcomponentAndWebOnly" | Indicates that mouse left-button events are converted into touch events in XComponent and Web components. |
| "disabled" | Indicates that no mouse left-button events are converted into touch events. |

#### Configuring Right-Click-to-Long-Press

Starting from API version 26.0.1, the contextMenuOptions field is supported. By configuring the second-level contextMenuOptions field in easy_go.json, you can convert the mouse right-button event of the corresponding device type into a long-press event and send it to the application, achieving an effect similar to a finger long-press on a phone.

On PC/2-in-1 devices, configure the mouse right-button events of all ArkUI components to be converted into long-press events. The following is an example.

```
{
  "common": {},
  "2in1": {
    "contextMenuOptions": {
      "rightMouse2LongPress": true,
      "needTransferComponent": ["All"]
    }
  }
}
```

The first-level 2in1 indicates that on PC/2-in-1 devices, the mouse right button can be converted into a long-press event. The second-level contextMenuOptions field under 2in1 is used to configure the rules for the right-button-to-long-press conversion. Because only PC/2-in-1 devices and Tablet devices support right-button-to-long-press, the second level of common and phone cannot be configured with the contextMenuOptions field. The internal fields of contextMenuOptions are described as follows.

| Field | Type | Description | Optional |
| --- | --- | --- | --- |
| rightMouse2LongPress | boolean | Whether to enable the right-button-to-long-press policy. Value range: true indicates that the right-button-to-long-press policy is enabled, and the right-click event is converted into a long-press event; false indicates that it is not enabled, and the right-click event is processed according to the default system behavior. When the value is false, the needTransferComponent configuration does not take effect. | No |
| needTransferComponent | string[] | Specifies the list of components that take effect, determining which components' right-button events are converted into long-press events. The array can be empty, indicating that no component's right-button event is converted. Each array element must be one of the following enum values. If not configured, it defaults to an empty array. When needTransferComponent is an empty array, no component's right-button event is converted even if rightMouse2LongPress is true. | Yes |

The following describes the optional enum types in the needTransferComponent array.

| Enum Value | Description |
| --- | --- |
| "TextInput" | Text input box |
| "TextArea" | Multi-line text input box |
| "RichEditor" | Rich text editor |
| "RichText" | Rich text |
| "Text" | Text |
| "RenderNode" | Rendering node |
| "XComponent" | Self-drawn component |
| "Image" | Image |
| "RelativeContainer" | Relative layout container |
| "All" | All ArkUI components |

Additional description of the needTransferComponent field.

| Rule | Description |
| --- | --- |
| All take effect | Setting "needTransferComponent": ["All"] indicates that all ArkUI components take effect. |
| Case sensitivity | Component names are case-sensitive and must be filled in exactly as listed above; otherwise, a compilation error occurs. |
| No duplicates | Duplicate component names are not allowed in the component list; otherwise, a compilation error occurs. |
| "All" coexisting with other components | When the list contains both specific component names and "All", the specific component names are ignored, which is equivalent to configuring only "All". It is recommended to use only "All" to simplify the configuration. |
| Valid values | The values in the list can only be the above 9 component names plus "All" (10 in total). Filling in other values causes a compilation error. |

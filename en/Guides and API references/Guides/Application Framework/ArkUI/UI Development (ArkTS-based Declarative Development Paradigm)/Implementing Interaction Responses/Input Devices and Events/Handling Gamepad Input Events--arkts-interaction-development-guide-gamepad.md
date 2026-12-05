---
title: "Handling Gamepad Input Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-development-guide-gamepad
fileName: arkts-interaction-development-guide-gamepad
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Implementing Interaction Responses > Input Devices and Events"
updated: "2026-12-02 11:51:55"
---
# Handling Gamepad Input Events

Since API version 15, ArkUI supports gamepads as input devices. When a user operates a gamepad, the system recognizes its input actions and reports them as key events or focus axis events. You can receive and handle these events by registering the corresponding callbacks, enabling gamepad interaction logic.

Gamepads from different brands and models vary in hardware design and signal output. The reported key codes and axis values may not be uniform. When handling interaction logic, consider compatibility adaptation.

The figure below illustrates the common mapping of keys and joysticks on a typical gamepad. Keys are usually mapped to discrete key values (arrow keys can be mapped to axis values sometimes), and joysticks are mapped to axis values. [KeyCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-keycode#keycode) provides supported key values for gamepads, and [AxisModel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#axismodel15) provides supported axis values.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/GDOxpPIjSFexkYIEk038sg/en-us_image_0000002828549197.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A65459F1F768443DBE524563EF7D02910ABD20396A38005C79407A75E7E8F9E)

#### Handling Key Input

The key input of the gamepad is reported as a key event. For details about the processing mechanism, see [Key Event Data Flow](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-development-guide-keyboard#key-event-data-flow).

To respond to the key operations of the gamepad, you need to bind the [onKeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#onkeyevent) callback to the component. When the component is in focused, an operation on the gamepad key triggers this callback to process the corresponding logic of the key input. The sample code is as follows:

```
import { KeyCode } from '@kit.InputKit';

@Entry
@Component
struct CommonKey {
  build() {
    Column() {
      if (canIUse('SystemCapability.MultimodalInput.Input.Core')) {
        Button('JoyStick')
          .defaultFocus(true)
          .onKeyEvent((event: KeyEvent) => {
            if (event && event.type === KeyType.Down) {
              switch (event.keyCode) {
                case KeyCode.KEYCODE_BUTTON_SELECT:
                  console.info('trigger BUTTON_SELECT');
                  // Process the input logic of the BUTTON_SELECT key.
                  break;
                case KeyCode.KEYCODE_BUTTON_START:
                  console.info('trigger BUTTON_START');
                  // Process the input logic of the BUTTON_START key.
                  break;
                default:
                  console.info('trigger BUTTON_DEFAULT');
                  // Process the input logic of other keys.
                  break;
              }
            }
          })
      }
    }
    .height('100%')
    .width('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

The arrow key input of the gamepad triggers key events, delivering the default focus traversal as well. If only the arrow keys are required to perform in-game operations (such as moving a character and rotating the view), the default focus behavior may interfere with normal operations. In this case, a focus group can solve this issue.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/IRic8ToySgyQbOEzeCN-TQ/en-us_image_0000002828669123.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=5936DC63E3AAFE108C2DB27BA1808666BE853F035ACFE840F722FE3A962DD984)

As shown in the figure, when there is no focus group, the arrow keys can be used to move the focus freely among components A, B, and C. When a specific component is wrapped in a focus group container, the focus behavior can be independently controlled within the container. You can set a focus group using [focusScopeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focusscopeid14) and set the **arrowStepOut** parameter to **false** to restrict the focus behavior of the arrow keys. The following example shows how to implement this logic:

```
import { KeyCode } from '@kit.InputKit';

@Entry
@Component
struct DirectionKey {
  build() {
    Column({ space: 10 }) {
      if (canIUse('SystemCapability.MultimodalInput.Input.Core')) {
        Button('Button1')
        Column() {
          Button('JoyStick')
            .defaultFocus(true)
            .onKeyEvent((event: KeyEvent) => {
              if (event && event.type === KeyType.Down) {
                switch (event.keyCode) {
                  case KeyCode.KEYCODE_DPAD_UP:
                  case KeyCode.KEYCODE_DPAD_DOWN:
                  case KeyCode.KEYCODE_DPAD_LEFT:
                  case KeyCode.KEYCODE_DPAD_RIGHT:
                    console.info('trigger direction button');
                    break;
                  default:
                    console.info('trigger other button');
                    break;
                }
              }
            })
        }.focusScopeId('myGroup', true, false)

        Button('Button2')
      }
    }
    .height('100%')
    .width('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

After setting the parameters mentioned above, the focus is always on the **JoyStick** key when you use the arrow keys to perform operations, and the focus movement behavior of the arrow keys is shielded.

#### Handling Joystick Input

The joystick input of the gamepad triggers the focus axis event. You can bind the [onFocusAxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-focus-axis#onfocusaxisevent) callback to the focused component to process the corresponding event logic. Example:

```
@Entry
@Component
struct Joystick {
  build() {
    Column() {
      Button('JoyStick')
        .defaultFocus(true)
        .onFocusAxisEvent((event: FocusAxisEvent) => {
          let absX = event.axisMap.get(AxisModel.ABS_X);
          let absY = event.axisMap.get(AxisModel.ABS_Y);
          let absZ = event.axisMap.get(AxisModel.ABS_Z);
          let absRZ = event.axisMap.get(AxisModel.ABS_RZ);
          let absGas = event.axisMap.get(AxisModel.ABS_GAS);
          let absBrake = event.axisMap.get(AxisModel.ABS_BRAKE);
          // Process the joystick input logic.
          console.info(`absX: ${absX}, absY: ${absY}, absZ: ${absZ}, absRZ: ${absRZ}, absGas: ${absGas}, absBrake: ${absBrake}`);
        })
    }
    .height('100%')
    .width('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

#### Example

The following example describes the interaction between a gamepad and an application through keys and a joystick.

```
@Entry
@Component
struct GamepadSample {
  @State keyValue: string = '';
  @State keyEventType: string = '';
  @State axisValue: string = '';

  build() {
    Column({ space: 10 }) {
      Button('Button1')

      Column() {
        Button('JoyStick')
          .defaultFocus(true)
          .onFocusAxisEvent((event: FocusAxisEvent) => {
            let absX = event.axisMap.get(AxisModel.ABS_X);
            let absY = event.axisMap.get(AxisModel.ABS_Y);
            let absZ = event.axisMap.get(AxisModel.ABS_Z);
            let absRz = event.axisMap.get(AxisModel.ABS_RZ);
            let absGas = event.axisMap.get(AxisModel.ABS_GAS);
            let absBrake = event.axisMap.get(AxisModel.ABS_BRAKE);
            let absHat0X = event.axisMap.get(AxisModel.ABS_HAT0X);
            let absHat0Y = event.axisMap.get(AxisModel.ABS_HAT0Y);
            this.axisValue =
              'absX: ' + absX + '\nabsY: ' + absY + '\nabsZ: ' + absZ + '\nabsRz: ' + absRz + '\nabsGas: ' + absGas +
                '\nabsBrake: ' + absBrake + '\nabsHat0X: ' + absHat0X + '\nabsHat0Y: ' + absHat0Y;
          })
          .onKeyEvent((event: KeyEvent) => {
            if (event && event.type === KeyType.Down) {
              this.keyValue =
                'keyCode:' + event.keyCode + '\nkeyText:' + event.keyText + '\nintentionCode:' + event.intentionCode;
            }
          })
      }.focusScopeId('myGroup', true, false)

      Button('Button2')

      Text('Axis value info: ').margin({ top: 10 })
      Column() {
        Text(this.axisValue).padding(15)
      }.width('100%').alignItems(HorizontalAlign.Start).padding({ left: 40 })

      Divider()

      Text('Key value info: ').margin({ top: 10 })
      Column() {
        Text(this.keyValue).padding(15)
      }.width('100%').alignItems(HorizontalAlign.Start).padding({ left: 40 })

    }.height(300).width('100%').margin({ top: 30 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/pZLu6h0RRGGwihBsI7xvUA/en-us_image_0000002800269240.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=16DD08BA0244E5CADB5359580C855E0D10D8D3E1D17E3634AEC1A6047CF68C5F)

Run the sample code and perform the following operations using the gamepad:

1. Press the joystick. You can observe that the axis value of the focus axis event is reported.
2. Press a key. You can observe that the key value of the key event is reported.
3. Use the arrow keys to move the focus. You can observe that the focus movement is shielded.

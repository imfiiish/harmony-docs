---
title: "Implementing Focus Support"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event
fileName: arkts-common-events-focus-event
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Implementing Interaction Responses"
updated: "2026-12-02 11:51:09"
---
# Implementing Focus Support

#### Basic Concepts and Specifications

#### Basic Concepts

**Focus, Focus Chain, and Focus Traversal**

- Focus: refers to the single interactive element on the current application screen. When users interact indirectly with the application using non-pointing input devices such as keyboards, TV remote controls, or in-car joysticks/knobs, navigation and interaction based on focus are crucial means of input.
- Focus chain: refers to the sequence of nodes from the root to a focused component in the application's component tree, where all nodes are focused.
- Focus traversal: refers to the behavior of focus shifting between components in an application. This process is transparent to the user but can be monitored through onFocus and onBlur events. For details on how focus traversal is managed, see Focus Traversal Guidelines.

**Focus Activation State**

The focus activation state determines the visual style (focus indicator) of the component that currently holds focus.

- Presentation rules
  - Default state: The focus activation state is hidden by default.
  - Activation condition: The activation style is displayed only when the application is in the activated state.
  - Key relationships:
    - A component that obtains focus may not show its activation state (if the application is not in the activated state).
    - A component that displays the activation style must be the component that currently holds focus.
  - Style customization: Components usually have built-in activation styles. You can override these default styles using style-related APIs.
  - Display priority: When multiple components are focused simultaneously, the system preferentially shows the activation style of the child component, and only one activation style is visible at a time.
- Methods to enter the activated state
  - Press the Tab key on an external keyboard. (Note: The Tab key is used only for the initial activation and does not move focus at that moment.)
  - Call the activate(true) method of FocusController.
- Methods to exit the activated state
  - Call the activate(false) method of FocusController.
  - A click event occurs (including a touchscreen tap or a left-mouse-button click).

```
@Entry
@Component
export struct FocusActiveExample {
  build() {
    NavDestination() {
      Column() {
        Button('Set Active').width(140).height(45).margin(5).onClick(() => {
          this.getUIContext().getFocusController().activate(true, true);
        })
        Button('Set Not Active').width(140).height(45).margin(5).onClick(() => {
          this.getUIContext().getFocusController().activate(false, true);
        })
      }.width('100%')
    }
    // ...
  }
}
```

Focus activation is triggered when the **Tab** key is pressed. Clicking the mouse exits the focus activation state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/_kHkCVDgQX6n5mgqrpbwAw/en-us_image_0000002800269256.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=693C9E14F2325FE79D7FFDF51871EDE0C9A216CF948797B9B278CC245A0178EA)

You can call the [activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#activate14) API to enter and exit the focus activation state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/8pctyl6mT6iiTWMDtunkVQ/en-us_image_0000002800109318.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1274247121E8A6A3112FACAAD81D905DCCA069EDAED5D9C07BC11F1D05D2A99)

Example steps:

1. Click the Set Active button, which calls the activate API to enter the focus activation state.
2. Press Tab to move focus to the Set Not Active button, and then press Enter to trigger a key event. This calls the activate API to exit the focus activation state.

**Hierarchical Pages**

Hierarchical pages are a collective term for specific container components in the focus framework, including regular pages, [full-screen modal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-modal-transition) pages, [half-modal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition) pages, [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog), [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu), [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup), [NavBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbar12), [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination), and others. These components typically have the following key characteristics:

- Visual layering: They appear on top of other content, creating a distinct visual hierarchy.
- Focus capture: They automatically take focus when first displayed.
- Focus limitation: When focus is within these components, users cannot use keyboard keys to move focus outside to other elements. In other words, focus movement is confined within the component.

An application always has at least one hierarchical page in focus. When this hierarchical page is closed or no longer visible, the focus shifts to another, ensuring smooth user interaction.

The **Popup** component does not capture focus if it has **focusable** set to **false**.

The **NavBar** and **NavDestination** components share the focus scope of their immediate parent hierarchical page and do not restrict focus movement.

**Root Container**

The root container is a concept in [hierarchical pages](#basic-concepts). When a [hierarchical page](#basic-concepts) is created and displayed for the first time, it immediately captures focus due to the inherent characteristics of hierarchical pages. In this case, the end node of the focus chain where the hierarchical page resides becomes the default focus, which is typically the page's root container.

You can change the default focus using the **defaultFocus** attribute.

When focus resides on the root container, pressing the **Tab** key for the first time not only activates focus but also transfers focus according to the [focus transfer rules](#focus-transfer-rules).

#### Focus Transfer Rules

Focus transfer refers to the process where focus is transferred level by level from the root node to a specific component when a user activates the application's focus system for the first time.

Components in the focus chain are in a focusable state. When a component gains focus, the focus state is recursively propagated down to its first child component until a leaf node is reached.

```
@Entry
@Component
export struct FocusTransferExample {
  @State logText: string = '\n';
  context = this.getUIContext().getHostContext();

  addText(message: string) {
    this.logText += `${message}\n`;
  };

  build() {
    NavDestination() {
      Column() {
        Row() {
          Column() {
            Button('Button 1')
              .margin(20)
              .onClick(() => {
                // Replace $r('app.string.Focus_Event') with the actual resource file. In this example, the value in the resource file is "Focus information."
                try {
                  this.logText = this.context!.resourceManager.getStringSync($r('app.string.Focus_Event').id) + ':\n';
                  this.getUIContext().getFocusController().requestFocus('Row 2');
                } catch (error) {
                  console.error('Row 2 request focus failed!');
                }
              })
          }
        }

        Column() {
          Row() {
            Button('Button 2')
              .margin(20)
              .onFocus(() => {
                // Replace $r('app.string.Get_Focus') with the actual resource file. In this example, the value in the resource file is "Focused."
                try {
                  this.addText('Button 2' + this.context!.resourceManager.getStringSync($r('app.string.Get_Focus').id));
                } catch (error) {
                  console.error('Get string failed!');
                }
              })
            Button('Button 3')
              .margin(20)
              .onFocus(() => {
                // Replace $r('app.string.Get_Focus') with the actual resource file. In this example, the value in the resource file is "Focused."
                try {
                  this.addText('Button 3' + this.context!.resourceManager.getStringSync($r('app.string.Get_Focus').id));
                } catch (error) {
                  console.error('Get string failed!');
                }
              })
          }
          .id('Row 2')
          .onFocus(() => {
            // Replace $r('app.string.Get_Focus') with the actual resource file. In this example, the value in the resource file is "Focused."
            try {
              this.addText('Row 2' + this.context!.resourceManager.getStringSync($r('app.string.Get_Focus').id));
            } catch (error) {
              console.error('Get string failed!');
            }
          })
        }
        .onFocus(() => {
          // Replace $r('app.string.Get_Focus') with the actual resource file. In this example, the value in the resource file is "Focused."
          try {
            this.addText('Column 2' + this.context!.resourceManager.getStringSync($r('app.string.Get_Focus').id));
          } catch (error) {
            console.error('Get string failed!');
          }
        })

        Scroll() {
          Text(this.logText)
            .fontSize(14)
            .textAlign(TextAlign.Start)
            .padding(10)
        }
        .height('40%')
        .width('100%')
        .border({ width: 1, color: '#ccc' })
        .margin(10)
      }
      .height('100%')
      .padding(20)
    }
    // ...
  }
}
```

After the application runs, click **Button 1** to request focus for the **Row** component. The **Row** component's first focusable child node, **Button 2**, will gain focus.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/bSkb6Q4WTp64arJTVublhQ/en-us_image_0000002828549215.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=24B5A710A3B6C41AE77F891F9D88D381DB1C1F4F47A7F5D52091C349CE36A713)

#### Focus Traversal Guidelines

Focus traversal can be divided into active and passive based on how it is triggered.

**Active Focus Traversal**

Active focus traversal refers to focus movement initiated by deliberate actions, such as keyboard shortcuts (**Tab**, **Shift+Tab**, arrow keys) and programmatic focus control through **requestFocus**, **clearFocus**, and **focusOnTouch**.

- Keyboard traversal
  1. Prerequisite: The application is in the focus activation state.
  2. Scope: limited to the currently focused hierarchical page, as detailed in the "Focus limitation" section under "Hierarchical Pages."
  3. Key types:
    **Tab** key: follows a Z-shaped logic to traverse all leaf nodes within the scope, looping back to the first after the last.
    **Shift+Tab**: reverses the direction of the **Tab** key.
    Arrow keys (up, down, left, and right): moves focus in a cross-shaped pattern, with container-specific algorithms determining the next focus in a single-layer container. If the algorithm determines the next focus should be on a container component, the system uses a center-point distance priority algorithm to further identify the target child node within the container.
  4. Traversal algorithm: Each focusable container has a unique algorithm defining how focus moves.
  5. Priority: Child components take precedence in handling keyboard events over parents.
- requestFocus
  Moves focus to a specific component, which is allowed across hierarchical pages but not across windows or different ArkUI instances.
  For details, see [Active Focus Acquisition/Loss](#active-focus-acquisitionloss).
- clearFocus
  Clears focus within the current hierarchical page, with focus reverting to the root container. For details, see [clearFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#clearfocus12).
- focusOnTouch
  Enables a component to gain focus on touch. For details, see [focusOnTouch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focusontouch9). This API is ineffective on non-focusable components. For container components, focus goes to the last focused child or the first focusable child upon touch.

**Passive Focus Traversal**

Passive focus traversal occurs when focus automatically shifts due to system actions or other operations without developer intervention, reflecting the default behavior of the focus system.

Mechanisms that trigger passive focus traversal include:

- Component removal: If a focused component is removed, the system tries to shift focus to the next available sibling, following a back-to-front order. If no siblings are focusable, focus is released to the parent component.
- Attribute change: Changing a component's focusable or enabled to false, or visibility to invisible causes the system to automatically move focus to another focusable component, using the same method as for component removal.
- Hierarchical page switching: During switching between hierarchical pages (for example, from one hierarchical page to another), the focus of the current hierarchical page is automatically released, and the new hierarchical page may automatically gain focus based on preset logic.
- Web component initialization: The Web component may immediately gain focus upon creation if designed to do so (for example, certain dialog boxes or text boxes), which is part of the component's behavior and not governed by the focus framework specifications.

#### Focus Traversal Algorithms

In the focus management system, every focusable container is assigned a specific algorithm that dictates how focus moves from the current to the next focusable child component when **Tab**, **Shift+Tab**, or arrow keys are used.

The algorithm used by a container is based on its UX design and is implemented by the component itself. The focus framework supports three focus traversal algorithms: linear, projection, and custom.

**Linear Focus Traversal Algorithm**

The linear focus traversal algorithm is the default algorithm, focusing on the order of child nodes in the node tree, commonly used in single-direction layouts such as **Row**, **Column**, and **Flex** containers. Its operation rules are as follows:

- Order dependency: The focus order is based solely on the mounting sequence of child nodes in the node tree, independent of their visual layout.
- Tab key focus traversal: The Tab key moves focus through focusable elements in the order they are mounted in the component tree.
- Arrow key focus traversal: Arrow keys perpendicular to the container's layout direction are ignored. For example, a horizontal Row container does not accept focus requests from up and down keys.
- Boundary handling: The container rejects focus requests in the opposite direction from the current focus edge. For example, if the focus is on the first child of a horizontal Row container, it won't process leftward focus requests.

```
@Entry
@Component
export struct FocusLinerExample {
  build() {
    NavDestination() {
      Column() {
        Column() {
          Button('Column Button1')
            .width(150)
            .height(45)
            .fontColor(Color.White)
            .margin(10)
          Button('Column Button2')
            .width(150)
            .height(45)
            .fontColor(Color.White)
            .margin(10)
        }
        .margin(10)
        Row() {
          Button('Row Button1')
            .width(150)
            .height(45)
            .fontColor(Color.White)
            .margin(10)
          Button('Row Button2')
            .width(150)
            .height(45)
            .fontColor(Color.White)
            .margin(10)
        }
      }
    }
    // ...
  }
}
```

Pressing the **Tab** key moves focus through focusable elements in the order they are mounted in the component tree.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/5uoPeJDJT8Ssw_q28RJfjg/en-us_image_0000002828669141.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BF7086AC822A62EFC328BD457E8DDDC4548F808C35F1616C019FB0FAB05693B)

In a vertical **Column** container, you can use the up and down arrow keys to navigate between focusable elements. The left and right arrow keys are not applicable.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/Pkb-5G94Rm-gg8ak2sMV2A/en-us_image_0000002800269258.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=949A835FB5EB33B2FE8FD9FEF555E46EF6C05DE06D0B557FDD3BC604B0A3C112)

In a horizontal **Row** container, use the left and right arrow keys to navigate between focusable elements. The up and down arrow keys are not applicable.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/HcAENNFmQCm3t4NDwA0HoA/en-us_image_0000002800109320.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=5050F28D57658C8AD2D200324CFB75873EDF2B490FCA49D1113A6D4197F0FD05)

**Projection-based Focus Traversal Algorithm**

The projection-based focus traversal algorithm determines the winner based on the projection of the currently focused component in the focus traversal direction, combined with the overlap area between child components and the projection, as well as the center-point distance. This algorithm is suitable for containers with child components of varying sizes, and is currently supported only by the RelativeContainer component and Flex components configured with the wrap attribute. The operating rules are as follows:

- Arrow key navigation: When an arrow key is pressed, the algorithm first checks for any overlap between the projection and the areas of child components. Among all child components whose overlapping area is greater than zero, the straight‑line distance from each child's center to the center of the currently focused component is calculated. The child with the shortest distance is selected. If multiple candidates have the same minimal distance, the child that appears earlier in the node tree is chosen. If no child overlaps with the projection, the container cannot process the arrow key focus movement request.
- Tab key navigation: For Tab key presses, the algorithm first applies the preceding arrow key navigation rule. If a valid focus target is found, the process ends. If not, the algorithm simulates shifting the position of the currently focused child component downward by its own height, then calculates the projection as if the left arrow key were pressed. The child component that overlaps with this projection and has the shortest center-to-center distance is selected. If no child overlaps, the container cannot process the Tab key focus movement request.
- Shift+Tab key navigation: For Shift+Tab key presses, the algorithm mimics a leftward shift to locate the next focus. If no target is found, it simulates moving the currently focused child component upward by its own height, then calculates the projection as if the right arrow key were pressed. The child component that overlaps with this projection and has the shortest center-to-center distance is selected. If no child overlaps, the container cannot process the Shift+Tab key focus movement request.

```
@Entry
@Component
export struct ProjectAreaFocusExample {
  build() {
    NavDestination() {
      Column() {
        Column({ space: 5 }) {
          Text('Wrap').fontSize(12).width('90%')
          // Multi-line layout for child components
          Flex({ wrap: FlexWrap.Wrap }) {
            Button('1').width(140).height(50).margin(5)
            Button('2').width(140).height(50).margin(5)
            Button('3').width(140).height(50).margin(5)
            Button('4').width(140).height(50).margin(5)
            Button('5').width(140).height(50).margin(5)
          }
          .width('90%')
          .padding(10)
        }.width('100%').margin({ top: 5 })
      }.width('100%')
    }
    // ...
  }
}
```

- The focus traveral order calculated by the projection-based focus traversal algorithm is closely related to the component layout and size. It is recommended for use in scenarios where components are arranged in a regular and uniform manner. If components have varying sizes and overlap horizontally or vertically, the resulting focus traversal order may deviate from the expected sequence.
- If a clear focus order is required, it is recommended that you use containers that support sequential focusing, such as **Column** or **Row**.

When components in a **Flex** multi-line layout have uniform sizes, focus traversal works as expected.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/Pl3a7VNRQF-ECfKgZYjBrg/en-us_image_0000002828549217.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=988B97AACDF0D3919B0CF7E86B23B2B341A72C6B72DFDBB78C57702034706355)

```
@Entry
@Component
export struct ProjectAreaFocusFlexExample {
  build() {
    NavDestination() {
    Column() {
      Column({ space: 5 }) {
        Text('Wrap').fontSize(12).width('90%')
        // Multi-line layout for child components
        Flex({ wrap: FlexWrap.Wrap }) {
          Button('1').width(145).height(50).margin(5)
          Button('2').width(145).height(50).margin(5)
          Button('3').width(150).height(50).margin(5)
          Button('4').width(160).height(50).margin(5)
          Button('5').width(170).height(50).margin(5)
        }
        .width('90%')
        .padding(10)
      }.width('100%').margin({ top: 5 })
    }.width('100%')
    }
    // ...
  }
}
```

When components in a **Flex** multi-line layout have varying sizes and overlap vertically, the **Tab** key focus traversal fails to reach the buttons labeled **4** and **5** in the lower row.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/btQ03EHGQn-BnSPm_B-GSA/en-us_image_0000002828669143.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BBB5898F96F80DD855A2D87BC162885F4103D5338006EDECAC90F0D8DF3049E)

**Custom Focus Traversal Algorithm**

The custom focus traversal algorithm is defined by the component itself, allowing for specific focus traversal behaviors as determined by the component's design specifications.

#### onFocus/onBlur Events

```
onFocus(event: () => void)
```

Triggered when the bound component obtains focus.

```
onBlur(event: () => void)
```

Triggered when the bound component loses focus.

The **onFocus** and **onBlur** APIs are usually used in pairs to listen for focus changes of the component.

```
@Entry
@Component
export struct OnFocusBlur {
  @State oneButtonColor: Color = Color.Gray;
  @State twoButtonColor: Color = Color.Gray;
  @State threeButtonColor: Color = Color.Gray;

  build() {
    NavDestination() {
      Column({ space: 20 }) {
        // You can use the up and down arrow keys on an external keyboard to move the focus between the three buttons. When a button gains focus, its color changes. When it loses focus, its color changes back.
        Button('First Button')
          .width(260)
          .height(70)
          .backgroundColor(this.oneButtonColor)
          .fontColor(Color.Black)
          // Listen for the focus obtaining event of the first component and change its color when it obtains focus.
          .onFocus(() => {
            this.oneButtonColor = Color.Green;
          })
          // Listen for the focus loss event of the first component and change its color when it loses focus.
          .onBlur(() => {
            this.oneButtonColor = Color.Gray;
          })

        Button('Second Button')
          .width(260)
          .height(70)
          .backgroundColor(this.twoButtonColor)
          .fontColor(Color.Black)
          // Listen for the focus obtaining event of the second component and change its color when it obtains focus.
          .onFocus(() => {
            this.twoButtonColor = Color.Green;
          })
          // Listen for the focus loss event of the second component and change its color when it loses focus.
          .onBlur(() => {
            this.twoButtonColor = Color.Gray;
          })

        Button('Third Button')
          .width(260)
          .height(70)
          .backgroundColor(this.threeButtonColor)
          .fontColor(Color.Black)
          // Listen for the focus obtaining event of the third component and change its color when it obtains focus.
          .onFocus(() => {
            this.threeButtonColor = Color.Green;
          })
          // Listen for the focus loss event of the third component and change its color when it loses focus.
          .onBlur(() => {
            this.threeButtonColor = Color.Gray;
          })
      }.width('100%').margin({ top: 20 })
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/icA8OccOR86ULtxbJo1cSw/en-us_image_0000002800269260.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=830953385BC0914DFB579EB5518F283BC13FB791C00CBD560CBD82C460A2661E)

The preceding example includes three steps:

- When the application opens, pressing the Tab key activates focus traversal, First Button displays a focus activation state style – a blue bounding box around the component – and its onFocus() callback is triggered, changing the background color to green.
- When the Tab key is pressed again, Second Button gains focus, triggering its onFocus() callback, and its background color turns green, while First Button loses focus, triggering its onBlur() callback, and its background color reverts to gray.
- A subsequent Tab key press causes Third Button to gain focus, triggering its onFocus() callback, and its background color turns green. Concurrently, Second Button loses focus, triggering its onBlur() callback, and its background color reverts to gray.

When both parent and child nodes have focus acquisition and loss events simultaneously, the order of event responses is as follows:

Parent node **Row1** loses focus -> Child node **Button1** loses focus -> Child node **Button2** gains focus -> Parent node **Row2** gains focus

```
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG = '[Sample_FocusAndBlurExample]';
const DOMAIN = 0xF811;
const BUNDLE = 'MyApp_FocusAndBlurExample';

@Entry
@Component
export struct FocusAndBlurExample {
  build() {
    NavDestination() {
      Column() {
        Column({ space: 5 }) {
          Row() { // Parent node Row1
            Button('Button1') // Child node Button1
              .width(140)
              .height(45)
              .margin(5)
              .onFocus(() => {
                hilog.info(DOMAIN, TAG, `${BUNDLE} Button1 onFocus`);
              })
              .onBlur(() => {
                hilog.info(DOMAIN, TAG, `${BUNDLE} Button1 onBlur`);
              })
          }
          .onFocus(() => {
            hilog.info(DOMAIN, TAG, `${BUNDLE} Row1 onFocus`);
          })
          .onBlur(() => {
            hilog.info(DOMAIN, TAG, `${BUNDLE} Row1 onBlur`);
          })

          Row() { // Parent node Row2
            Button('Button2') // Child node Button2
              .width(140)
              .height(45)
              .margin(5)
              .onFocus(() => {
                hilog.info(DOMAIN, TAG, `${BUNDLE} Button2 onFocus`);
              })
              .onBlur(() => {
                hilog.info(DOMAIN, TAG, `${BUNDLE} Button2 onBlur`);
              })
          }
          .onFocus(() => {
            hilog.info(DOMAIN, TAG, `${BUNDLE} Row2 onFocus`);
          })
          .onBlur(() => {
            hilog.info(DOMAIN, TAG, `${BUNDLE} Row2 onBlur`);
          })
        }.width('100%').margin({ top: 5 })
      }.width('100%')
    }
    // ...
  }
}
```

When focus moves from **Button1** to **Button2**, the log printing order is as follows:

```
Row1 onBlur
Button1 onBlur
Button2 onFocus
Row2 onFocus
```

#### Setting Whether a Component Is Focusable

```
focusable(value: boolean)
```

Sets whether the component is focusable.

Components can be classified into the following types based on their focus capability:

- **Inherently focusable components**: These components are usually interactive components, such as **Button**, **Checkbox**, and **TextInput**. They can receive focus without any explicit configuration.
- **Conditionally focusable components**: Typical examples are **Text** and **Image**, which are not focusable by default. To make them focusable, you must explicitly set **focusable(true)**. Container components that contain no focusable children are also non-focusable by default. However, if you bind an **onClick** event or a single-tap gesture to such a container, it implicitly gains focusability. Note that if the container's **focusable** attribute is explicitly set to **false**, it remains non-focusable even if an event or gesture is attached.
- **Non-focusable components**: Components that do not allow for interactions, such as [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank), [Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas), and [Circle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-circle), cannot be made focusable, regardless of whether the **focusable** attribute is applied.

Setting a container component as focusable:

The primary purpose of gaining focus is to enable interaction. If a component inherently lacks interactive capabilities, it cannot be made focusable. Container components (such as **Stack** and **Column**) are typically not interactive by themselves. Therefore, even if a container component is a leaf node in the view tree, it cannot be made focusable simply by calling **.focusable(true)**. Note that this same rule applies to [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) objects created dynamically.

To make a leaf node container focusable, you can use one of these approaches:

- Place a component that natively supports focus, such as a **Button** component, inside the container.
- Bind a gesture (such as **onClick** or a tap gesture) to the container.

```
enabled(value: boolean)
```

Sets the component's interactivity. If [enabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-enable#enabled) is set to **false**, the component becomes non-interactive and cannot gain focus.

```
visibility(value: Visibility)
```

Sets the component's visibility. If [visibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-visibility#visibility) is set to **Visibility.None** or **Visibility.Hidden**, the component becomes invisible and cannot gain focus.

```
focusOnTouch(value: boolean)
```

Sets whether the component is focusable on touch.

When a component that is currently focused has its **focusable** or **enabled** attribute set to **false**, it automatically loses focus. The focus then shifts to another component according to the [Focus Traversal Guidelines](#focus-traversal-guidelines).

```
@Entry
@Component
export struct FocusableExample {
  @State textFocusable: boolean = true;
  @State textEnabled: boolean = true;
  @State color1: Color = Color.Yellow;
  @State color2: Color = Color.Yellow;
  @State color3: Color = Color.Yellow;

  build() {
    NavDestination() {
      Column({ space: 12 }) {
        // Replace $r('app.string.Focus_Focusable_text') with the actual resource file. In this example, the value in the resource file is "When a component is focused."
        Text($r('app.string.Focus_Focusable_text'))
          .fontSize(14)
          .fontColor('#666')
        Column({ space: 5 }) {
          Text('Default Text')    // The first Text component does not have the focusable attribute set, and is not focusable by default.
            .borderColor(this.color1)
            .borderWidth(2)
            .width(300)
            .height(70)
            .onFocus(() => {
              this.color1 = Color.Blue;
            })
            .onBlur(() => {
              this.color1 = Color.Yellow;
            })
          Divider()

          Text('focusable: ' + this.textFocusable)    // The second Text has focusable initially set to true and focusOnTouch set to true.
            .borderColor(this.color2)
            .borderWidth(2)
            .width(300)
            .height(70)
            .focusable(this.textFocusable)
            .focusOnTouch(true)
            .onFocus(() => {
              this.color2 = Color.Blue;
            })
            .onBlur(() => {
              this.color2 = Color.Yellow;
            })

          Text('enabled: ' + this.textEnabled)    // The third Text component has focusable set to true, enabled initially true.
            .borderColor(this.color3)
            .borderWidth(2)
            .width(300)
            .height(70)
            .focusable(true)
            .enabled(this.textEnabled)
            .focusOnTouch(true)
            .onFocus(() => {
              this.color3 = Color.Blue;
            })
            .onBlur(() => {
              this.color3 = Color.Yellow;
            })

          Divider()

          Row({ space: 20 }) {
            Button('Button1')
              .width(140).height(70)
            Button('Button2')
              .width(140).height(70)
          }

          Divider()
          Button('Button3')
            .width(300).height(70)

          Divider()
        }.width('100%').justifyContent(FlexAlign.Center)
        .onKeyEvent((e) => {
          // Bind onKeyEvent. When this Column component has focus, pressing F will toggle the focusable state of the second Text component.
          if (e.keyCode === 2022 && e.type === KeyType.Down) {
            this.textFocusable = !this.textFocusable;
          }
          // Bind onKeyEvent. When this Column component has focus, pressing G will toggle the enabled state of the third Text component.
          if (e.keyCode === 2023 && e.type === KeyType.Down) {
            this.textEnabled = !this.textEnabled;
          }
        })
      }
      .width('100%')
      .height('100%')
      .padding({ left: 12, right: 12 })
    }
    // ...
  }
}
```

Operation result:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/zKm3zEfYTR657A5vwbSaAw/en-us_image_0000002800109322.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=8250F73BCE99A77D19772CAF861FFABE84DA02E0F535177DDEABE97984FB13E3)

The preceding example includes three steps:

- As the first Text component does not have focusable(true) set, it is not focusable.
- The second Text component is set with focusOnTouch(true), allowing it to gain focus on touch. Pressing the Tab key triggers focus traversal, but the focus remains on the second component. When the F key is pressed, the onKeyEvent callback toggles focusable to false, making the second Text component not focusable, and the focus shifts to the next available focusable component, which is the third Text component.
- Pressing the G key triggers the onKeyEvent callback, which sets enabled to false, making the third Text component not focusable. The focus then automatically moves to the Row container, where the default configuration causes the focus to shift to Button1.

#### Setting the Focus Box for a Container

Although container components can gain focus, they are unable to draw a focus box by themselves. To enable focus box drawing for a container, you can configure an **onClick** event or a single-finger tap gesture on the container.

Prerequisites for drawing a focus box on a container:

- The container has no focusable child nodes.
- The container has an onClick event or a single-finger tap gesture configured.
- The container itself does not have the focusable attribute set, or the focusable attribute is set after the onClick event or single-finger tap gesture is configured.

```
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG = '[Sample_FocusAndBlurExample]';
const DOMAIN = 0xF811;
const BUNDLE = 'MyApp_FocusAndBlurExample';

@Entry
@Component
export struct ScopeFocusExample {
  @State scopeFocusState: boolean = true;

  build() {
    NavDestination() {
      Column() {
        Column({ space: 5 }) {
          // Replace $r('app.string.Container_Coking') with the actual resource file. In this example, the value in the resource file is "Container focus".
          Text($r('app.string.Container_Coking')).textAlign(TextAlign.Center)
        }
        .justifyContent(FlexAlign.Center)
        .width('80%')
        .height(50)
        .margin({ top: 5, bottom: 5 })
        .onClick(() => {
        })
        .focusable(this.scopeFocusState)

        Button('Button1')
          .width(140)
          .height(45)
          .margin(5)
          .onClick(() => {
            this.scopeFocusState = !this.scopeFocusState;
            hilog.info(DOMAIN, TAG, BUNDLE + 'Button1 onFocus');
          })
        Button('Button2')
          .width(140)
          .height(45)
          .margin(5)
      }.width('100%')
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/TEFumtK3S-CLIPUpIdtVEg/en-us_image_0000002828549219.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=70F8E991DC4751D52726CEC1CEF3F405F857F1C02E0AC08ED8D8C0AF5156834A)

The preceding example includes two steps:

- After the onClick event and focusable is set to true for the Column container, the container can draw a focus box when the Tab key is used for focus traversal.
- When Button1 is clicked, the focusable attribute of the Column container is set to false, preventing the container from gaining focus and drawing a focus box.

#### Setting Focus to Stay on a Container

```
tabStop(isTabStop: boolean)
```

Use the [tabStop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#tabstop14) attribute to control whether the focus will stay on the container during focus traversal.

```
@Entry
@Component
export struct TabStopExample {
  build() {
    NavDestination() {
      Column({ space: 20 }) {
        Button('Button1')
          .width(140)
          .height(45)
          .margin(5)
        Column() {
          Button('Button2')
            .width(140)
            .height(45)
            .margin(5)
          Button('Button3')
            .width(140)
            .height(45)
            .margin(5)
        }.tabStop(true)
      }.width('100%')
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/pOdjAfrDQQOUKyl90pcGwQ/en-us_image_0000002828669145.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EB043B4F674F87A16B365515A2CA4FED051BC4F064301EB15F5A62923DD2341)

The preceding example includes two steps:

- When tabStop is set to true on the Column component, pressing the Tab key will cycle focus between Button1 and the Column container. The Column container shows a focus box when it gains focus.
- Once the Column container gains focus, pressing Enter moves the focus to the first focusable element inside the container. Further Tab key presses will move focus through other focusable elements within the container.

#### Default Focus

#### Default Focus on a Hierarchical Page

```
defaultFocus(value: boolean)
```

Set whether the current component is the default focus on the current [hierarchical page](#basic-concepts).

```
@Entry
@Component
export struct DefaultFocus {
  @State oneButtonColor: Color = Color.Gray;
  @State twoButtonColor: Color = Color.Gray;
  @State threeButtonColor: Color = Color.Gray;

  build() {
    NavDestination() {
      Column({ space: 20 }) {
        // You can use the up and down arrow keys on an external keyboard to move the focus between the three buttons. When a button gains focus, its color changes. When it loses focus, its color changes back.
        Button('First Button')
          .width(260)
          .height(70)
          .backgroundColor(this.oneButtonColor)
          .fontColor(Color.Black)
          // Listen for the focus obtaining event of the first component and change its color when it obtains focus.
          .onFocus(() => {
            this.oneButtonColor = Color.Green;
          })
          // Listen for the focus loss event of the first component and change its color when it loses focus.
          .onBlur(() => {
            this.oneButtonColor = Color.Gray;
          })

        Button('Second Button')
          .width(260)
          .height(70)
          .backgroundColor(this.twoButtonColor)
          .fontColor(Color.Black)
          // Listen for the focus obtaining event of the second component and change its color when it obtains focus.
          .onFocus(() => {
            this.twoButtonColor = Color.Green;
          })
          // Listen for the focus loss event of the second component and change its color when it loses focus.
          .onBlur(() => {
            this.twoButtonColor = Color.Gray;
          })

        Button('Third Button')
          .width(260)
          .height(70)
          .backgroundColor(this.threeButtonColor)
          .fontColor(Color.Black)
          // Set the default focus.
          .defaultFocus(true)
          // Listen for the focus obtaining event of the third component and change its color when it obtains focus.
          .onFocus(() => {
            this.threeButtonColor = Color.Green;
          })
          // Listen for the focus loss event of the third component and change its color when it loses focus.
          .onBlur(() => {
            this.threeButtonColor = Color.Gray;
          })
      }.width('100%').margin({ top: 20 })
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/5TEu3GQ1SxmYYlxKpNRKRQ/en-us_image_0000002800269262.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=48F1AE104799894E8AC259612DEA862B628BC3686996F3928225FA57AC97294D)

The preceding example includes two steps:

- defaultFocus(true) is set on the third button. When the hierarchical page is displayed, the third button automatically receives focus and turns green.
- Pressing the Tab key triggers focus traversal, and since the third Button component is in focus, a focus indicator appears around it.

#### Default Focus for Containers

The default focus within a container is affected by [focus priority](#focus-group-and-focus-priority).

**Differences Between defaultFocus and FocusPriority**

[defaultFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#defaultfocus9) specifies the initial focus when the [hierarchical page](#basic-concepts) loads. [FocusPriority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focuspriority12) defines the order in which child components gain focus within a container. Behavior is undefined when both attributes are set in some scenarios. For example, a [hierarchical page](#basic-concepts)'s initial display cannot simultaneously meet the focus requirements of a component with **defaultFocus** and a high-priority component.

Example

```
@Entry
@Component
export struct FocusScopePriorityPrevious {
  build() {
    NavDestination() {
      Row() {
        Button('Button1')
          .defaultFocus(true)
        Button('Button2')
          .focusScopePriority('RowScope', FocusPriority.PREVIOUS)
      }.focusScopeId('RowScope')
    }
    // ···
  }
}
```

#### Focus Chain for Hierarchical Pages/Containers

**Overall Focus and Non-Overall Focus**

- Overall focus: The entire [hierarchical page](#basic-concepts) or container gains focus first as the leaf node of the focus chain, and then the focus chain leaf node shifts to its child components. Examples include [hierarchical page](#basic-concepts) transitions, route switches within **Navigation** components, focus group traversal, and when a container component proactively calls **requestFocusById()**.
- Non-overall focus: A specific component gains focus, pulling its parent components into focus. Examples include a **TextInput** component proactively obtaining focus or using the **Tab** key for traversal in non-focus group.

**Formation of the Focus Chain in Overall Focus**

1. When a [hierarchical page](#basic-concepts) first receives focus:
  - The leaf node of the focus chain is the node with **defaultFocus** set.
  - If **defaultFocus** is not configured on any node, focus remains on the root container of the [hierarchical page](#basic-concepts).
2. When a [hierarchical page](#basic-concepts) is not focused for the first time, the node that was focused the last time the page was active regains focus.
3. Focus chain with priority configuration:
  - If a container has a component with a focus priority higher than **PREVIOUS**, the component with the highest priority gains focus.
  - If no component with a priority higher than **PREVIOUS** exists, the last focused node regains focus, such as when a window refocuses after being out of focus.

#### Focus Style

When a component is in the focus activation state, its [zIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-z-order#zindex) value is automatically elevated to **INT_MAX** to ensure that it is rendered above other components. If the component already has a specified **zIndex** value, this value will not be adjusted. When the component exits the focus activation state (for example, loses focus or leaves the focus chain), its **zIndex** value will revert to its original settings.

```
focusBox(style: FocusBoxStyle)
```

Sets the system focus box style for the component.

```
import { ColorMetrics, LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
export struct RequestFocusExample {
  build() {
    NavDestination() {
      Column({ space: 30 }) {
        Button('small black focus box')
          .focusBox({
            margin: new LengthMetrics(0),
            strokeColor: ColorMetrics.rgba(0, 0, 0),
          })
        Button('large red focus box')
          .focusBox({
            margin: LengthMetrics.px(20),
            strokeColor: ColorMetrics.rgba(255, 0, 0),
            strokeWidth: LengthMetrics.px(10)
          })
      }
      .alignItems(HorizontalAlign.Center)
      .width('100%')
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/oclusPPFSB67fi3ohLQaCQ/en-us_image_0000002800109324.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=33365001B7B966BF6058FD0C2DEA1E12BF1FA885E6334327196D34DB95C1D81A)

The preceding example includes two steps:

- After the hierarchical page opens, pressing the Tab key initiates focus traversal. The first Button gains focus, displaying a small, black focus box that is closely fitted to the edge.
- Pressing the Tab key again shifts focus to the second Button, which features a large, red focus box with a thicker stroke and a more significant margin from the edge.

#### Active Focus Acquisition/Loss

- Using methods in **FocusController**
  You are advised to use **requestFocus** from **FocusController** for actively acquiring focus. It provides the following benefits:
  - Takes effect in the current frame, preventing interference from changes in the component tree in the next frame.
  - Provides exception handling, aiding in troubleshooting focus acquisition issues.
  - Prevents errors in multi-instance scenarios by avoiding incorrect instance retrieval.
  You must first obtain an instance using the [getFocusController()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getfocuscontroller12) API in **UIContext** and then use this instance to call the corresponding methods.
  ```
  requestFocus(key: string): void
  ```
  Transfers focus to a component node by the component ID. The change takes effect in the current frame.
  ```
  clearFocus(): void
  ```
  Clears the focus and forcibly moves the focus to the root container node of the current [hierarchical page](#basic-concepts). Other nodes on the focus chain all lose focus.
- Using methods in **focusControl**
  ```
  requestFocus(value: string): boolean
  ```
  Moves focus to a specified component, with the change taking effect in the next frame.
  ```
  @Entry
  @Component
  export struct FocusControl {
    @State btColor: string = '#ff2787d9';
    @State btColor2: string = '#ff2787d9';
  
    build() {
      NavDestination() {
          Column({ space: 20 }) {
            Column({ space: 5 }) {
              Button('Button')
                .width(200)
                .height(70)
                .fontColor(Color.White)
                .focusOnTouch(true)
                .backgroundColor(this.btColor)
                .onFocus(() => {
                  this.btColor = '#ffd5d5d5';
                })
                .onBlur(() => {
                  this.btColor = '#ff2787d9';
                })
                .id('testButton')
  
              Button('Button')
                .width(200)
                .height(70)
                .fontColor(Color.White)
                .focusOnTouch(true)
                .backgroundColor(this.btColor2)
                .onFocus(() => {
                  this.btColor2 = '#ffd5d5d5';
                })
                .onBlur(() => {
                  this.btColor2 = '#ff2787d9';
                })
                .id('testButton2')
  
              Divider()
                .vertical(false)
                .width('80%')
                .backgroundColor('#ff707070')
                .height(10)
  
              Button('FocusController.requestFocus')
                .width(200).height(70).fontColor(Color.White)
                .onClick(() => {
                  try {
                    this.getUIContext().getFocusController().requestFocus('testButton');
                  } catch (error) {
                    console.error('Request focus failed!');
                  }
                })
                .backgroundColor('#ff2787d9')
  
              Button('focusControl.requestFocus')
                .width(200).height(70).fontColor(Color.White)
                .onClick(() => {
                  focusControl.requestFocus('testButton2');
                })
                .backgroundColor('#ff2787d9')
  
              Button('clearFocus')
                .width(200).height(70).fontColor(Color.White)
                .onClick(() => {
                  this.getUIContext().getFocusController().clearFocus();
                })
                .backgroundColor('#ff2787d9')
            }
          }
          .width('100%')
          .height('100%')
      }
      // ...
    }
  }
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/-EiLE-yPR8mc2Masklr_BA/en-us_image_0000002828549221.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C7A1E9932431D3959F3BB43015DED2CF18561C48ABB824A0D982B311BEBD588)

The preceding example includes three steps:

- When the FocusController.requestFocus button is clicked, the first button gains focus.
- When the focusControl.requestFocus button is clicked, the second button gains focus.
- When the clearFocus button is clicked, the second button loses focus.

#### Customizing the Focus Navigation Order

#### Setting the Focus Navigation Order with nextFocus

```
nextFocus(nextStep: Optional<FocusMovement>): T
```

When a component is configured with **nextFocus**, focus movement strictly follows the sequence defined by **nextFocus**. If no component or container has **nextFocus** configured, the default focus sequence applies.

- This capability is supported since API version 18.

```
@Entry
@Component
export struct NextFocusExample {
  build() {
    NavDestination() {
      Column({ space: 30 }) {
        Row().height('30%')
        Row({ space: 10 }) {
          Button('A')
            .id('A')
            .nextFocus({ forward: 'F', backward: 'C', down: 'B' })
          Button('B')
            .id('B')
            .nextFocus({ down: 'C' })
          Button('C')
            .id('C')
        }

        Column({ space: 10 }) {
          Button('D')
            .id('D')
          Button('E')
            .id('E')
            .nextFocus({
              forward: 'A',
              backward: 'M',
              up: 'E',
              right: 'F'
            })
        }

        Row({ space: 10 }) {
          Button('F')
            .id('F')
            .nextFocus({ forward: 'B', down: 'A' })
        }
      }.width('100%')
    }
    // ...
  }
}
```

Focus navigation order for the **Tab** key: Without **nextFocus** configured: The focus navigation order is A -> B -> C -> D -> E -> F. With **nextFocus** configured: The focus navigation order is A -> F -> B -> C -> D -> E -> A.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/DfSj3JYJTWS82hrDWtdqpA/en-us_image_0000002828669147.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=717B26ED0DE017B8CA103EFEBABEE9CECD1C0E90D93E2999778FB04C3D9ED513)

Focus navigation order for the down arrow key (example): When **nextFocus** is configured, after pressing the **Tab** key to activate the focused state, pressing the Down arrow key navigates focus in the order A -> D -> E -> F. When **nextFocus** is configured, after pressing the Tab key to activate the focused state, pressing the Down arrow key navigates focus in the order A -> B -> C -> D -> E -> F -> A.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/w4ckGURwS_2XDekw9GcIMw/en-us_image_0000002800269264.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=7384D54187DBC9FE35FB8F0ACA93B9624BE4DE2F087A7208E704C8C8EFCF03B2)

#### Setting the Focus Navigation Order with tabIndex

```
tabIndex(index: number)
```

The **tabIndex** attribute customizes the focus navigation order for the **Tab** key.

When components with positive **tabIndex** values are present, only these components are reachable through sequential focus navigation, and they are navigated cyclically in ascending order based on the **tabIndex** value. When components with positive **tabIndex** values are not present, those components with a **tabIndex** value of **0** are navigated based on the preset focus navigation rule.

The **tabIndex** and **focusScopeId** attributes cannot be set simultaneously.

Avoid setting a component's **tabIndex** to a negative number on a [hierarchical page](#basic-concepts) to control its focusability. Use the **focusable** attribute for that purpose instead.

**tabIndex** only customizes Tab key navigation. For arrow key navigation customization, use [nextFocus](#setting-the-focus-navigation-order-with-nextfocus).

```
@Entry
@Component
export struct TabIndexExample {
  build() {
    NavDestination() {
      Column() {
        Button('Button1')
          .width(140)
          .height(45)
          .margin(5)
        Button('Focus Button1')
          .width(140)
          .height(45)
          .margin(5).tabIndex(1)
        Button('Button2')
          .width(140)
          .height(45)
          .margin(5)
        Button('Focus Button2')
          .width(140)
          .height(45)
          .margin(5).tabIndex(2)
      }.width('100%')
    }
    // ...
  }
}
```

Pressing the **Tab** key moves focus only between components with **tabIndex** values.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/f58wWkhRSC-re7_lPjIYFw/en-us_image_0000002800109326.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=29AF34F057E79507CCE23EDAAD359DED4D0FF04EF1C926258A7EC17D5C83EBE9)

When **tabIndex** is set on a container: If no child component has ever gained focus, focus goes to the first focusable child component; otherwise, focus goes to the last child that previously had focus.

```
@Entry
@Component
export struct TabIndexFocusExample {
  build() {
    NavDestination() {
      Column() {
        Button('Button1')
          .width(140)
          .height(45)
          .margin(5).tabIndex(1)
        Column() {
          Button('Button2')
            .width(140)
            .height(45)
            .margin(5)
          Button('Button3')
            .width(140)
            .height(45)
            .margin(5)
        }.tabIndex(2)
      }.width('100%')
    }
    // ...
  }
}
```

Tab focus traversal with **tabIndex** on a container

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/KvStkcxVSxOdiLa9ccM0RQ/en-us_image_0000002828549223.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A0F1836EB210857C52404FD958E3F7D6F8524FC4CB0B6CECE4F75668E1373F5)

The preceding example includes three steps:

- When the Tab key is pressed, focus moves between Button1 and Button2 (as the parent container of Button2 and Button3 has tabIndex set).
- When focus is on Button2, using the down arrow key moves focus to Button3.
- When the Tab key is used for focus traversal, focus moves between Button1 and Button3.

#### Focus Group and Focus Priority

```
focusScopePriority(scopeId: string, priority?: FocusPriority)
```

Sets the focus priority of this component in a specified container. It must be used together with **focusScopeId**.

```
focusScopeId(id: string, isGroup?: boolean)
```

Assigns an ID to this container component and specifies whether the container is a focus group. Focus groups should not be mixed with **tabIndex** usage.

```
@Entry
@Component
export struct FocusScopePriority {
  @State inputValue: string = '';

  build() {
    NavDestination() {
      Column({ space: 12 }) {

        Scroll() {
          Row({ space: 20 }) {
            Column({ space: 20 }) {  // Labeled as Column1.
              Column({ space: 5 }) {
                Button('Group1')
                  .width(165)
                  .height(40)
                  .fontColor(Color.White)
                Row({ space: 5 }) {
                  Button()
                    .width(80)
                    .height(40)
                    .fontColor(Color.White)
                  Button()
                    .width(80)
                    .height(40)
                    .fontColor(Color.White)
                }
                Row({ space: 5 }) {
                  Button()
                    .width(80)
                    .height(40)
                    .fontColor(Color.White)
                  Button()
                    .width(80)
                    .height(40)
                    .fontColor(Color.White)
                }
              }.borderWidth(2).borderColor(Color.Red).borderStyle(BorderStyle.Dashed)
              Column({ space: 5 }) {
                Button('Group2')
                  .width(165)
                  .height(40)
                  .fontColor(Color.White)
                Row({ space: 5 }) {
                  Button()
                    .width(80)
                    .height(40)
                    .fontColor(Color.White)
                  Button()
                    .width(80)
                    .height(40)
                    .fontColor(Color.White)
                    .focusScopePriority('ColumnScope1', FocusPriority.PRIOR)  // Focus when Column1 first gains focus.
                }
                Row({ space: 5 }) {
                  Button()
                    .width(80)
                    .height(40)
                    .fontColor(Color.White)
                  Button()
                    .width(80)
                    .height(40)
                    .fontColor(Color.White)
                }
              }.borderWidth(2).borderColor(Color.Green).borderStyle(BorderStyle.Dashed)
            }
            .focusScopeId('ColumnScope1')
            Column({ space: 5 }) {  // Labeled as Column2.
              TextInput({placeholder: 'input', text: this.inputValue})
                .onChange((value: string) => {
                  this.inputValue = value;
                })
                .width(156)
              Button('Group3')
                .width(165)
                .height(40)
                .fontColor(Color.White)
              Row({ space: 5 }) {
                Button()
                  .width(80)
                  .height(40)
                  .fontColor(Color.White)
                Button()
                  .width(80)
                  .height(40)
                  .fontColor(Color.White)
              }
              Button()
                .width(165)
                .height(40)
                .fontColor(Color.White)
                .focusScopePriority('ColumnScope2', FocusPriority.PREVIOUS)  // Focus when Column2 gains focus.
              Row({ space: 5 }) {
                Button()
                  .width(80)
                  .height(40)
                  .fontColor(Color.White)
                Button()
                  .width(80)
                  .height(40)
                  .fontColor(Color.White)
              }
              Button()
                .width(165)
                .height(40)
                .fontColor(Color.White)
              Row({ space: 5 }) {
                Button()
                  .width(80)
                  .height(40)
                  .fontColor(Color.White)
                Button()
                  .width(80)
                  .height(40)
                  .fontColor(Color.White)
              }
            }.borderWidth(2).borderColor(Color.Orange).borderStyle(BorderStyle.Dashed)
            .focusScopeId('ColumnScope2', true) // Column2 is a focus group.
          }.alignItems(VerticalAlign.Top)
        }

      }
      .width('100%')
      .height('100%')
      .padding({ left: 12, right: 12 })
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/cHsXPBWtT_ywkkTgWjQzbg/en-us_image_0000002828669149.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=F12A457042BB78DC85DA787F0ED1B3DF4DBC2573D8EF3F36189B0689E2AC7641)

The preceding example includes two steps:

- The TextInput component is part of a focus group. When the Tab key is pressed, the focus quickly moves out of the TextInput component to the next focusable element outside the group. Arrow keys can be used to move focus within the TextInput component.
- The two Column components on the left do not have a focus group set. Therefore, focus can only be traversed one by one with the Tab key.

In API version 14, you can use the new parameter **arrowStepOut** on a focus group to specify whether focus can move out of the group using arrow keys.

```
focusScopeId(id: string, isGroup?: boolean, arrowStepOut?: boolean)
```

```
@Entry
@Component
export struct FocusScopeIdExample {
  build() {
    NavDestination() {
      Column({ space: 20 }) {
        Column() {
          Button('Group1')
            .width(165)
            .height(40)
            .margin(5)
            .fontColor(Color.White)
          Row({ space: 5 }) {
            Button('Button1')
              .width(80)
              .height(40)
              .margin(5)
              .fontColor(Color.White)
            Button('Button2')
              .width(80)
              .height(40)
              .margin(5)
              .fontColor(Color.White)
          }
        }.focusScopeId('1', true, true)
        .borderWidth(2).borderColor(Color.Red).borderStyle(BorderStyle.Dashed)

        TextInput()
        Column() {
          Button('Group2')
            .width(165)
            .height(40)
            .margin(5)
            .fontColor(Color.White)
          Row({ space: 5 }) {
            Button('Button3')
              .width(80)
              .height(40)
              .margin(5)
              .fontColor(Color.White)
            Button('Button4')
              .width(80)
              .height(40)
              .margin(5)
              .fontColor(Color.White)
          }
        }.focusScopeId('2', true, false)
        .borderWidth(2).borderColor(Color.Green).borderStyle(BorderStyle.Dashed)

        TextInput()
      }.width('100%')
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/doDzRhGARpSdLdHJHULcwg/en-us_image_0000002800269266.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=44A9F55229DAC1ED77A9DE4073EF8081CCF2245FB727601E3231AC39416F7BDD)

The preceding example includes three steps:

- Group1 and Group2 are defined as focus groups using focusScopeId. After pressing the Tab key, the focus will quickly move out of the boxes of Group1 and Group2.
- Group1 is configured with arrowStepOut set to true, allowing focus to move out of the group using arrow keys. When focus is within Group1, arrow keys can be used to move focus to the TextInput component outside the group.
- Group2 is configured with arrowStepOut set to false, preventing focus from moving out of the group using arrow keys. When focus is within Group2, arrow keys cannot be used to move focus to the TextInput component outside the group.

The **TextInput** component has its own handling for arrow keys, so you cannot directly move focus out of it using arrow keys.

#### Focus and Key Events

When a component is in focus and has either an **onClick** or **TapGesture** event defined, pressing the **Enter** key or spacebar triggers the associated event callback.

- If the **onClick** or **TapGesture** event is triggered by pressing the **Enter** key or spacebar, the event does not bubble up by default. This means that the parent component's corresponding [key event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key) is not triggered synchronously.
- The key event (**onKeyEvent**) bubbles up by default, which means that it will also trigger the parent component's key event callback.
- If the component has both an **onClick** event and an **onKeyEvent**, pressing the **Enter** key or spacebar triggers both events.
- Since API version 18, the focused component responds to the **onClick** event only when the focus is active.

```
@Entry
@Component
export struct FocusOnclickExample {
  @State count: number = 0;
  @State name: string = 'Button';

  build() {
    NavDestination() {
      Column() {
        Button(this.name)
          .fontSize(30)
          .onClick(() => {
            this.count++;
            if (this.count % 2 === 0) {
              this.name = 'count is even number';
            } else {
              this.name = 'count is odd number';
            }
          }).height(60)
      }.height('100%').width('100%').justifyContent(FlexAlign.Center)
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/1e1UecT9SkK6E5L3j4cpOw/en-us_image_0000002800109328.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1AEA32094C670BE53917193F2198873D9D23E9016512ED57F8CB339ABDAFDB8)

#### Component Focusability

**Table 1** Focusability of basic components

| Basic Component | Focusable | Default Value of focusable |
| --- | --- | --- |
| [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer) | Yes | true |
| [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) | No | false |
| [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) | Yes | true |
| [CalendarPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-calendarpicker) | Yes | true |
| [Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) | No | false |
| [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox) | Yes | true |
| [CheckboxGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup) | Yes | true |
| [Circle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-circle) | No | false |
| [Component3D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-component3d) | No | false |
| [ContainerSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-containerspan) | No | false |
| [DataPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datapanel) | Yes | false |
| [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker) | Yes | true |
| [Divider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-divider) | Yes | false |
| [Ellipse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-ellipse) | No | false |
| [Gauge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge) | Yes | false |
| [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) | Yes | false |
| [ImageAnimator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imageanimator) | No | false |
| [ImageSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan) | No | false |
| [Indicator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-swiper-components-indicator) | Yes | true |
| [Line](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-line) | No | false |
| [LoadingProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-loadingprogress) | Yes | true |
| [Marquee](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-marquee) | No | false |
| [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu) | Yes | true |
| [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem) | Yes | true |
| [MenuItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitemgroup) | No | false |
| [MultiNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-multinavigation) | No | false |
| [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) | Yes | true |
| [NavRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navrouter) | No | false |
| [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination) | Yes | true |
| [Path](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-path) | No | false |
| [PatternLock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock) | Yes | true |
| [Polygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-polygon) | No | false |
| [Polyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-polyline) | No | false |
| [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress) | Yes | true |
| [QRCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-qrcode) | Yes | true |
| [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio) | Yes | true |
| [Rating](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-rating) | Yes | true |
| [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-rect) | No | false |
| [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) | Yes | true |
| [RichText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richtext) | No | false |
| [ScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar) | No | false |
| [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search) | Yes | true |
| [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select) | Yes | true |
| [Shape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-shape) | No | false |
| [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) | Yes | true |
| [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span) | No | false |
| [Stepper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-stepper) | Yes | true |
| [StepperItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-stepperitem) | Yes | true |
| [SymbolSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan) | No | false |
| [SymbolGlyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph) | No | false |
| [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) | Yes | false |
| [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea) | Yes | true |
| [TextClock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textclock) | No | false |
| [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) | Yes | true |
| [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker) | Yes | true |
| [TextTimer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-texttimer) | No | false |
| [TimePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker) | No | false |
| [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle) | Yes | true |
| [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) | Yes | false |

**Table 2** Focusability of container components

| Container Component | Focusable | Default Value of focusable |
| --- | --- | --- |
| [Badge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge) | No | false |
| [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) | Yes | true |
| [ColumnSplit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-columnsplit) | Yes | true |
| [Counter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-counter) | Yes | false |
| [EmbeddedComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component) | No | false |
| [Flex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex) | Yes | true |
| [FlowItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flowitem) | Yes | true |
| [FolderStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-folderstack) | Yes | true |
| [FormLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-formlink) | No | false |
| [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol) | Yes | true |
| [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) | Yes | true |
| [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) | Yes | true |
| [GridItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem) | Yes | true |
| [Hyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-hyperlink) | Yes | true |
| [LazyVGridLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazyvgridlayout) | No | false |
| [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) | Yes | true |
| [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem) | Yes | true |
| [ListItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitemgroup) | Yes | true |
| [Navigator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-navigator) | Yes | true |
| [Refresh](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh) | Yes | true |
| [RelativeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-relativecontainer) | No | false |
| [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) | Yes | true |
| [RowSplit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-rowsplit) | Yes | true |
| [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) | Yes | true |
| [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) | Yes | true |
| [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) | Yes | true |
| [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) | Yes | true |
| [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) | Yes | true |
| [TabContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent) | No | false |
| [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) | No | false |
| [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme) | Yes | true |

**Table 3** Focusability of media components

| Media Component | Focusable | Default Value of focusable |
| --- | --- | --- |
| [Video](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video) | Yes | true |

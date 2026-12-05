---
title: "Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-button
fileName: arkts-common-components-button
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Buttons and Selections"
updated: "2026-12-02 11:50:26"
---
# Button

The **Button** component is usually activated by user clicks to perform a specific action. It comes in four types: capsule, circle, normal, and rounded rectangle. When used as a container, the **Button** component accepts child components such as text and images. For details, see [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button).

#### Creating a Button

You can create a button using the following methods:

- Creating a button without child components using **label** and [ButtonOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonoptions)
  Take **type** and **stateEffect** in **ButtonOptions** as an example:
  ```
  Button(label?: ResourceStr, options?: { type?: ButtonType, stateEffect?: boolean })
  ```
  In this API, **label** indicates the button text, **type** indicates the button type, and **stateEffect** specifies whether to enable the click effect.
  ```
  Button('Ok', { type: ButtonType.Normal, stateEffect: true })
    .borderRadius(8)
    .backgroundColor(0x317aff)
    .width(90)
    .height(40)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Qn-_SL4qTcKboKqwq-NXoA/en-us_image_0000002800269150.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C5E29A182A567C8F9D2E933415C82C10E387C35B2690AD86BA8624D6337376F)
- Creating a button with child components using [ButtonOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonoptions)
  Take **type** and **stateEffect** in **ButtonOptions** as an example:
  ```
  Button(options?: {type?: ButtonType, stateEffect?: boolean})
  ```
  Only one child component is supported, which can be either a basic component or a container component.
  ```
  Button({ type: ButtonType.Normal, stateEffect: true }) {
    Row() {
      // Replace $r('app.media.loading') with the actual resource file.
      Image($r('app.media.loading')).width(20).height(40).margin({ left: 12 })
      Text('loading').fontSize(12).fontColor(0xffffff).margin({ left: 5, right: 12 })
    }.alignItems(VerticalAlign.Center)
  }.borderRadius(8).backgroundColor(0x317aff).width(90).height(40)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/vKrEVUhVTwuC8x7PvQhx7w/en-us_image_0000002800109212.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D12189FF74D5DEF0EB3DF4D9E30E05DCD0AB3F6FBEC34E149B3FA497731F47A)

#### Setting the Button Type

Buttons come in four types, set using the **type** parameter: Capsule, Circle, Normal, and ROUNDED_RECTANGLE.

- Capsule button (default type)
  Buttons of this type have rounded corners whose radius is automatically set to half of the button height. The rounded corners cannot be reset through the **borderRadius** attribute.
  ```
  Button('Disable', { type: ButtonType.Capsule, stateEffect: false })
    .backgroundColor(0x317aff)
    .width(90)
    .height(40)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/M6lvnhxoQMCFt3nv82UtKQ/en-us_image_0000002828549109.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E48FF886272C7AB33BFD0AEE20A2E8CF13A2DED564347E6E66368056CC0958E)
- Circle button
  Buttons of this type are round. The rounded corners cannot be reset through the **borderRadius** attribute.
  ```
  Button('Circle', { type: ButtonType.Circle, stateEffect: false })
    .backgroundColor(0x317aff)
    .width(90)
    .height(90)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/xy1YFgmGTN-oGrEjlE9vfQ/en-us_image_0000002828669035.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5AEA653F14CD462B253625F3D7C08FDCE806DE6ABB616BEDA1F90B71B1B76EA)
- Normal button
  Buttons of this type have a default corner radius of **0**. The rounded corners can be reset through the **borderRadius** attribute.
  ```
  Button('Ok', { type: ButtonType.Normal, stateEffect: true })
    .borderRadius(8)
    .backgroundColor(0x317aff)
    .width(90)
    .height(40)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/vs_N09puQMCrLJmZmV9DCw/en-us_image_0000002800269152.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=27B274F5DCE3E62BBA8378A3930EB723417E22997CC2C4A5FF5B8505D7AC4A35)
- Rounded rectangle button
  The rounded rectangle button has a default corner radius of 20 vp when [controlSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#controlsize11) is **NORMAL**, and 14 vp when [controlSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#controlsize11) is **SMALL**. You can define custom corner radius settings through **borderRadius**.
  ```
  Button('Disable', { type: ButtonType.ROUNDED_RECTANGLE, stateEffect: true })
    .backgroundColor(0x317aff)
    .width(90)
    .height(40)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/AwDEROneSd2Y3Osx4vwciA/en-us_image_0000002828549109.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=10DD7C26A5A59EF5E4B44198982282C933C85EB8F8EBEC523A6E341F6B959B49)

#### Setting Styles

- Setting the border radius
  You can use universal attributes to define the button styles. For example, you can use the **borderRadius** attribute to set the border radius.
  ```
  Button('circle border', { type: ButtonType.Normal })
    .borderRadius(20)
    .height(40)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/c6YkgpN-QyGuLbQHa2vjBA/en-us_image_0000002800109214.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=8500018E559ECF7F772BA7F976C006429A80A95047F78FAF284F85D93B534A21)
- Setting the text style
  Add text style attributes for the button.
  ```
  Button('font style', { type: ButtonType.Normal })
    .fontSize(20)
    .fontColor(Color.Pink)
    .fontWeight(800)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/CokGcQimTfWijTsDWK02Pg/en-us_image_0000002828549111.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EF0993DC4781AA41856E81D230F4672ABC72E74827920A5E528F1B7578A83C1)
- Setting the background color
  Add the **backgroundColor** attribute for the button.
  ```
  Button('background color').backgroundColor(0xF55A42)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/R5RTVETPQIe2NA_mGBujtw/en-us_image_0000002828669037.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D8D6A7FAC2B837A2CC83F5F8C62B5C07D7E7B01E308C6A3F08CF92F28D6008D)
- Assigning a function to the button
  For example, to create a delete button:
  ```
  Button({ type: ButtonType.Circle, stateEffect: true }) {
    // Replace $r('app.media.ic_public_delete_filled') with the actual resource file.
    Image($r('app.media.ic_public_delete_filled')).width(30).height(30)
  }.width(55).height(55).margin({ 'left': 20 }).backgroundColor(0xF55A42)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/SIzCpeFwSO63VPWdNM4HqQ/en-us_image_0000002800269154.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA5C7957486041865E2DEE9AE4504D507C1ED5C2763F1823E25FC04624CA02DD)

#### Adding Events

The **Button** component is usually used to trigger actions. You can bind the **onClick** event to the button to have it respond with custom behavior after being clicked.

```
Button('Ok', { type: ButtonType.Normal, stateEffect: true })
  .onClick(()=>{
    hilog.info(DOMAIN, 'testTag', 'Button onClick');
  }).margin(10)
```

#### Example

- Using the button for triggering actions
  You can use the button for any UI element that requires user-initiated actions. The button triggers the predefined event based on user interactions. For example, you can use a button in the **List** container to navigate to another page.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const DOMAIN = 0x0000;
  // xxx.ets
  @Entry
  @Component
  export struct ButtonCaseTouch {
    pathStack: NavPathStack = new NavPathStack();
  
    @Builder
    PageMap(name: string) {
      if (name === 'first_page') {
        pageOneTmp()
      } else if (name === 'second_page') {
        pageTwoTmp()
      } else if (name === 'third_page') {
        pageThreeTmp()
      }
    }
  
    build() {
      NavDestination() {
        Navigation(this.pathStack) {
          List({ space: 4 }) {
            ListItem() {
              Button('First').onClick(() => {
                this.pathStack.pushPath({ name: 'first_page' });
              })
                .width('100%')
            }
  
            ListItem() {
              Button('Second').onClick(() => {
                this.pathStack.pushPath({ name: 'second_page' });
              })
                .width('100%')
            }
  
            ListItem() {
              Button('Third').onClick(() => {
                this.pathStack.pushPath({ name: 'third_page' });
              })
                .width('100%')
            }
          }
          .listDirection(Axis.Vertical)
          .backgroundColor(0xDCDCDC).padding(20)
        }
        .mode(NavigationMode.Stack)
        .navDestination(this.PageMap)
      }
    }
  }
  
  // pageOne
  @Component
  export struct pageOneTmp {
    pathStack: NavPathStack = new NavPathStack();
  
    build() {
      NavDestination() {
        Column() {
          Text('first_page')
        }.width('100%').height('100%')
      }.title('pageOne')
      .onBackPressed(() => {
        const popDestinationInfo = this.pathStack.pop(); // Pop the top element out of the navigation stack.
        // Replace $r('app.string.return_value') with the actual resource file. In this example, the value in the resource file is "Return value."
        hilog.info(DOMAIN, 'testTag', 'pop' + $r('app.string.return_value') + JSON.stringify(popDestinationInfo));
        return true;
      })
      .onReady((context: NavDestinationContext) => {
        this.pathStack = context.pathStack;
      })
    }
  }
  
  // pageTwo
  @Component
  export struct pageTwoTmp {
    pathStack: NavPathStack = new NavPathStack();
  
    build() {
      NavDestination() {
        Column() {
          Text('second_page')
        }.width('100%').height('100%')
      }.title('pageTwo')
      .onBackPressed(() => {
        const popDestinationInfo = this.pathStack.pop(); // Pop the top element out of the navigation stack.
        // Replace $r('app.string.return_value') with the actual resource file. In this example, the value in the resource file is "Return value."
        hilog.info(DOMAIN, 'testTag', 'pop' + $r('app.string.return_value') + JSON.stringify(popDestinationInfo));
        return true;
      })
      .onReady((context: NavDestinationContext) => {
        this.pathStack = context.pathStack;
      })
    }
  }
  
  // pageThree
  @Component
  export struct pageThreeTmp {
    pathStack: NavPathStack = new NavPathStack();
  
    build() {
      NavDestination() {
        Column() {
          Text('third_page')
        }.width('100%').height('100%')
      }.title('pageThree')
      .onBackPressed(() => {
        const popDestinationInfo = this.pathStack.pop(); // Pop the top element out of the navigation stack.
        // Replace $r('app.string.return_value') with the actual resource file. In this example, the value of the resource file is "return value".
        hilog.info(DOMAIN, 'testTag', 'pop' + $r('app.string.return_value') + JSON.stringify(popDestinationInfo));
        return true;
      })
      .onReady((context: NavDestinationContext) => {
        this.pathStack = context.pathStack;
      })
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/nJMOEBmOSdamb-o4iqomaw/en-us_image_0000002800109216.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E130D01FC40F79D5788535DD73D9A80408BEDD8A8FCA2F9ACD2DF1DBAE676D1)
- Using the button for submitting forms
  On the user login/registration page, you can use a button to submit a login or registration request.
  ```
  // xxx.ets
  const DOMAIN = 0x0000;
  @Entry
  @Component
  export struct ButtonCaseLogin {
    build() {
      NavDestination() {
        Column() {
          TextInput({ placeholder: 'input your username' }).margin({ top: 20 })
          TextInput({ placeholder: 'input your password' }).type(InputType.Password).margin({ top: 20 })
          Button('Register').width(300).margin({ top: 20 })
            .onClick(() => {
              // Operation
            })
          // ···
        }.padding(20)
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/uKQs-K8nSDilIg2QCp6knw/en-us_image_0000002828549113.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=406E5C9D106E9E1BDABCD3D503A3D51F28049DE6A832FA1D716E3174C797D3A7)
- Configuring the button to float
  The button can remain floating when the user swipes on the screen.
  ```
  // xxx.ets
  @Entry
  @Component
  export struct HoverButtonExample {
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
    build() {
      NavDestination() {
        Stack() {
          List({ space: 20, initialIndex: 0 }) {
            ForEach(this.arr, (item: number) => {
              ListItem() {
                Text('' + item)
                  .width('100%')
                  .height(100)
                  .fontSize(16)
                  .textAlign(TextAlign.Center)
                  .borderRadius(10)
                  .backgroundColor(0xFFFFFF)
              }
            }, (item: number) => item.toString())
          }.width('90%')
  
          Button() {
            // Replace $r('app.media.ic_public_add') with the actual resource file.
            Image($r('app.media.ic_public_add'))
              .width(50)
              .height(50)
          }
          .width(60)
          .height(60)
          .position({ x: '80%', y: 600 })
          .shadow({ radius: 10 })
          .onClick(() => {
            // Operation
          })
        }
        .width('100%')
        .height('100%')
        .backgroundColor(0xDCDCDC)
        .padding({ top: 5 })
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/YowYxbMtSu2qyN6wKMjnMg/en-us_image_0000002828669039.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A537B81D471E1F04A57EA7FC3DF7DB0774AFDB8AF4E1EFB5BF6C4A114FEECE6)

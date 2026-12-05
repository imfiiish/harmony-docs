---
title: "Text Input (TextInput/TextArea/Search)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-text-input
fileName: arkts-common-components-text-input
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Text"
updated: "2026-12-02 11:50:43"
---
# Text Input (TextInput/TextArea/Search)

TextInput and TextArea are input box components used to respond to user input, such as input in comment sections, chat boxes, and forms. They can also be combined with other components to build functional pages, for example, login and registration pages. For details, see the API documentation for [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) and [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea). Search is a special input box component called a search box, which includes a search icon in its default style. For details, see the API documentation for [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search).

Only plain text styles are supported. To implement rich text styles, use the [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) component.

#### Creating an Input Box

TextInput is a single-line input box, TextArea is a multiline input box, and Search is a search box. You can create these components using the following APIs.

```
TextInput(value?:{placeholder?: ResourceStr, text?: ResourceStr, controller?: TextInputController})
```

```
TextArea(value?:{placeholder?: ResourceStr, text?: ResourceStr, controller?: TextAreaController})
```

```
Search(options?:{placeholder?: ResourceStr, value?: ResourceStr, controller?: SearchController, icon?: string})
```

- A single-line input box.
  ```
  TextInput()
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/gBZYvE0uTFiYqgNMQTjfhQ/en-us_image_0000002828549021.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AAA822B742925E206620C5A733D5F630B0BF2CDC91FA77B278B6B7FC7638FEF)
- A multiline input box.
  ```
  TextArea()
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/d_93K48qQ2eWf7P0T-mM2g/en-us_image_0000002828668949.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=295EDEF2E332E867AB751B7D4AA0CD20B72EB194CF039099BF62DBBEAFE439E0)
- A multiline input box. Text automatically wraps when it exceeds one line.
  ```
  /*Replace $r('app.string.CreatTextInput_textContent') with the actual resource file. In this example, the value of the resource file is
   * "I am TextArea I am TextArea I am TextArea I am TextArea"
   */
  TextArea({ text: $r('app.string.CreatTextInput_textContent') })
    .width(300)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/-qVCAzEtRKKrJJyMgMD7kw/en-us_image_0000002800269066.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D6707F54CD032D7024BB106C879552D90B6DF3A1D14C6BBCB5ADC3F3349A760)
- Search box.
  ```
  Search()
    // Replace $r('app.string.Creat_TextInput_Content') with the actual resource file. In this example, the value of the resource file is "Search".
    .searchButton($r('app.string.Creat_TextInput_Content'))
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/zwn75Q_sT7mPJZ2j5LFISQ/en-us_image_0000002800109128.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=79FD5AC0DEED1D3283B12B0CE71E675669987D1276BEA5ECFDBE2D6F4A3720B5)

#### Setting the Input Box Type

TextInput, TextArea, and Search all support setting the input box type through the type attribute, but the enum values vary slightly across components. The following uses the single-line input box as an example.

TextInput supports the following types: Normal (basic input mode), Password (password input mode), Email (email address input mode), Number (pure number input mode), PhoneNumber (phone number input mode), USER_NAME (username input mode), NEW_PASSWORD (new password input mode), NUMBER_PASSWORD (pure number password input mode), NUMBER_DECIMAL (decimal number input mode), and URL (URL input mode). Set the type through the [type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#type) attribute:

#### Basic Input Mode (Default Type)

```
TextInput()
  .type(InputType.Normal)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/qTUTV9DhS8eoRx4Ei-whTg/en-us_image_0000002828549023.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CBCE0AA26481DAF6C8612CAC5AD4BD8D227EC8E1019FE8877F3046755F9FC9E)

#### Password Mode

This includes the Password password input mode, NUMBER_PASSWORD numeric password mode, and NEW_PASSWORD new password input mode.

The following example shows an input box in Password password input mode.

```
TextInput()
  .type(InputType.Password)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/tjJXiNQ-TdSvOYAuBacXiQ/en-us_image_0000002828668951.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A943AC65DA76661F4409E887B4060BC9C34C91CC487C0A8FE254029479AAD533)

#### Email Address Input Mode

In email address input mode, the input box can contain only one @ symbol.

```
TextInput()
  .type(InputType.Email)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/i_SVpo6vQHaKG-_HTUhS9w/en-us_image_0000002800269068.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=27A477BA1CCFEC11573DA9376AEB45BC5CFA165AB305C9F3F5BC482F75E057B5)

#### Pure Number Input Mode

In the Pure Number Input Mode, the input box accepts only digits [0-9].

```
TextInput()
  .type(InputType.Number)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/pfnIHH1ASHyv4nPMdxhikQ/en-us_image_0000002800109130.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=4541FD9A57CBBFE023998DDBC398E333AC52052B0513DF90633AD10ED2D0DAFF)

#### Phone Number Input Mode

In Phone Number Input Mode, the input box supports digits, spaces, +, -, *, #, (, and ), with no length limit.

```
TextInput()
  .type(InputType.PhoneNumber)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/PagpbLJSRCCnoE6I9Ti5KQ/en-us_image_0000002828549025.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=722E050CF6CF43337DE1E900721C2CEB8AEAC1498AD3C107563056477526B675)

#### Decimal Number Input Mode

An input box in decimal number input mode accepts only digits [0-9] and a decimal point, and only one decimal point is allowed.

```
TextInput()
  .type(InputType.NUMBER_DECIMAL)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/fPMBADqOSKGNoEW4ywzGig/en-us_image_0000002828668953.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBEFF02E61B59BD567FA6A70CE085AAE0EE6CB684F8CBAF8DCB6BDA86D28AFBC)

#### Input Mode with URL

The input mode with URL has no special restrictions.

```
TextInput()
  .type(InputType.URL)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/YEQydyCYR9yzl3H3FnbxLg/en-us_image_0000002800269070.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=00CB9893C4B5C00012D25FE631D4673EEFB772FC97F880782DBE4A92EB73E613)

#### Setting Multi-State Styles for Input Boxes

TextInput and TextArea support multi-state styles for input boxes, which can be configured through the [style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#style10) attribute. The following uses the multiline input box TextArea as an example.

TextArea offers the following two types: the default style, with the parameter value TextContentStyle.DEFAULT; and inline mode, also known as inline input style, with the parameter value TextContentStyle.INLINE.

#### Default Style

For an input box with the default style, there is no visual difference between the editing state and the non-editing state.

```
TextArea()
  .style(TextContentStyle.DEFAULT)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/ZUrQGBYYSPiKJ8yyjTqnJw/en-us_image_0000002800109132.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=03EA2EB838030D0A979515C623EB338964A3057688D01B9A0ACA3711CB11B752)

#### Inline Mode

Inline mode, also known as inline input style. In inline mode, the input box has clearly distinct styles between the editing state and the non-editing state.

```
TextArea()
  .style(TextContentStyle.INLINE)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/y6Z3LGU4T3KutyMv-tFwCw/en-us_image_0000002828549027.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E16B453EA12D26CC25DB4249E3B7DBAE73913BEC4CAA9E21CF088E88385C9962)

#### Setting Styles

- Set the placeholder text.
  ```
  // Replace $r('app.string.i_am_placeholder') with the actual resource file. In this example, the value of the resource file is 'I am placeholder text'.
  TextInput({ placeholder: $r('app.string.i_am_placeholder') })
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/lPBWkdowSOaF0cILHaWB9w/en-us_image_0000002828668955.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=34C1131DC413CC96F64D09BCB05501A39D59DB4D69A25CDEE7D8279B672EA5B7)
- Set the current text content of the input box.
  ```
  TextInput({
    // Replace $r('app.string.i_am_placeholder') with the actual resource file. In this example, the value of this resource file is "I am placeholder text".
    placeholder: $r('app.string.i_am_placeholder'),
    // Replace $r('app.string.i_am_current_text_content') with the actual resource file. In this example, the value of this resource file is "I am the current text content".
    text: $r('app.string.i_am_current_text_content')
  })
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/faolo_nJSTevkO4OqOl0Ig/en-us_image_0000002800269072.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=52D1BE6D6ADEEC1781040611D824ADD9C544D2486E58AA71F3EC8C2E1285AAB9)
- Add backgroundColor to change the background color of the input box.
  ```
  TextInput({
    // Replace $r('app.string.i_am_placeholder') with the actual resource file. In this example, the value of the resource file is "I am placeholder text."
    placeholder: $r('app.string.i_am_placeholder'),
    // Replace $r('app.string.i_am_current_text_content') with the actual resource file. In this example, the value of the resource file is "I am current text content."
    text: $r('app.string.i_am_current_text_content')
  })
    .backgroundColor(Color.Pink)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/MkN8t_FrS8a2Mbbfg4_r2A/en-us_image_0000002800109134.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=27DE7F30AB3A0A67AACFF6DE6FEA74DD36765ECBDB74A0A1C7DA84F37896D019)
  Richer styles can be implemented in combination with [general attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes).

#### Adding Events

Text boxes are primarily used to obtain user input and process the information into data for uploading. Binding the [onChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onchange) event allows you to obtain the changed text content in the input box. Binding the [onSubmit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onsubmit) event allows you to obtain the text submitted via the Enter key. Binding the [onTextSelectionChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#ontextselectionchange10) event allows you to obtain the position of the selection handles or the cursor position during editing. You can also use general events for corresponding interactive operations.

In password mode, when setting the [showPassword](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#showpassword12) attribute, you are advised to add state synchronization in the [onSecurityStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onsecuritystatechange12) callback. For details, see the following example.

The [onWillInsert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onwillinsert12), [onDidInsert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#ondidinsert12), [onWillDelete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onwilldelete12), and [onDidDelete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#ondiddelete12) callbacks are supported only in system input method scenarios.

The callback timing of [onWillChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onwillchange15) is later than [onWillInsert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onwillinsert12) and [onWillDelete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onwilldelete12), and earlier than [onDidInsert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#ondidinsert12) and [onDidDelete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#ondiddelete12).

```
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG = '[Sample_Textcomponent]';
const DOMAIN = 0xF811;
const BUNDLE = 'Textcomponent_';

@Entry
@Component
struct TextInputEventAdd {
  @State text: string = '';
  @State textStr1: string = '';
  @State textStr2: string = '';
  @State textStr3: string = '';
  @State textStr4: string = '';
  @State textStr5: string = '';
  @State textStr6: string = '';
  @State textStr7: string = '';
  @State textStr8: string = '';
  @State textStr9: string = '';
  @State passwordState: boolean = false;
  controller: TextInputController = new TextInputController();

  build() {
    Row() {
      Column() {
        Text(`${this.textStr1}\n${this.textStr2}\n${this.textStr3}
          \n${this.textStr4}\n${this.textStr5}\n${this.textStr6}
          \n${this.textStr7}\n${this.textStr8}\n${this.textStr9}`)
          .fontSize(20)
        TextInput({ text: this.text, placeholder: 'input your word...', controller: this.controller })
          .type(InputType.Password)
          .showPassword(this.passwordState)
          .onChange((value: string) => {
            // Triggered when the text content changes.
            hilog.info(DOMAIN, TAG, BUNDLE + 'onChange is triggering: ' + value);
            this.textStr1 = `onChange is triggering: ${value}`;
          })
          .onSubmit((enterKey: EnterKeyType, event: SubmitEvent) => {
            // Triggered when the Enter key on the input method is pressed.
            hilog.info(DOMAIN, TAG, BUNDLE + 'onSubmit is triggering: ' + enterKey + event.text);
            this.textStr2 = `onSubmit is triggering: ${enterKey} ${event.text}`;
          })
          .onTextSelectionChange((selectionStart: number, selectionEnd: number) => {
            // Triggered when the text selection position changes or the cursor position changes in editing state.
            hilog.info(DOMAIN, TAG, BUNDLE + 'onTextSelectionChange is triggering: ' + selectionStart + selectionEnd);
            this.textStr3 = `onTextSelectionChange is triggering: ${selectionStart} ${selectionEnd}`;
          })
          .onSecurityStateChange((isShowPassword: boolean) => {
            // Triggered when the password visibility state toggles.
            hilog.info(DOMAIN, TAG, BUNDLE + 'onSecurityStateChange is triggering: ' + isShowPassword);
            this.passwordState = isShowPassword;
            this.textStr4 = `onSecurityStateChange is triggering: ${isShowPassword}`;
          })
          .onWillInsert((info: InsertValue) => {
            // Triggered before text is about to be inserted.
            hilog.info(DOMAIN, TAG, BUNDLE + 'onWillInsert is triggering: ' + info.insertValue + info.insertOffset);
            this.textStr5 = `onWillInsert is triggering: ${info.insertValue} ${info.insertOffset}`;
            return true;
          })
          .onDidInsert((info: InsertValue) => {
            // Triggered when input is completed.
            hilog.info(DOMAIN, TAG, BUNDLE + 'onDidInsert is triggering: ' + info.insertValue + info.insertOffset);
            this.textStr6 = `onDidInsert is triggering: ${info.insertValue} ${info.insertOffset}`;
          })
          .onWillDelete((info: DeleteValue) => {
            // Triggered when deletion is about to occur.
            hilog.info(DOMAIN, TAG, BUNDLE + 'onWillDelete is triggering: ' + info.deleteValue + info.deleteOffset);
            this.textStr7 = `onWillDelete is triggering: ${info.deleteValue} ${info.deleteOffset}`;
            return true;
          })
          .onDidDelete((info: DeleteValue) => {
            // Triggered when deletion is completed.
            hilog.info(DOMAIN, TAG, BUNDLE + 'onDidDelete is triggering: ' + info.deleteValue + info.deleteOffset);
            this.textStr8 = `onDidDelete is triggering: ${info.deleteValue} ${info.deleteOffset}`;
          })
          .onFocus(() => {
            // Binds a universal event. Triggered when the input box gains focus.
            hilog.info(DOMAIN, TAG, BUNDLE + 'onFocus is triggering');
            this.textStr9 = `onFocus is triggering`;
          })
      }.width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/qCos-tJZSDaaRF9bZPoEKw/en-us_image_0000002828549029.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=390FB34426225E84BEA48275FDCA100DC8EF0D62EBA5AFE2C0EEE4BF30975DF7)

#### Selection Menu

When text in the input box is selected, a menu containing cut, copy, translate, and share options appears.

TextInput:

```
// Replace $r('app.string.show_selected_menu') with an actual resource file. In this example, the value of the resource file is "This is a piece of text used to demonstrate the selection menu."
TextInput({ text: $r('app.string.show_selected_menu') })
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/nTwCS4sbSE-7t1iv53pxHg/en-us_image_0000002828668957.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=915951B244DEBBE45D51E936FBE9AA4BB8F4AE0EB9A9D6D248D35DD68CD4CB4F)

TextArea:

```
// Replace $r('app.string.show_selected_menu') with the actual resource file. In this example, the resource file value is "This is a piece of text used to demonstrate the selection menu".
TextArea({ text: $r('app.string.show_selected_menu') })
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/ggA1hiH0QBGjDfR8F7PP9w/en-us_image_0000002800269074.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=90B8034AB3C997CF7E378C32D7D6E90444EF3C8127F218D02233B6E87CF2E422)

#### Disabling System Service Menu Items

Starting from API version 20, you can use the [disableSystemServiceMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablesystemservicemenuitems20) method to hide all system service menu items in the text selection menu. For details, see the API reference for [disableSystemServiceMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablesystemservicemenuitems20). The following example is only one part of a complete sample project. To avoid affecting other page examples in the project, system service menus are disabled and restored only in the page's **aboutToAppear** and **aboutToDisappear** lifecycle callbacks. In actual scenarios, you can choose other timing, such as [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) and [onDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#ondestroy) of [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability).

```
import { TextMenuController } from '@kit.ArkUI';

@Entry
@Component
struct DisableSystemServiceMenuItem {
  aboutToAppear(): void {
    // Disable all system service menu items.
    TextMenuController.disableSystemServiceMenuItems(true)
  }

  aboutToDisappear(): void {
    // Restore system service menu items when the page disappears.
    TextMenuController.disableSystemServiceMenuItems(false)
  }

  build() {
    Row() {
      Column() {
        // Replace $r('app.string.ProhibitSelectMenu_content') with the actual resource file. In this example, the value of the resource file is "This is a TextInput. Long press to show the text selection menu."
        TextInput({ text: $r('app.string.ProhibitSelectMenu_content') })
          .height(60)
          .fontStyle(FontStyle.Italic)
          .fontWeight(FontWeight.Bold)
          .textAlign(TextAlign.Center)
          .caretStyle({ width: '4vp' })
          .editMenuOptions({
            onCreateMenu: (menuItems: Array<TextMenuItem>) => {
              // menuItems does not include blocked system menu items.
              return menuItems
            },
            onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
              return false
            }
          })
      }.width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/a4aB24MKRqugYrZQip2AHA/en-us_image_0000002800109136.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=77DD96773B2224FC6286E8479657C5EAF40158F64883E690EA2FAEF202401E99)

Since API version 20, you can use the [disableMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablemenuitems20) method to disable specified system service menu items in the text selection menu. For details, see the API description of [disableMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablemenuitems20). The following example is only one part of a complete sample project. To avoid affecting other page samples in the project, system service menu items are disabled and restored only in the page's **aboutToAppear** and **aboutToDisappear** lifecycle callbacks. In actual scenarios, you can choose other timing, such as [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) and [onDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#ondestroy) of [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability).

```
import { TextMenuController } from '@kit.ArkUI';

@Entry
@Component
struct DisableMenuItem {
  aboutToAppear(): void {
    // Disable Search, Translate, and AI Writer.
    TextMenuController.disableMenuItems([TextMenuItemId.SEARCH, TextMenuItemId.TRANSLATE, TextMenuItemId.AI_WRITER])
  }

  aboutToDisappear(): void {
    // Restore the system service menu items when the page disappears.
    TextMenuController.disableMenuItems([])
  }

  build() {
    Row() {
      Column() {
        // Replace $r('app.string.ProhibitSelectMenu_content') with the actual resource file. In this example, the value of the resource file is "This is a TextInput. Long press to show the text selection menu."
        TextInput({ text: $r('app.string.ProhibitSelectMenu_content') })
          .height(60)
          .fontStyle(FontStyle.Italic)
          .fontWeight(FontWeight.Bold)
          .textAlign(TextAlign.Center)
          .caretStyle({ width: '4vp' })
          .editMenuOptions({
            onCreateMenu: (menuItems: Array<TextMenuItem>) => {
              // menuItems does not include Search, Translate, and AI Writer.
              return menuItems;
            },
            onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
              return false
            }
          })
      }.width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/I2NP0fiRSI6UgFDDHRJ0ZA/en-us_image_0000002828549031.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=4199F5FFC8FBC87B589951CB21FCEF2AAE7C0D1852490D8B35A2DF452AE70EBA)

#### Auto-Fill

The input box can set the auto-fill type through the [contentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#contenttype12) attribute.

For supported types, see [ContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#contenttype12).

```
// Replace `$r('app.string.Auto_Fill_PlaceHolder')` with the actual resource file. In this example, the value of the resource file is "Enter your email...".
TextInput({ placeholder: $r('app.string.Auto_Fill_PlaceHolder') })
  .width('95%')
  .height(40)
  .margin(20)
  .contentType(ContentType.EMAIL_ADDRESS)
```

#### Setting Attributes

- Set the ellipsis attribute.
  The input box can set the ellipsis position through the [ellipsisMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#ellipsismode18) attribute.
  The ellipsisMode attribute must be used together with the [textOverflow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#textoverflow12) attribute set to TextOverflow.Ellipsis. Setting ellipsisMode alone does not take effect.
  ```
  // Replace $r('app.string.Set_Omission_Property_textContent') with the actual resource file. In this example, the value of the resource file is "This is a piece of text used to demonstrate the ellipsis mode".
  TextInput({ text: $r('app.string.Set_Omission_Property_textContent') })
    .textOverflow(TextOverflow.Ellipsis)
    .ellipsisMode(EllipsisMode.END)
    .style(TextInputStyle.Inline)
    .fontSize(30)
    .margin(30)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/sfrTixtuRtip86imzctuig/en-us_image_0000002828668959.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=613913F777A4C4AEE4BB38AEA17A829D22B2289CC7EA16251F0166C3DB90081F)
- Set text stroke attributes.
  Starting from API version 20, the input box supports setting the text stroke width and color through the [strokeWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#strokewidth20) and [strokeColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#strokecolor20) attributes.
  ```
  TextInput({ text: 'Text with stroke' })
    .width('100%')
    .height(60)
    .borderWidth(1)
    .fontSize(40)
    .strokeWidth(LengthMetrics.px(3.0))
    .strokeColor(Color.Red)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/XuW4hRa-TB2G5wRzUXhjvQ/en-us_image_0000002800269076.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE9BE68D551C9E8E1F57B9FAB197BEAF51C82A4280301EDC66D493B2F5F8964E)

#### Setting Text Line Spacing

Starting from API version 20, you can set the text line spacing via [lineSpacing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#linespacing20). When [LineSpacingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#linespacingoptions20) is not configured, line spacing is applied by default above the first line and below the last line. When onlyBetweenLines is set to true, line spacing applies only between lines, with no extra spacing above the first line.

```
TextArea({
  text: 'The line spacing of this TextArea is set to 20_px, and the spacing is effective only between the lines.'
})
  .fontSize(22)
  .lineSpacing(LengthMetrics.px(20), { onlyBetweenLines: true })
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/X68c1HzHRbqB9rRAQmuy1g/en-us_image_0000002800109138.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C776B2046F865742CC5EEC28991186E9FED3C5A3E7AA4C1EEDB0C0122182ED2)

#### Keyboard Avoidance

After the keyboard is raised, keyboard avoidance takes effect for scrollable container components only when switching between landscape and portrait modes. If you want keyboard avoidance to also take effect for non-scrollable container components, nest them inside a scrollable container component, such as [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), or [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid).

```
@Entry
@Component
struct KeyboardAvoid {
  placeHolderArr: string[] = ['1', '2', '3', '4', '5', '6', '7'];

  build() {
    Scroll() {
      Column() {
        ForEach(this.placeHolderArr, (placeholder: string) => {
          TextInput({ placeholder: 'TextInput ' + placeholder })
            .margin(30)
            // ···
        })
      }
    }
    .height('100%')
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/UrAm4-RGQoCmx2LugOzEig/en-us_image_0000002828549033.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BD3211C8FF4A06E5DA4111614260B04175CA665D4C6717A50B5809983FF98F7)

#### Cursor Avoidance

The OFFSET and RESIZE modes in the [keyBoardAvoidMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-e#keyboardavoidmode11) enumeration do not support secondary avoidance after the keyboard is raised. If you want the cursor position to trigger secondary avoidance after being changed by a tap or through an API, consider using OFFSET_WITH_CARET and RESIZE_CARET to replace the original OFFSET and RESIZE modes.

For scrollable containers, RESIZE_WITH_CARET is recommended; for non-scrollable containers, OFFSET_WITH_CARET should be used.

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { window } from '@kit.ArkUI';
import { KeyboardAvoidMode } from '@kit.ArkUI';
```

```
// Used in UIAbility
onWindowStageCreate(windowStage: window.WindowStage): void {
  // Main window is created, set main page for this ability
  hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');

  windowStage.loadContent('pages/Index', (err, data) => {
    windowStage.getMainWindowSync().getUIContext().getKeyboardAvoidMode();
    windowStage.getMainWindowSync().getUIContext().setKeyboardAvoidMode(KeyboardAvoidMode.OFFSET_WITH_CARET);
    if (err.code) {
      hilog.error(0x0000, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err) ?? '');
      return;
    }
    hilog.info(0x0000, 'testTag', 'Succeeded in loading the content. Data: %{public}s', JSON.stringify(data) ?? '');
  });
}
```

```
@Entry
@Component
struct CursorAvoid {
  @State caretPosition: number = 600;
  areaController: TextAreaController = new TextAreaController();
  text = 'Most of us compare ourselves with anyone we think is happier — a relative, someone we know a lot,' +
    ' or someone we hardly know. As a result, what we do remember is anything that makes others happy, ' +
    'anything that makes ourselves unhappy,' +
    ' totally forgetting that there is something happy in our own life.\
    So the best way to destroy happiness is to look at something and focus on even the smallest flaw. ' +
    'It is the smallest flaw that would make us complain. And it is the complaint that leads to us becoming unhappy.\
    If one chooses to be happy, he will be blessed; if he chooses to be unhappy, he will be cursed. ' +
    'Happiness is just what you think will make you happy.' +
    'Most of us compare ourselves with anyone we think is happier — a relative, someone we know a lot, ' +
    'or someone we hardly know. As a result, what we do remember is anything that makes others happy, ' +
    'anything that makes ourselves unhappy, totally forgetting that there is something happy in our own life.\
  ';

  build() {
    Scroll() {
      Column() {
        Row() {
          Button('CaretPosition++: ' + this.caretPosition).onClick(() => {
            this.caretPosition += 1;
          }).fontSize(10)
          Button('CaretPosition--: ' + this.caretPosition).onClick(() => {
            this.caretPosition -= 1;
          }).fontSize(10)
          Button('SetCaretPosition: ').onClick(() => {
            this.areaController.caretPosition(this.caretPosition);
          }).fontSize(10)
        }

        TextArea({ text: this.text, controller: this.areaController })
          .width('100%')
          .fontSize('20fp')
      }
    }.width('100%').height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/FeMWDi7nRY2EFLjusE_oSA/en-us_image_0000002828668961.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD8BA61485298DE341F79AA371086AEF29336512BC5834065A2ABD8B2FAF6D1A)

#### FAQs

#### How to Set the Minimum Number of Displayed Lines for TextArea and Auto-Adjust Height

**Problem**

Set the initial height of TextArea to control the minimum number of displayed text lines. When the input text exceeds the initial height, the height of TextArea adjusts automatically.

**Solution**

Set [minLines](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#minlines20) (starting from API version 20), or set height to "auto" and use [constraintSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#constraintsize) to calculate the height manually.

```
import { MeasureUtils } from '@kit.ArkUI';

@Entry
@Component
struct TextExample {
  private textAreaPadding = 12;
  private setMaxLines = 3;
  private resourceManager = this.getUIContext().getHostContext()?.resourceManager;
  // Configure a resource with the name 'NormalQuestion_change' and a non-empty string value in the resources\base\element\string.json file.
  private changeText = this.resourceManager?.getStringByNameSync('NormalQuestion_change') as string;
  @State fullText: string = this.changeText;
  @State originText: string = this.changeText;
  @State uiContext: UIContext = this.getUIContext();
  @State uiContextMeasure: MeasureUtils = this.uiContext.getMeasureUtils();
  textSize: SizeOptions = this.uiContextMeasure.measureTextSize({
    textContent: this.originText,
    fontSize: 18
  });

  build() {
    Column() {
      TextArea({ text: 'minLines: ' + this.fullText })
        .fontSize(18)
        .width(300)
        .minLines(3)

      Blank(50)

      TextArea({ text: 'constraintSize: ' + this.fullText })
        .fontSize(18)
        .padding({ top: this.textAreaPadding, bottom: this.textAreaPadding })
        .width(300)
        .height('auto')
        .constraintSize({
          // Calculate the height in combination with padding, and set it to display at least this.setMaxLines lines of text.
          // If accessibility font scaling is involved, monitor and adjust the height.
          minHeight: this.textAreaPadding * 2 +
            this.setMaxLines * this.getUIContext().px2vp(Number(this.textSize.height))
        })

      Blank(50)
      // Replace $r('app.string.NormalQuestion_AddInput') with the actual resource file. In this example, the value of the resource file is "Add Input".
      Button($r('app.string.NormalQuestion_AddInput'))
        .onClick(() => {
          this.fullText += this.changeText;
        })
    }
    .justifyContent(FlexAlign.Center)
    .width('100%')
    .padding({ top: 30 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/87w3HvplQxidH-jwMirvQA/en-us_image_0000002800269078.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=18AEE02BFB7A51830115B87C7DE46AD1BE36785BABC12F070BCFE3CA2BD020E7)

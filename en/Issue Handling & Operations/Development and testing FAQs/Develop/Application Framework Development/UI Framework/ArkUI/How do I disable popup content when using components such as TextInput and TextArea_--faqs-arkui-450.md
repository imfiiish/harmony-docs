---
title: "How do I disable popup content when using components such as TextInput and TextArea?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-450
fileName: faqs-arkui-450
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# How do I disable popup content when using components such as TextInput and TextArea?

**Question**

When using text input components such as **TextInput** and **TextArea**, the system generates editing options by default, such as **Photo input** and **Select all**. How do I hide such content?

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/5XuOcVJrQ5y8rRRgD4KwIg/en-us_image_0000002414012249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130713Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE23B869FAD7CE71FEAAF004D1D6537689C81AF72113F7800B8A3CA287E3A586)

**Solution**

Solution 1: Disable menu options of [editMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#editmenuoptions12).

1. For example, define the onCreateMenu method and use the filter function to remove the paste option from the Array.
2. Use the onCreateMenu method to initialize editMenu in the editMenuOptions attribute.

The sample code is as follows:

```
@Entry
@Component
struct TextAreaExample {
  @State text: string = 'TextArea editMenuOptions';

  onCreateMenu(menuItems: Array<TextMenuItem>) {
    menuItems = menuItems.filter((item) => item.content !== 'Photo Input'); // Can also choose to disable other menu options such as "Aelect All".
    return menuItems;
  }

  build() {
    Column() {
      TextArea({ text: this.text })
        .width('95%')
        .height(56)
        .editMenuOptions({
          onCreateMenu: this.onCreateMenu,
          onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
            return false; // Return false, execute custom logic first, then execute system logic
          }
        })
        .margin({ top: 100 })
    }
    .width('90%')
    .margin('5%')
  }
}
```

Demo

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/kioeiNQSRaC3qBJxCWbhAQ/en-us_image_0000002414026269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130713Z&HW-CC-Expire=31536000000&HW-CC-Sign=261716B7E85C41BACB4040989CE8D20A06F939C7AC1DC816D3D61FF5FEE913A1)

Solution 2: If you want to hide all popups on the component, including **Copy**, **Paste**, **Select All**, and **Photo Input**, you can use the **selectionMenuHidden** attribute to hide the system text selection menu. The sample code is as follows:

```
@Entry
@Component
struct Index {
  @State message: string = '';

  build() {
    Column() {
      Text(`The input content:${this.message}`)
        .margin({
          top: 100,
          bottom: 30
        })
      TextInput({ placeholder: 'Please enter the content' })
        .borderRadius(0)
        .onChange((value: string) => {
          this.message = value;
        })
        .selectionMenuHidden(true)
    }
    .width('100%')
    .height('100%')
  }
}
```

Solution 3: If you need to customize the menu, intercept the default menu and use the customized one using **bindContextMenu**. For details, see [Displaying a Menu with a Custom Preview on Long Press](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#example-6-displaying-a-menu-with-a-custom-preview-on-long-press).

**Reference**

[Setting Custom Menu Extensions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#example-14-setting-custom-menu-extensions)

[editMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#editmenuoptions12)

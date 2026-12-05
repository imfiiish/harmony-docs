---
title: "@ohos.arkui.theme (Theme)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme
fileName: js-apis-arkui-theme
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:58:14"
---
# @ohos.arkui.theme (Theme)

You can define a custom theme to apply to components in your application.

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { Theme, ThemeControl, CustomColors, Colors, CustomTheme, CustomDarkColors } from '@kit.ArkUI';
```

#### Theme

Defines the **Theme** object in use, which can be obtained through [onWillApplyTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| colors | [Colors](#colors) | No | No | Color resources of the theme. |

#### Colors

Defines the color resources of a theme.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

For details about the components corresponding to the colors, see [Font Color and Icon Color](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/color-0000001776857164#section137153164914).

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| brand | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Brand color. When the non-[Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) type in [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) is used to set the color, the default values of **backgroundEmphasize**, **compBackgroundEmphasize**, **compEmphasizeSecondary**, **compEmphasizeTertiary**, **interactiveFocus**, and **interactiveSelect** change according to the mapping. For details, see the description of the corresponding color attributes. **Affected components**: [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) and [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search) **Atomic service API**: This API can be used in atomic services since API version 12. |
| primary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Primary color. The default value is **undefined**, indicating that the primary color does not take effect. Since API version 26.0.0, when the non-[Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) type in [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) is used to set the color, the default values of **fontPrimary**, **fontSecondary**, **fontTertiary**, **fontFourth**, **iconPrimary**, **iconSecondary**, **iconTertiary**, and **iconFourth** change with the mapping. For details, see the description of the corresponding color attributes. **Affected components**: N/A **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| onPrimary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Emphasis color. The default value is **undefined**, indicating that the emphasis color does not take effect. Since API version 26.0.0, when the non-[Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) type in [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) is used to set the color, the default values of **fontOnPrimary**, **fontOnSecondary**, **fontOnTertiary**, **fontOnFourth**, **iconOnPrimary**, **iconOnSecondary**, **iconOnTertiary**, and **iconOnFourth** change with the mapping. For details, see the description of the corresponding color attributes. **Affected components**: N/A **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| container | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Container color. The default value is **undefined**, indicating that the container color does not take effect. Since API version 26.0.0, when the non-[Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) type in [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) is used to set the color, the default values of **compBackgroundSecondary**, **compBackgroundTertiary**, **compDivider**, **interactiveHover**, **interactivePressed**, and **interactiveClick** change with the mapping. For details, see the description of the corresponding color attributes. **Affected components**: N/A **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| warning | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Warning color. Affected components: [TipsDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#tipsdialog), [AlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#alertdialog), [CustomContentDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#customcontentdialog12), [Badge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge), and [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) **Atomic service API**: This API can be used in atomic services since API version 12. |
| alert | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Alert color. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| confirm | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Confirmation color. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| fontPrimary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Primary font color. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **primary** is set, the default value of **fontPrimary** in light color mode and dark color mode is the color value of **primary** with 90% transparency. **Affected components**: [EditableTitleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-editabletitlebar), [LoadingDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#loadingdialog), [TipsDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#tipsdialog), [ConfirmDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#confirmdialog), [AlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#alertdialog), [SelectDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#selectdialog), [CustomContentDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#customcontentdialog12), [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper), [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text), [SubHeader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-subheader), [ProgressButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-progressbutton), [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer), [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-popup), [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), [ToolBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-toolbar), [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu), [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [TimePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker), [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker), [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker), [ComposeListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-composelistitem), and [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview). Since API version 26.0.0, [CalendarPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-calendarpicker), [UIPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-ui-picker-component), [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor), [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem), [MenuItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitemgroup), and [Counter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-counter) are added. **Atomic service API**: This API can be used in atomic services since API version 12. |
| fontSecondary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Secondary font color. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **primary** is set, the default value of **fontSecondary** in light color mode and dark color mode is the color value of **primary** with 60% transparency. **Affected components**: [EditableTitleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-editabletitlebar), [AlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#alertdialog), [CustomContentDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#customcontentdialog12), [SubHeader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-subheader), [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer), [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-popup), [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [ComposeListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-composelistitem), [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview), and [TextClock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textclock). Since API version 26.0.0, [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem) and [MenuItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitemgroup) are added. **Atomic service API**: This API can be used in atomic services since API version 12. |
| fontTertiary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Tertiary font color. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **primary** is set, the default value of **fontTertiary** in light color mode and dark color mode is the color value of **primary** with 40% transparency. **Affected components**: [ComposeListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-composelistitem) **Atomic service API**: This API can be used in atomic services since API version 12. |
| fontFourth | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Fourth-level font color. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **primary** is set, the default value of **fontFourth** in light color mode and dark color mode is the color value of **primary** with 20% transparency. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| fontEmphasize | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Emphasis font color. **Affected components**: [TipsDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#tipsdialog), [ConfirmDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#confirmdialog), [AlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#alertdialog), [SelectDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#selectdialog), [CustomContentDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#customcontentdialog12), [SubHeader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-subheader), [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer), [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-popup), [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button), [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select), [ToolBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-toolbar), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [TimePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker), [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker), and [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker). Since API version 26.0.0, [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) is added. **Atomic service API**: This API can be used in atomic services since API version 12. |
| fontOnPrimary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Primary inverted font color used on color background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **onPrimary** is set, the default value of **fontOnPrimary** in light color mode and dark color mode is the color value of **onPrimary** with 100% transparency. **Affected components**: [Badge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge), [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button), and [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip) **Atomic service API**: This API can be used in atomic services since API version 12. |
| fontOnSecondary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Secondary inverted font color used on color background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **onPrimary** is set, the default value of **fontOnSecondary** in light color mode and dark color mode is the color value of **onPrimary** with 60% transparency. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| fontOnTertiary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Tertiary inverted font color used on color background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **onPrimary** is set, the default value of **fontOnTertiary** in light color mode and dark color mode is the color value of **onPrimary** with 40% transparency. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| fontOnFourth | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Fourth-level inverted font color used on color background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **onPrimary** is set, the default value of **fontOnFourth** in light color mode and dark color mode is the color value of **onPrimary** with 20% transparency. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconPrimary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Primary icon color. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **primary** is set, the default value of **iconPrimary** in light color mode and dark color mode is the color value of **primary** with 90% transparency. **Affected components**: [EditableTitleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-editabletitlebar), [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper), [ToolBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-toolbar), and [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview). Since API version 26.0.0, [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem) is added. **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconSecondary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Secondary icon color. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **primary** is set, the default value of **iconSecondary** in light color mode and dark color mode is the color value of **primary** with 60% transparency. **Affected components**: [LoadingDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#loadingdialog), [SubHeader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-subheader), [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-popup), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), and [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview). Since API version 26.0.0, [LoadingProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-loadingprogress) is added. **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconTertiary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Tertiary icon color. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **primary** is set, the default value of **iconTertiary** in light color mode and dark color mode is the color value of **primary** with 40% transparency. **Affected components**: [SubHeader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-subheader) **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconFourth | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Fourth-level icon color. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **primary** is set, the default value of **iconFourth** in light color mode and dark color mode is the color value of **primary** with 20% transparency. **Affected components**: [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox), [CheckboxGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup), and [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio) **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconEmphasize | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Emphasis icon color. **Affected components**: [ToolBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-toolbar) **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconSubEmphasize | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Color of the emphasis auxiliary icon. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconOnPrimary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Primary inverted icon color used on color background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **onPrimary** is set, the default value of **iconOnPrimary** in light color mode and dark color mode is the color value of **onPrimary** with 100% transparency. **Affected components**: [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox), [CheckboxGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup), and [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio) **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconOnSecondary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Secondary inverted icon color used on color background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **onPrimary** is set, the default value of **iconOnSecondary** in light color mode and dark color mode is the color value of **onPrimary** with 60% transparency. **Affected components**: [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip) **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconOnTertiary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Tertiary inverted icon color used on color background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **onPrimary** is set, the default value of **iconOnTertiary** in light color mode and dark color mode is the color value of **onPrimary** with 40% transparency. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| iconOnFourth | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Fourth-level inverted icon color used on color background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **onPrimary** is set, the default value of **iconOnFourth** in light color mode and dark color mode is the color value of **onPrimary** with 20% transparency. **Affected components**: [ProgressButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-progressbutton) **Atomic service API**: This API can be used in atomic services since API version 12. |
| backgroundPrimary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Primary background color (solid, opaque). **Affected components**: [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) and [QRCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-qrcode) **Atomic service API**: This API can be used in atomic services since API version 12. |
| backgroundSecondary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Secondary background color (solid, opaque). **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| backgroundTertiary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Tertiary background color (solid, opaque). **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| backgroundFourth | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Fourth-level background color (solid, opaque). **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| backgroundEmphasize | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Emphasis background color (solid, opaque). Note: When this parameter is used as an attribute of [CustomColors](#customcolors), if **brand** is set, the default value of **backgroundEmphasize** in both light mode and dark color mode is the color value of **brand** with 100% transparency. **Affected components**: [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress), [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button), and [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) **Atomic service API**: This API can be used in atomic services since API version 12. |
| compForegroundPrimary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Foreground. **Affected components**: [QRCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-qrcode) **Atomic service API**: This API can be used in atomic services since API version 12. |
| compBackgroundPrimary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | White background. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| compBackgroundPrimaryTran | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | White transparent background. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| compBackgroundPrimaryContrary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Always-on background. **Affected components**: [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle) and [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) **Atomic service API**: This API can be used in atomic services since API version 12. |
| compBackgroundGray | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Gray background. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| compBackgroundSecondary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Secondary background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **container** is set, the default value of **compBackgroundSecondary** in light color mode and dark color mode is the color value of **container** with 10% transparency. **Affected components**: [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) and [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) **Atomic service API**: This API can be used in atomic services since API version 12. |
| compBackgroundTertiary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Tertiary background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **container** is set, the default value of **compBackgroundTertiary** in light color mode is the color value of **container** with 5% transparency, and the default value in dark color mode is the color value of **container** with 10% transparency. **Affected components**: [EditableTitleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-editabletitlebar), [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress), [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer), [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button), [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select), [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), and [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search). Since API version 26.0.0, [UIPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-ui-picker-component) and [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker) are added. **Atomic service API**: This API can be used in atomic services since API version 12. |
| compBackgroundEmphasize | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Emphasis background. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **brand** is set, the default value of **compBackgroundEmphasize** in light color mode and dark color mode is the color value of **brand** with 100% transparency. **Affected components**: [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper), [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox), [CheckboxGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup), and [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio) **Atomic service API**: This API can be used in atomic services since API version 12. |
| compBackgroundNeutral | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Black, neutral, emphasis background. **Affected components**: [PatternLock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock) **Atomic service API**: This API can be used in atomic services since API version 12. |
| compEmphasizeSecondary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | 20% emphasis background color. Note: When this parameter is used as an attribute of [CustomColors](#customcolors), if **brand** is set, the default value of **compEmphasizeSecondary** in both light mode and dark color mode is the color value of **brand** with 20% transparency. **Affected components**: [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress), [ProgressButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-progressbutton), [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer), [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select), and [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle) **Atomic service API**: This API can be used in atomic services since API version 12. |
| compEmphasizeTertiary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | 10% emphasis background color. Note: When this parameter is used as an attribute of [CustomColors](#customcolors), if **brand** is set, the default value of **compEmphasizeTertiary** in both light mode and dark color mode is the color value of **brand** with 10% transparency. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| compDivider | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Common divider color. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **container** is set, the default value of **compDivider** in light color mode and dark color mode is the color value of **container** with 20% transparency. **Affected components**: [SelectDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#selectdialog), [PatternLock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock), and [Divider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-divider). Since API version 26.0.0, [UIPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-ui-picker-component), [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker), [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem), [MenuItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitemgroup), and [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select) are added. **Atomic service API**: This API can be used in atomic services since API version 12. |
| compCommonContrary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Common inverted color. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| compBackgroundFocus | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Background color in the focused state. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| compFocusedPrimary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Primary inverted color in the focused state. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| compFocusedSecondary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Secondary inverted color in the focused state. **Affected components**: N/A **Atomic service API**: This API can be used in atomic services since API version 12. |
| compFocusedTertiary | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Tertiary inverted color in the focused state. **Affected components**: [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) **Atomic service API**: This API can be used in atomic services since API version 12. |
| interactiveHover | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Common interactive color for the hover state. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **container** is set, the default value of **interactiveHover** in light color mode is the color value of **container** with 5% transparency, and the default value in dark color mode is the color value of **container** with 10% transparency. **Affected components**: [EditableTitleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-editabletitlebar), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), and [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview). Since API version 26.0.0, [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor), [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem), and [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select) are added. **Atomic service API**: This API can be used in atomic services since API version 12. |
| interactivePressed | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Common interactive color for the pressed state. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **container** is set, the default value of **interactivePressed** in light color mode is the color value of **container** with 10% transparency, and the default value in dark color mode is the color value of **container** with 15% transparency. **Affected components**: [EditableTitleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-editabletitlebar), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), and [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview). Since API version 26.0.0, [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) is added. **Atomic service API**: This API can be used in atomic services since API version 12. |
| interactiveFocus | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Common interactive color for the focused state. Note: When this parameter is used as an attribute of [CustomColors](#customcolors), if **brand** is set, the default value of **interactiveFocus** in both light mode and dark color mode is the color value of **brand** with 100% transparency. **Affected components**: [EditableTitleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-editabletitlebar), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), and [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview). **Atomic service API**: This API can be used in atomic services since API version 12. |
| interactiveActive | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Common interactive color for the active state. **Affected components**: [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview) **Atomic service API**: This API can be used in atomic services since API version 12. |
| interactiveSelect | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Common interactive color for the selected state. Note: When this parameter is used as an attribute of [CustomColors](#customcolors), if **brand** is set, the default value of **interactiveSelect** in both light mode and dark color mode is the color value of **brand** with 20% transparency. **Affected components**: [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview) **Atomic service API**: This API can be used in atomic services since API version 12. |
| interactiveClick | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | No | Common interactive color for the clicked state. Note: Since API version 26.0.0, when this parameter is used as an attribute of [CustomColors](#customcolors), if **container** is set, the default value of **interactiveClick** in light color mode is the color value of **container** with 10% transparency, and the default value in dark color mode is the color value of **container** with 15% transparency. **Affected components**: [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem) and [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select) are added since API version 26.0.0. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### CustomTheme

Defines a custom theme object.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| colors | [CustomColors](#customcolors) | No | Yes | Custom light theme color resources. **Atomic service API**: This API can be used in atomic services since API version 12. |
| darkColors20+ | [CustomDarkColors](#customdarkcolors20) | No | Yes | Custom dark theme color resources. Note: If **darkColors** is not configured, the color values will default to those specified in the **colors** configuration for light mode and will not adapt to dark mode changes, unless the colors are defined using resources from the **dark** directory. **Atomic service API**: This API can be used in atomic services since API version 20. |

#### CustomColors

type CustomColors = Partial<Colors>

Defines the type for custom theme color resources.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| Partial<[Colors](#colors)> | Type representing customizable theme color resources. |

#### CustomDarkColors20+

type CustomDarkColors = Partial<Colors>

Defines the type for dark theme color resources.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| Partial<[Colors](#colors)> | Type representing customizable dark theme color resources. |

#### ThemeControl

Implements a **ThemeControl** object to apply the custom theme to the components in the application.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### setDefaultTheme

setDefaultTheme(theme: CustomTheme): void

Sets a custom theme as the default, application-level theme, applying it to all components within the application. When using this API within a page, ensure that the API is called before the page's build API executes. When using this API within a UIAbility, ensure that the API is called in the callback after windowStage.[loadContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage#loadcontent9) during the **onWindowStageCreate** lifecycle phase. For a complete implementation example, see [Setting Custom Theme Colors for Application Components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-skinning#setting-custom-theme-colors-for-application-components).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| theme | [CustomTheme](#customtheme) | Yes | Custom theme to set. |

#### Examples

#### Example 1: Using setDefaultTheme

This example demonstrates how to use [ThemeControl](#themecontrol).[setDefaultTheme](#setdefaulttheme).

```
import { CustomTheme, CustomColors, ThemeControl } from '@kit.ArkUI';
// Custom theme color
class BlueColors implements CustomColors {
  fontPrimary = "#FF707070";
  backgroundPrimary = "#FF2787D9";
  brand = "#FFEEAAFF"; // Brand color.
}

class PageCustomTheme implements CustomTheme {
  colors?: CustomColors;

  constructor(colors: CustomColors) {
    this.colors = colors;
  }
}
// Create an instance.
const BlueColorsTheme = new PageCustomTheme(new BlueColors());
// Call ThemeControl.setDefaultTheme before page build to set the default application style to BlueColorsTheme.
ThemeControl.setDefaultTheme(BlueColorsTheme);

@Entry
@Component
struct Index {

  build() {
    Row() {
      Column() {
        // Apply fontPrimary to the text color.
        Text('This is a piece of text.')
          .fontSize(30)
          .fontWeight(FontWeight.Bold)
          .margin('5%')
        // Apply backgroundPrimary to the QR code background color.
        QRCode('Hello')
          .width(100)
          .height(100)
        // Apply brand to the input box cursor color.
        TextInput({placeholder: 'input your word...'})
          .width('80%')
          .height(40)
          .margin(20)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/kLKMmrcuQ7CMCYYEiSUXrw/en-us_image_0000002828670655.png?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6CE8FC82D9F9A754DE78054FE7536ADA7CF9139952924052342084EAB2B8DDA)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/wxdWOQVBQR-V5IPJOytebA/en-us_image_0000002800270770.png?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=70DEB7F08526FDD2FCB89AACEA384D17ABE0DCA28BE64E616D986BBDAC3F9624)

#### Example 2: Setting Theme Colors for a Component

This example demonstrates how to use the **brand**, **primary**, **onPrimary**, and **container** attributes in [Colors](#colors) to set theme colors for a component.

The **primary**, **onPrimary**, and **container** attributes are added to **Colors** since API version 26.0.0.

```
import { CustomColors } from '@kit.ArkUI';

class AppColors implements CustomColors {
  brand?: ResourceColor;
  primary?: ResourceColor;
  onPrimary?: ResourceColor;
  container?: ResourceColor;

  constructor(brand?: ResourceColor, primary?: ResourceColor, onPrimary?: ResourceColor, container?: ResourceColor) {
    this.brand = brand;
    this.primary = primary;
    this.onPrimary = onPrimary;
    this.container = container;
  }
}

@Entry({ routeName: "text" })
@Component
struct TextPage {
  @State appColors: AppColors = new AppColors(
    "#ff0000", "#0000ff", "#00ff00", "#ff00ff"
  );
  controller: TextClockController = new TextClockController();
  @State accumulateTime: number = 0;

  build() {
    WithTheme({
      theme: {
        colors: this.appColors
      }
    }) {
      Column({ space: 15 }) {
        Text('11:00:00')
          .fontWeight(FontWeight.Bold)
          .fontSize(30)

        TextClock({ timeZoneOffset: -8, controller: this.controller })
          .format('aa hh:mm:ss')
          .onDateChange((value: number) => {
            this.accumulateTime = value;
          })
          .margin(20)
          .fontSize(30)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
      .margin({ top: 30 })
      .padding(16)
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/aRTEvYOQQIexWseNL5IeGw/en-us_image_0000002800110834.png?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8F0FBE246F1D01742A6FE14BE5F4F7389865089B73733025F5D2AC169F952C6)

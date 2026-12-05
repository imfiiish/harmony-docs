---
title: "Text Box Component Common APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-text-style
fileName: ts-universal-attributes-text-style
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Text and Input"
updated: "2026-12-02 11:58:28"
---
# Text Box Component Common APIs

Provides capabilities for [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) and [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea) components to obtain text and cursor information, insert and delete text, set character counters, and configure text decoration lines.

Provides capabilities for the [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search) component to obtain text and cursor information, insert and delete text, and configure text decoration lines.

The initial APIs of this module are supported since API version 10. Updates will be marked with a superscript to indicate their earliest API version.

#### TextContentControllerBase

Represents the base controller for **TextInput**, **TextArea**, and **Search** components.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### getTextContentRect

getTextContentRect(): RectResult

Obtains the position of the edited text area relative to the component and its size. The unit of the return value is pixel.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [RectResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-on-child-touch-test#rectresult) | Position of the edited text area relative to the component and its size. If no component is bound to the controller or the component bound to the controller is released, **undefined** is returned. |

- If no text is entered, the return value contains the position information, but the size is 0.
- The position information is the offset of the first character relative to the editable area.
- For the Search component, the returned position information is the offset of the first character relative to the search icon in the component.
- If there is input, the width in the return value is the fixed width of the editable area.

#### getTextContentLineCount

getTextContentLineCount(): number

Obtains the number of lines of the edited text.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| number | Number of lines of the edited text. If no component is bound to the controller or the component bound to the controller is released, **undefined** is returned. |

#### getCaretOffset11+

getCaretOffset(): CaretOffset

Obtains the position information of the caret.

- If this API is called when the caret position is updated in the current frame, it will not take effect.
- For the Search component, the returned position information is the offset of the first character relative to the search icon in the component.
- If no text is entered in the Search component, the return value contains the position information relative to the component.
- The location information in the return value is the location of the caret relative to the editable component.
- If the caret position cannot be obtained (for example, when the TextInputController is not bound to the TextInput component), null is returned.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [CaretOffset](#caretoffset11) | Position of the caret relative to the text box. If no component is bound to the controller or the component bound to the controller is released, **undefined** is returned. |

#### addText15+

addText(text: string, textOperationOptions?: TextContentControllerOptions): number

Inserts text at a specified position in the editable content. If no position is specified, the text is appended to the end of the existing content.

This API does not work when the text is being dragged.

**addText** only affects the UI performance within the application and has no effect on the internal logic of the input method application. Therefore, avoid calling this API for the preview text.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text to insert. |
| textOperationOptions | [TextContentControllerOptions](#textcontentcontrolleroptions15) | No | Configuration option for inserting text. If this parameter is not provided, the text is appended to the end. |

**Return value**

| Type | Description |
| --- | --- |
| number | New cursor position after insertion. |

#### setStyledPlaceholder22+

setStyledPlaceholder(styledString: StyledString): void

Binds or updates the styled placeholder string.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| styledString | [StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring) | Yes | Styled string for the placeholder. This takes precedence over the plain text **placeholder** attribute. The placeholder does not support gesture events or hyperlink navigation within styled strings. |

#### deleteText15+

deleteText(range?: TextRange): void

Deletes text within a specified range in the editable content.

- This API does not work when the text is being dragged.
- deleteText only affects the UI performance within the application and has no effect on the internal logic of the input method application. Therefore, avoid calling this API for the preview text.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| range | [TextRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textrange12) | No | Range of the text to be deleted, including the start and end positions. If the range is not specified, the entire text is deleted. If the start position is not specified, deletion starts from index 0. If the end position is not specified, deletion ends at the end of the text. |

#### getSelection15+

getSelection(): TextRange

Obtains the current text selection range.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [TextRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textrange12) | Current text selection range, or cursor position if no text is selected. If no component is bound to the controller or the component bound to the controller is released, **undefined** is returned. |

#### clearPreviewText17+

clearPreviewText(): void

Notifies the input method to clear the current preview text.

**Atomic service API**: This API can be used in atomic services since API version 17.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### deleteBackward23+

deleteBackward(): void

Deletes the character before the text cursor in the text box bound to the basic controller. If some text has been selected using the mouse or keyboard before this function is called, the selected text will be deleted.

This API is not supported in preview display scenarios.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### scrollToVisible23+

scrollToVisible(range?: TextRange): void

Passes the start and end indexes to the bound text box components (**TextInput**, **TextArea**, and **Search**), and scrolls the text within the range to the visible area.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| range | [TextRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textrange12) | No | Text range to be scrolled to the visible area, including the start and end positions of the text. The start position must be less than or equal to the end position. Otherwise, the API call is invalid. If the start position is less than 0, it is treated as the value **0**. If the end position is greater than the length of the entire text, it is treated as the length of the entire text. If no range is specified, the entire text is used by default. If the start position is not specified, the default start position is 0. If the end position is not specified, the default end position is the length of the entire text. |

#### InputCounterOptions11+

Provides configuration options for the character counter.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| thresholdPercentage | number | No | Yes | Threshold percentage for displaying the character counter. The character counter is displayed when the number of characters that have been entered is greater than the maximum number of characters multiplied by the threshold percentage value. When displayed, the character counter is in the following format: Number of characters that have been entered/Maximum number of characters allowed. It is visible when the number of characters entered is greater than the character limit multiplied by the threshold percentage value. Value range: [1, 100]. If the value is not an integer, it is rounded down to the nearest integer. If the value exceeds the valid value range, the character counter is not displayed. If the value is **undefined**, the character counter is displayed, but this parameter has no effect. **Atomic service API**: This API can be used in atomic services since API version 12. |
| highlightBorder | boolean | No | Yes | Whether to highlight the text box border and character counter subscript in red. If **InputCounterOptions** is not set, the text box border and character counter subscript turn red when the number of characters entered reaches the limit. If the character counter is displayed and **thresholdPercentage** is set to a valid value, the text box border and character counter subscript turn red when the number of entered characters exceeds the limit. If this parameter is **true**, the red border is displayed; if **false**, it is not displayed. Default value: **true** **Atomic service API**: This API can be used in atomic services since API version 12. |
| counterTextColor22+ | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Text color of the character counter. When the input character count exceeds the maximum limit multiplied by the specified percentage, the counter displays the current count text using this color. If **counterTextColor** is not set, the default gray color is used. **Atomic service API**: This API can be used in atomic services since API version 22. |
| counterTextOverflowColor22+ | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Text color of the character counter when the maximum limit is exceeded. When the user input exceeds the maximum character count, both the counter text and border switch to this color to indicate overflow. If **counterTextOverflowColor** is not set, the default red color is used. **NOTE** The border color is changed only when the **highlightBorder** attribute of [InputCounterOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-text-style#inputcounteroptions11) is set. **Atomic service API**: This API can be used in atomic services since API version 22. |

#### CaretOffset11+

Describes the position of the caret relative to the text box.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| index | number | No | No | Index of the caret position. |
| x | number | No | No | X coordinate of the cursor relative to the text box, in px. |
| y | number | No | No | Y coordinate of the cursor relative to the text box, in px. |

#### TextDecorationOptions12+

Provides the text decoration options.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [TextDecorationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#textdecorationtype) | No | No | Type of the text decoration. |
| color | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of the text decoration. |
| style | [TextDecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#textdecorationstyle12) | No | Yes | Style of the text decoration. |

#### SelectionOptions12+

Provides the configuration options for text selection.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| menuPolicy | [MenuPolicy](#menupolicy12) | No | Yes | Menu display policy. |

#### MenuPolicy12+

Enumerates menu display policies.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | Whether the menu is displayed depends on the underlying default logic. |
| HIDE | 1 | The menu is always hidden. |
| SHOW | 2 | The menu is always displayed. |

#### SymbolGlyphModifier12+

type SymbolGlyphModifier = SymbolGlyphModifier

Defines custom icon symbol configurations.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) | Returns the current **SymbolGlyphModifier** instance. |

#### TextContentControllerOptions15+

Provides configuration options for text insertion operations in text input components.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| offset | number | No | Yes | Insertion position for the text. |

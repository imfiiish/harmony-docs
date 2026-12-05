---
title: "styled_string.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h
fileName: capi-styled-string-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:59:01"
---
# styled_string.h

#### Overview

Defines text styles and text layout managers for the component whose [ArkUI_NodeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#arkui_nodetype) is **ARKUI_NODE_TEXT** on the native side. It provides rich text style settings, including font styles (text color, size, thickness, and style), text decoration lines, text shadows, baseline offsets, letter spacing, line height, and line spacing, supports embedding of special content such as images, hyperlinks, and custom drawings, enables paragraph-level layout management, including alignment, indentation, and paragraph spacing, as well as allows text gesture interaction capabilities, such as tap, long-pressing, and touch events. It is applicable to scenarios that require rich text format display, complex text layout, mixed arrangement of text and images, and text interaction.

**File to include**: <arkui/styled_string.h>

**Library**: libace_ndk.z.so

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Sample**: [StyledStringSample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/StyledStringSample)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring) | ArkUI_StyledString | Defines a styled string data object supported by the text component. Multiple style attributes can be set for the text content. This struct is applicable to scenarios where rich text format display needs to be constructed and managed on the native side. |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) | OH_ArkUI_SpanStyle | Defines a styled string style object. You can call [OH_ArkUI_SpanStyle_Create](#oh_arkui_spanstyle_create) to create a styled string style object. You can call [OH_ArkUI_SpanStyle_Destroy](#oh_arkui_spanstyle_destroy) to destroy a styled string style object. After the object is created, you can call [OH_ArkUI_SpanStyle_SetStart](#oh_arkui_spanstyle_setstart) and [OH_ArkUI_SpanStyle_SetLength](#oh_arkui_spanstyle_setlength) to set the usage scope of the style. After the object is created, you can call the **OH_ArkUI_SpanStyle_SetXXXStyle** series APIs to set specific styles to take effect. For example, you can call [OH_ArkUI_SpanStyle_SetTextStyle](#oh_arkui_spanstyle_settextstyle) to set the font style. |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) | OH_ArkUI_ImageAttachment | Defines an image style object. You can call [OH_ArkUI_ImageAttachment_Create](#oh_arkui_imageattachment_create) to create an image style object. You can call [OH_ArkUI_ImageAttachment_Destroy](#oh_arkui_imageattachment_destroy) to destroy an image style object. After the object is created, you can call the **OH_ArkUI_ImageAttachment_SetXXX** series APIs to set specific styles to take effect. For example, you can call [OH_ArkUI_ImageAttachment_SetPixelMap](#oh_arkui_imageattachment_setpixelmap) to set the image source. |
| [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) | OH_ArkUI_CustomSpan | Defines a custom span. You can call [OH_ArkUI_CustomSpan_Create](#oh_arkui_customspan_create) to create a custom span object. You can call [OH_ArkUI_CustomSpan_Destroy](#oh_arkui_customspan_destroy) to destroy a custom span object. After the object is created, you can call [OH_ArkUI_CustomSpan_RegisterOnMeasureCallback](#oh_arkui_customspan_registeronmeasurecallback) and [OH_ArkUI_CustomSpan_RegisterOnDrawCallback](#oh_arkui_customspan_registerondrawcallback) to register drawing callback functions. |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) | OH_ArkUI_TextStyle | Defines a text font style. You can call [OH_ArkUI_TextStyle_Create](#oh_arkui_textstyle_create) to create a text font style object. You can call [OH_ArkUI_TextStyle_Destroy](#oh_arkui_textstyle_destroy) to destroy a text font style object. After the object is created, you can call the **OH_ArkUI_TextStyle_SetXXX** series APIs to set specific styles to take effect. For example, you can call [OH_ArkUI_TextStyle_SetFontColor](#oh_arkui_textstyle_setfontcolor) to set the text color. |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) | OH_ArkUI_ParagraphStyle | Defines a paragraph style. You can call [OH_ArkUI_ParagraphStyle_Create](#oh_arkui_paragraphstyle_create) to create a paragraph style object. You can call [OH_ArkUI_ParagraphStyle_Destroy](#oh_arkui_paragraphstyle_destroy) to destroy a paragraph style object. After the object is created, you can call the **OH_ArkUI_ParagraphStyle_SetXXX** series APIs to set specific styles to take effect. For example, you can call [OH_ArkUI_ParagraphStyle_SetTextAlign](#oh_arkui_paragraphstyle_settextalign) to set the text alignment method. |
| [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) | OH_ArkUI_GestureStyle | Defines a gesture style. You can call [OH_ArkUI_GestureStyle_Create](#oh_arkui_gesturestyle_create) to create a gesture style object. You can call [OH_ArkUI_GestureStyle_Destroy](#oh_arkui_gesturestyle_destroy) to destroy a gesture style object. After the object is created, you can call the **OH_ArkUI_GestureStyle_RegisterOnXXXCallback** series APIs to register specific event callbacks. For example, you can call [OH_ArkUI_GestureStyle_RegisterOnClickCallback](#oh_arkui_gesturestyle_registeronclickcallback) to register a click event callback. |
| [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) | OH_ArkUI_TextShadowStyle | Defines a text shadow style. You can call [OH_ArkUI_TextShadowStyle_Create](#oh_arkui_textshadowstyle_create) to create a text shadow style object. You can call [OH_ArkUI_TextShadowStyle_Destroy](#oh_arkui_textshadowstyle_destroy) to destroy a text shadow style object. After the object is created, you can call [OH_ArkUI_TextShadowStyle_SetTextShadow](#oh_arkui_textshadowstyle_settextshadow) to set a specific style to take effect. |
| [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) | OH_ArkUI_DecorationStyle | Defines a text decoration style. You can call [OH_ArkUI_DecorationStyle_Create](#oh_arkui_decorationstyle_create) to create a text decoration style object. You can call [OH_ArkUI_DecorationStyle_Destroy](#oh_arkui_decorationstyle_destroy) to destroy a text decoration style object. After the object is created, you can call the **OH_ArkUI_DecorationStyle_SetXXX** series APIs to set specific styles to take effect. For example, you can call [OH_ArkUI_DecorationStyle_SetTextDecorationType](#oh_arkui_decorationstyle_settextdecorationtype) to set the decorative line type. |
| [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) | OH_ArkUI_BaselineOffsetStyle | Defines a baseline offset style. You can call [OH_ArkUI_BaselineOffsetStyle_Create](#oh_arkui_baselineoffsetstyle_create) to create a baseline offset style object. You can call [OH_ArkUI_BaselineOffsetStyle_Destroy](#oh_arkui_baselineoffsetstyle_destroy) to destroy a baseline offset style object. After the object is created, you can call [OH_ArkUI_BaselineOffsetStyle_SetBaselineOffset](#oh_arkui_baselineoffsetstyle_setbaselineoffset) to set the baseline offset. |
| [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) | OH_ArkUI_LetterSpacingStyle | Defines a letter spacing style. You can call [OH_ArkUI_LetterSpacingStyle_Create](#oh_arkui_letterspacingstyle_create) to create a letter spacing style object. You can call [OH_ArkUI_LetterSpacingStyle_Destroy](#oh_arkui_letterspacingstyle_destroy) to destroy a letter spacing style object. After the object is created, you can call [OH_ArkUI_LetterSpacingStyle_SetLetterSpacing](#oh_arkui_letterspacingstyle_setletterspacing) to set the specific letter spacing. |
| [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) | OH_ArkUI_LineHeightStyle | Defines a line height style. You can call [OH_ArkUI_LineHeightStyle_Create](#oh_arkui_lineheightstyle_create) to create a line height style object. You can call [OH_ArkUI_LineHeightStyle_Destroy](#oh_arkui_lineheightstyle_destroy) to destroy a line height style object. After the object is created, you can call [OH_ArkUI_LineHeightStyle_SetLineHeight](#oh_arkui_lineheightstyle_setlineheight) to set the fixed line height. Since API version 26.0.0, you can call [OH_ArkUI_LineHeightStyle_SetLineHeightMultiple](#oh_arkui_lineheightstyle_setlineheightmultiple) to set the line height multiplier. |
| [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) | OH_ArkUI_LineSpacingStyle | Defines a line spacing style. You can call [OH_ArkUI_LineSpacingStyle_Create](#oh_arkui_linespacingstyle_create) to create a line spacing style object. You can call [OH_ArkUI_LineSpacingStyle_Destroy](#oh_arkui_linespacingstyle_destroy) to destroy a line spacing style object. After the object is created, you can call [OH_ArkUI_LineSpacingStyle_SetLineSpacing](#oh_arkui_linespacingstyle_setlinespacing) to set the line spacing. You can call [OH_ArkUI_LineSpacingStyle_SetOnlyBetweenLines](#oh_arkui_linespacingstyle_setonlybetweenlines) to set whether the line spacing takes effect only between lines. |
| [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) | OH_ArkUI_UrlStyle | Defines a URL style. You can call [OH_ArkUI_UrlStyle_Create](#oh_arkui_urlstyle_create) to create a URL style object. You can call [OH_ArkUI_UrlStyle_Destroy](#oh_arkui_urlstyle_destroy) to destroy a URL style object. After the object is created, you can call [OH_ArkUI_UrlStyle_SetUrl](#oh_arkui_urlstyle_seturl) to set the URL. |
| [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) | OH_ArkUI_BackgroundColorStyle | Defines a background color style. You can call [OH_ArkUI_BackgroundColorStyle_Create](#oh_arkui_backgroundcolorstyle_create) to create a background color style object. You can call [OH_ArkUI_BackgroundColorStyle_Destroy](#oh_arkui_backgroundcolorstyle_destroy) to destroy a background color style object. After the object is created, you can call [OH_ArkUI_BackgroundColorStyle_SetColor](#oh_arkui_backgroundcolorstyle_setcolor) and [OH_ArkUI_BackgroundColorStyle_SetRadius](#oh_arkui_backgroundcolorstyle_setradius) to set the background color and corner radius. |
| [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) | OH_ArkUI_UserDataSpan | Defines a user data span style. You can call [OH_ArkUI_UserDataSpan_Create](#oh_arkui_userdataspan_create) to create a user data span style object. You can call [OH_ArkUI_UserDataSpan_Destroy](#oh_arkui_userdataspan_destroy) to destroy a user data span style object. After the object is created, you can call [OH_ArkUI_UserDataSpan_SetUserData](#oh_arkui_userdataspan_setuserdata) to bind the user data. |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) | OH_ArkUI_LeadingMarginSpanDrawInfo | Defines the custom drawing information for paragraph indentation. You can call [OH_ArkUI_LeadingMarginSpanDrawInfo_Create](#oh_arkui_leadingmarginspandrawinfo_create) to create a custom drawing information object for paragraph indentation. You can call [OH_ArkUI_LeadingMarginSpanDrawInfo_Destroy](#oh_arkui_leadingmarginspandrawinfo_destroy) to destroy a custom drawing information object for paragraph indentation. This object provides the drawing context information of the current line in the callback function registered by [OH_ArkUI_ParagraphStyle_RegisterOnDrawLeadingMarginCallback](#oh_arkui_paragraphstyle_registerondrawleadingmargincallback). |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager) | ArkUI_TextLayoutManager | Defines a text layout manager object, which is used to perform layout processing on text. It is applicable to scenarios where fine control over text display and typesetting is required, helping you implement custom text layout requirements. |

#### Enumeration

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_ArkUI_StyledStringKey](#oh_arkui_styledstringkey) | OH_ArkUI_StyledStringKey | Enumerates the styles of a styled string. |
| [OH_ArkUI_SuperscriptStyle](#oh_arkui_superscriptstyle) | OH_ArkUI_SuperscriptStyle | Enumerates the text superscript and subscript styles. |
| [OH_ArkUI_TextEncoding](#oh_arkui_textencoding) | OH_ArkUI_TextEncoding | Enumerates the text encoding types supported by the text layout query API. |

#### Functions

| Name | Description |
| --- | --- |
| [ArkUI_StyledString* OH_ArkUI_StyledString_Create(OH_Drawing_TypographyStyle* style, OH_Drawing_FontCollection* collection)](#oh_arkui_styledstring_create) | Creates a pointer to the **ArkUI_StyledString** object. |
| [void OH_ArkUI_StyledString_Destroy(ArkUI_StyledString* handle)](#oh_arkui_styledstring_destroy) | Releases the memory occupied by the **ArkUI_StyledString** object. |
| [void OH_ArkUI_StyledString_PushTextStyle(ArkUI_StyledString* handle, OH_Drawing_TextStyle* style)](#oh_arkui_styledstring_pushtextstyle) | Pushes a text style to the top of the style stack of a styled string. |
| [void OH_ArkUI_StyledString_AddText(ArkUI_StyledString* handle, const char* content)](#oh_arkui_styledstring_addtext) | Adds text for a styled string. |
| [void OH_ArkUI_StyledString_PopTextStyle(ArkUI_StyledString* handle)](#oh_arkui_styledstring_poptextstyle) | Pops the style at the top of the style stack of a styled string. |
| [OH_Drawing_Typography* OH_ArkUI_StyledString_CreateTypography(ArkUI_StyledString* handle)](#oh_arkui_styledstring_createtypography) | Creates a pointer to the [OH_Drawing_Typography](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-typography) object based on an **ArkUI_StyledString** object for text measurement and typesetting in advance. The lifecycle of the [OH_Drawing_Typography](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-typography) object is managed by the application. When destroying the object, the application needs to call the **reset** method for [NODE_TEXT_CONTENT_WITH_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-text#node_text_content_with_styled_string) to prevent crashes caused by wild pointers. |
| [void OH_ArkUI_StyledString_AddPlaceholder(ArkUI_StyledString* handle, OH_Drawing_PlaceholderSpan* placeholder)](#oh_arkui_styledstring_addplaceholder) | Adds a placeholder for a styled string. |
| [ArkUI_StyledString_Descriptor* OH_ArkUI_StyledString_Descriptor_Create(void)](#oh_arkui_styledstring_descriptor_create) | Creates an **ArkUI_StyledString_Descriptor** object. |
| [void OH_ArkUI_StyledString_Descriptor_Destroy(ArkUI_StyledString_Descriptor* descriptor)](#oh_arkui_styledstring_descriptor_destroy) | Releases the memory occupied by the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| [int32_t OH_ArkUI_UnmarshallStyledStringDescriptor(uint8_t* buffer, size_t bufferSize, ArkUI_StyledString_Descriptor* descriptor)](#oh_arkui_unmarshallstyledstringdescriptor) | Unmarshals a byte array containing styled string information into a styled string. |
| [int32_t OH_ArkUI_MarshallStyledStringDescriptor(uint8_t* buffer, size_t bufferSize, ArkUI_StyledString_Descriptor* descriptor, size_t* resultSize)](#oh_arkui_marshallstyledstringdescriptor) | Marshals the styled string information into a byte array. |
| [const char* OH_ArkUI_ConvertToHtml(ArkUI_StyledString_Descriptor* descriptor)](#oh_arkui_converttohtml) | Converts styled string information into HTML. |
| [ArkUI_StyledString_Descriptor* OH_ArkUI_StyledString_Descriptor_CreateWithString(const char* value, const OH_ArkUI_SpanStyle** styles, int32_t length)](#oh_arkui_styledstring_descriptor_createwithstring) | Creates an [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object of the plain text content type. |
| [ArkUI_StyledString_Descriptor* OH_ArkUI_StyledString_Descriptor_CreateWithImageAttachment(const OH_ArkUI_ImageAttachment* value)](#oh_arkui_styledstring_descriptor_createwithimageattachment) | Creates an [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object of the image content type. |
| [ArkUI_StyledString_Descriptor* OH_ArkUI_StyledString_Descriptor_CreateWithCustomSpan(const OH_ArkUI_CustomSpan* value)](#oh_arkui_styledstring_descriptor_createwithcustomspan) | Creates an [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object of the custom span content type. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_GetLength(const ArkUI_StyledString_Descriptor* descriptor, int32_t* length)](#oh_arkui_styledstring_descriptor_getlength) | Obtains the length of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_GetString(const ArkUI_StyledString_Descriptor* descriptor, char* buffer, int32_t bufferSize, int32_t* writeLength)](#oh_arkui_styledstring_descriptor_getstring) | Obtains the text content of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_IsEqual(const ArkUI_StyledString_Descriptor* firstDescriptor, const ArkUI_StyledString_Descriptor* secondDescriptor, bool* isEqual)](#oh_arkui_styledstring_descriptor_isequal) | Checks whether a styled string is the same as another styled string. The two styled strings are the same if they have the same text and style. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_SubStyledString(const ArkUI_StyledString_Descriptor* descriptor, ArkUI_StyledString_Descriptor* subDescriptor, uint32_t start, uint32_t length)](#oh_arkui_styledstring_descriptor_substyledstring) | Obtains a sub-styled string of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_GetStyles(const ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length, OH_ArkUI_StyledStringKey styledKey, OH_ArkUI_SpanStyle** styles, uint32_t stylesSize, uint32_t* writeLength)](#oh_arkui_styledstring_descriptor_getstyles) | Obtains the style set within a specified range of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_FromHtml(ArkUI_StyledString_Descriptor* descriptor, const char* html)](#oh_arkui_styledstring_descriptor_fromhtml) | Converts an HTML string to a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_ReplaceString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length, const char* string)](#oh_arkui_styledstring_descriptor_replacestring) | Replaces the text within a specified range of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_InsertString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, const char* string)](#oh_arkui_styledstring_descriptor_insertstring) | Inserts text at a specified position of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_RemoveString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length)](#oh_arkui_styledstring_descriptor_removestring) | Removes the text within a specified range of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_ReplaceStyle(ArkUI_StyledString_Descriptor* descriptor, const OH_ArkUI_SpanStyle* spanStyle)](#oh_arkui_styledstring_descriptor_replacestyle) | Replaces the style within a specified range of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_SetStyle(ArkUI_StyledString_Descriptor* descriptor, const OH_ArkUI_SpanStyle* spanStyle)](#oh_arkui_styledstring_descriptor_setstyle) | Sets a new style for a specified range of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_RemoveStyle(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length, OH_ArkUI_StyledStringKey styledKey)](#oh_arkui_styledstring_descriptor_removestyle) | Removes the specified style for a specified range of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_ClearStyles(ArkUI_StyledString_Descriptor* descriptor)](#oh_arkui_styledstring_descriptor_clearstyles) | Clears all styles of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_ReplaceStyledString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length, const ArkUI_StyledString_Descriptor* other)](#oh_arkui_styledstring_descriptor_replacestyledstring) | Replaces the styled string within a specified range. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_InsertStyledString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, const ArkUI_StyledString_Descriptor* other)](#oh_arkui_styledstring_descriptor_insertstyledstring) | Inserts a new styled string at a specified position of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_AppendStyledString(ArkUI_StyledString_Descriptor* descriptor, const ArkUI_StyledString_Descriptor* other)](#oh_arkui_styledstring_descriptor_appendstyledstring) | Appends a new styled string to the end of a styled string. |
| [ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_InvalidateCustomSpan(const ArkUI_StyledString_Descriptor* descriptor)](#oh_arkui_styledstring_descriptor_invalidatecustomspan) | Actively refreshes the custom span in a styled string. |
| [OH_ArkUI_TextStyle* OH_ArkUI_TextStyle_Create()](#oh_arkui_textstyle_create) | Creates an [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| [void OH_ArkUI_TextStyle_Destroy(OH_ArkUI_TextStyle* textStyle)](#oh_arkui_textstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontColor(OH_ArkUI_TextStyle* textStyle, uint32_t fontColor)](#oh_arkui_textstyle_setfontcolor) | Sets text color for a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontColor(const OH_ArkUI_TextStyle* textStyle, uint32_t* fontColor)](#oh_arkui_textstyle_getfontcolor) | Obtains the text color of a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontFamily(OH_ArkUI_TextStyle* textStyle, const char* fontFamily)](#oh_arkui_textstyle_setfontfamily) | Sets a font family for a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontFamily(const OH_ArkUI_TextStyle* textStyle, char* buffer, int32_t bufferSize, int32_t* writeLength)](#oh_arkui_textstyle_getfontfamily) | Obtains the font family of a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontSize(OH_ArkUI_TextStyle* textStyle, float fontSize)](#oh_arkui_textstyle_setfontsize) | Sets font size for a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontSize(const OH_ArkUI_TextStyle* textStyle, float* fontSize)](#oh_arkui_textstyle_getfontsize) | Obtains the font size of a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontWeight(OH_ArkUI_TextStyle* textStyle, uint32_t fontWeight)](#oh_arkui_textstyle_setfontweight) | Sets font weight for a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontWeight(const OH_ArkUI_TextStyle* textStyle, uint32_t* fontWeight)](#oh_arkui_textstyle_getfontweight) | Obtains the font weight of a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontStyle(OH_ArkUI_TextStyle* textStyle, ArkUI_FontStyle fontStyle)](#oh_arkui_textstyle_setfontstyle) | Sets font style for a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontStyle(const OH_ArkUI_TextStyle* textStyle, ArkUI_FontStyle* fontStyle)](#oh_arkui_textstyle_getfontstyle) | Obtains the font style of a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_SetStrokeWidth(OH_ArkUI_TextStyle* textStyle, float strokeWidth)](#oh_arkui_textstyle_setstrokewidth) | Sets stroke width for a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_GetStrokeWidth(const OH_ArkUI_TextStyle* textStyle, float* strokeWidth)](#oh_arkui_textstyle_getstrokewidth) | Obtains the stroke width of a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_SetStrokeColor(OH_ArkUI_TextStyle* textStyle, uint32_t strokeColor)](#oh_arkui_textstyle_setstrokecolor) | Sets a stroke color for a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_GetStrokeColor(const OH_ArkUI_TextStyle* textStyle, uint32_t* strokeColor)](#oh_arkui_textstyle_getstrokecolor) | Obtains the stroke color of a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_SetSuperscript(OH_ArkUI_TextStyle* textStyle, OH_ArkUI_SuperscriptStyle superscript)](#oh_arkui_textstyle_setsuperscript) | Sets superscript and subscript styles for a text font style. |
| [ArkUI_ErrorCode OH_ArkUI_TextStyle_GetSuperscript(const OH_ArkUI_TextStyle* textStyle, OH_ArkUI_SuperscriptStyle* superscript)](#oh_arkui_textstyle_getsuperscript) | Obtains the superscript and subscript styles of a text font style. |
| [OH_ArkUI_SpanStyle* OH_ArkUI_SpanStyle_Create()](#oh_arkui_spanstyle_create) | Creates an [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [void OH_ArkUI_SpanStyle_Destroy(OH_ArkUI_SpanStyle* spanStyle)](#oh_arkui_spanstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetStyledKey(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_StyledStringKey* styledKey)](#oh_arkui_spanstyle_getstyledkey) | Obtains the style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetStart(OH_ArkUI_SpanStyle* spanStyle, int32_t start)](#oh_arkui_spanstyle_setstart) | Sets the start position for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetStart(const OH_ArkUI_SpanStyle* spanStyle, int32_t* start)](#oh_arkui_spanstyle_getstart) | Obtains the start position of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetLength(OH_ArkUI_SpanStyle* spanStyle, int32_t length)](#oh_arkui_spanstyle_setlength) | Sets the length for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetLength(const OH_ArkUI_SpanStyle* spanStyle, int32_t* length)](#oh_arkui_spanstyle_getlength) | Obtains the length of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetTextStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_TextStyle* textStyle)](#oh_arkui_spanstyle_settextstyle) | Sets the text font style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetTextStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_TextStyle* textStyle)](#oh_arkui_spanstyle_gettextstyle) | Obtains the text font style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetParagraphStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_ParagraphStyle* paragraphStyle)](#oh_arkui_spanstyle_setparagraphstyle) | Sets the paragraph style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetParagraphStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_ParagraphStyle* paragraphStyle)](#oh_arkui_spanstyle_getparagraphstyle) | Obtains the paragraph style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetGestureStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_GestureStyle* gestureStyle)](#oh_arkui_spanstyle_setgesturestyle) | Sets the gesture style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetGestureStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_GestureStyle* gestureStyle)](#oh_arkui_spanstyle_getgesturestyle) | Obtains the gesture style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetTextShadowStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_TextShadowStyle* textShadowStyle)](#oh_arkui_spanstyle_settextshadowstyle) | Sets the text shadow style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetTextShadowStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_TextShadowStyle* textShadowStyle)](#oh_arkui_spanstyle_gettextshadowstyle) | Obtains the text shadow style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetDecorationStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_DecorationStyle* decorationStyle)](#oh_arkui_spanstyle_setdecorationstyle) | Sets the text decorative line style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetDecorationStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_DecorationStyle* decorationStyle)](#oh_arkui_spanstyle_getdecorationstyle) | Obtains the text decorative line style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetBaselineOffsetStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle)](#oh_arkui_spanstyle_setbaselineoffsetstyle) | Sets the baseline offset style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetBaselineOffsetStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle)](#oh_arkui_spanstyle_getbaselineoffsetstyle) | Obtains the baseline offset style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetLetterSpacingStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_LetterSpacingStyle* letterSpacingStyle)](#oh_arkui_spanstyle_setletterspacingstyle) | Sets the letter spacing style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetLetterSpacingStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_LetterSpacingStyle* letterSpacingStyle)](#oh_arkui_spanstyle_getletterspacingstyle) | Obtains the letter spacing style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetLineHeightStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_LineHeightStyle* lineHeightStyle)](#oh_arkui_spanstyle_setlineheightstyle) | Sets the line height style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetLineHeightStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_LineHeightStyle* lineHeightStyle)](#oh_arkui_spanstyle_getlineheightstyle) | Obtains the line height style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetUrlStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_UrlStyle* urlStyle)](#oh_arkui_spanstyle_seturlstyle) | Sets the URL style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetUrlStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_UrlStyle* urlStyle)](#oh_arkui_spanstyle_geturlstyle) | Obtains the URL style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetBackgroundColorStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_BackgroundColorStyle* backgroundColorStyle)](#oh_arkui_spanstyle_setbackgroundcolorstyle) | Sets the background color style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetBackgroundColorStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_BackgroundColorStyle* backgroundColorStyle)](#oh_arkui_spanstyle_getbackgroundcolorstyle) | Obtains the background color style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetUserDataSpan(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_UserDataSpan* userDataSpan)](#oh_arkui_spanstyle_setuserdataspan) | Sets the user data span style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetUserDataSpan(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_UserDataSpan* userDataSpan)](#oh_arkui_spanstyle_getuserdataspan) | Obtains the user data span style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetCustomSpan(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_CustomSpan* customSpan)](#oh_arkui_spanstyle_setcustomspan) | Sets the custom span style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetCustomSpan(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_CustomSpan* customSpan)](#oh_arkui_spanstyle_getcustomspan) | Obtains the custom span style of the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetImageAttachment(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_ImageAttachment* imageAttachment)](#oh_arkui_spanstyle_setimageattachment) | Sets the image style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetImageAttachment(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_ImageAttachment* imageAttachment)](#oh_arkui_spanstyle_getimageattachment) | Obtains the image style of the styled string style object. |
| [OH_ArkUI_LeadingMarginSpanDrawInfo* OH_ArkUI_LeadingMarginSpanDrawInfo_Create()](#oh_arkui_leadingmarginspandrawinfo_create) | Creates an [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| [void OH_ArkUI_LeadingMarginSpanDrawInfo_Destroy(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo)](#oh_arkui_leadingmarginspandrawinfo_destroy) | Releases the memory occupied by the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetX(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float x)](#oh_arkui_leadingmarginspandrawinfo_setx) | Sets the horizontal offset of the current line relative to the component in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetX(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float* x)](#oh_arkui_leadingmarginspandrawinfo_getx) | Obtains the horizontal offset of the current line relative to the component in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetTop(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float top)](#oh_arkui_leadingmarginspandrawinfo_settop) | Sets the distance between the top of a line and the top edge of the component in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetTop(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float* top)](#oh_arkui_leadingmarginspandrawinfo_gettop) | Obtains the distance between the top of a line and the top edge of the component in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetBottom(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float bottom)](#oh_arkui_leadingmarginspandrawinfo_setbottom) | Sets the distance between the bottom of a line and the top edge of the component in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetBottom(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float* bottom)](#oh_arkui_leadingmarginspandrawinfo_getbottom) | Obtains the distance between the bottom of a line and the top edge of the component in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetBaseline(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float baseline)](#oh_arkui_leadingmarginspandrawinfo_setbaseline) | Sets the distance between the baseline of the current line and the top edge of the component in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetBaseline(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float* baseline)](#oh_arkui_leadingmarginspandrawinfo_getbaseline) | Obtains the distance between the baseline of the current line and the top edge of the component in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetTextDirection(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, ArkUI_TextDirection direction)](#oh_arkui_leadingmarginspandrawinfo_settextdirection) | Sets the text direction in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetTextDirection(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, ArkUI_TextDirection* direction)](#oh_arkui_leadingmarginspandrawinfo_gettextdirection) | Obtains the text direction in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetStart(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, uint32_t start)](#oh_arkui_leadingmarginspandrawinfo_setstart) | Sets the start index of the current line in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetStart(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, uint32_t* start)](#oh_arkui_leadingmarginspandrawinfo_getstart) | Obtains the start index of the current line in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetEnd(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, uint32_t end)](#oh_arkui_leadingmarginspandrawinfo_setend) | Sets the end index of the current line in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetEnd(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, uint32_t* end)](#oh_arkui_leadingmarginspandrawinfo_getend) | Obtains the end index of the current line in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetFirst(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, bool first)](#oh_arkui_leadingmarginspandrawinfo_setfirst) | Sets whether the current line is the first line of the paragraph in the custom drawing information object for paragraph indentation. |
| [ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetFirst(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, bool* first)](#oh_arkui_leadingmarginspandrawinfo_getfirst) | Obtains whether the current line is the first line of the paragraph in the custom drawing information object for paragraph indentation. |
| [OH_ArkUI_ParagraphStyle* OH_ArkUI_ParagraphStyle_Create()](#oh_arkui_paragraphstyle_create) | Creates an [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [void OH_ArkUI_ParagraphStyle_Destroy(OH_ArkUI_ParagraphStyle* paragraphStyle)](#oh_arkui_paragraphstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTextAlign(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextAlignment align)](#oh_arkui_paragraphstyle_settextalign) | Sets the horizontal text alignment method in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTextAlign(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextAlignment* align)](#oh_arkui_paragraphstyle_gettextalign) | Obtains the horizontal text alignment method in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTextIndent(OH_ArkUI_ParagraphStyle* paragraphStyle, float textIndent)](#oh_arkui_paragraphstyle_settextindent) | Sets the first-line text indentation in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTextIndent(const OH_ArkUI_ParagraphStyle* paragraphStyle, float* textIndent)](#oh_arkui_paragraphstyle_gettextindent) | Obtains the first-line text indentation in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetMaxLines(OH_ArkUI_ParagraphStyle* paragraphStyle, int32_t maxLines)](#oh_arkui_paragraphstyle_setmaxlines) | Sets the maximum number of lines in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetMaxLines(const OH_ArkUI_ParagraphStyle* paragraphStyle, int32_t* maxLines)](#oh_arkui_paragraphstyle_getmaxlines) | Obtains the maximum number of lines in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetOverflow(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextOverflow overflow)](#oh_arkui_paragraphstyle_setoverflow) | Sets the display mode when the paragraph is too long in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetOverflow(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextOverflow* overflow)](#oh_arkui_paragraphstyle_getoverflow) | Obtains the display mode when the paragraph is too long in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetWordBreak(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_WordBreak wordBreak)](#oh_arkui_paragraphstyle_setwordbreak) | Sets the word breaking rule in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetWordBreak(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_WordBreak* wordBreak)](#oh_arkui_paragraphstyle_getwordbreak) | Obtains the word breaking rule in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetLeadingMarginPixelMap(OH_ArkUI_ParagraphStyle* paragraphStyle, struct OH_PixelmapNative* pixelmap)](#oh_arkui_paragraphstyle_setleadingmarginpixelmap) | Sets the PixelMap for paragraph indentation in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetLeadingMarginPixelMap(const OH_ArkUI_ParagraphStyle* paragraphStyle, struct OH_PixelmapNative** pixelmap)](#oh_arkui_paragraphstyle_getleadingmarginpixelmap) | Obtains the PixelMap for paragraph indentation in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetLeadingMarginWidth(OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t width)](#oh_arkui_paragraphstyle_setleadingmarginwidth) | Sets the width for paragraph indentation in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetLeadingMarginWidth(const OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t* width)](#oh_arkui_paragraphstyle_getleadingmarginwidth) | Obtains the width for paragraph indentation in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetLeadingMarginHeight(OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t height)](#oh_arkui_paragraphstyle_setleadingmarginheight) | Sets the height for paragraph indentation in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetLeadingMarginHeight(const OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t* height)](#oh_arkui_paragraphstyle_getleadingmarginheight) | Obtains the height for paragraph indentation in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetParagraphSpacing(OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t paragraphSpacing)](#oh_arkui_paragraphstyle_setparagraphspacing) | Sets the paragraph spacing in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetParagraphSpacing(const OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t* paragraphSpacing)](#oh_arkui_paragraphstyle_getparagraphspacing) | Obtains the paragraph spacing in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTextVerticalAlign(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextVerticalAlignment verticalAlignment)](#oh_arkui_paragraphstyle_settextverticalalign) | Sets the vertical text alignment method in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTextVerticalAlign(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextVerticalAlignment* verticalAlignment)](#oh_arkui_paragraphstyle_gettextverticalalign) | Obtains the vertical text alignment method in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_RegisterOnDrawLeadingMarginCallback(OH_ArkUI_ParagraphStyle* paragraphStyle, void(*onDraw)(ArkUI_DrawContext* context, OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo))](#oh_arkui_paragraphstyle_registerondrawleadingmargincallback) | Registers the callback function triggered when the paragraph indentation is drawn in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_RegisterOnGetLeadingMarginCallback(OH_ArkUI_ParagraphStyle* paragraphStyle, float(*leadingMargin)())](#oh_arkui_paragraphstyle_registerongetleadingmargincallback) | Sets the callback function triggered when the paragraph indentation distance is obtained in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTextDirection(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextDirection textDirection)](#oh_arkui_paragraphstyle_settextdirection) | Sets the text direction in the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTextDirection(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextDirection* textDirection)](#oh_arkui_paragraphstyle_gettextdirection) | Obtains the text direction in the paragraph style. |
| [OH_ArkUI_GestureStyle* OH_ArkUI_GestureStyle_Create()](#oh_arkui_gesturestyle_create) | Creates an [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object. |
| [void OH_ArkUI_GestureStyle_Destroy(OH_ArkUI_GestureStyle* gestureStyle)](#oh_arkui_gesturestyle_destroy) | Releases the memory occupied by the [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_GestureStyle_RegisterOnClickCallback(OH_ArkUI_GestureStyle* gestureStyle, void(*onClick)(ArkUI_NodeEvent*))](#oh_arkui_gesturestyle_registeronclickcallback) | Registers the click event callback in the event gesture style. |
| [ArkUI_ErrorCode OH_ArkUI_GestureStyle_RegisterOnLongPressCallback(OH_ArkUI_GestureStyle* gestureStyle, void(*onLongPress)(ArkUI_GestureEvent*))](#oh_arkui_gesturestyle_registeronlongpresscallback) | Registers the long-pressing event callback in the event gesture style. |
| [ArkUI_ErrorCode OH_ArkUI_GestureStyle_RegisterOnTouchCallback(OH_ArkUI_GestureStyle* gestureStyle, void(*onTouch)(ArkUI_NodeEvent*))](#oh_arkui_gesturestyle_registerontouchcallback) | Registers the touch event callback in the event gesture style. |
| [OH_ArkUI_TextShadowStyle* OH_ArkUI_TextShadowStyle_Create()](#oh_arkui_textshadowstyle_create) | Creates an [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object. |
| [void OH_ArkUI_TextShadowStyle_Destroy(OH_ArkUI_TextShadowStyle* textShadowStyle)](#oh_arkui_textshadowstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_TextShadowStyle_SetTextShadow(OH_ArkUI_TextShadowStyle* textShadowStyle, const OH_ArkUI_ShadowOptions** options, uint32_t length)](#oh_arkui_textshadowstyle_settextshadow) | Sets the text shadow options for the text shadow style. |
| [ArkUI_ErrorCode OH_ArkUI_TextShadowStyle_GetTextShadow(const OH_ArkUI_TextShadowStyle* textShadowStyle, OH_ArkUI_ShadowOptions** shadowOptions, uint32_t shadowOptionsSize, uint32_t* writeLength)](#oh_arkui_textshadowstyle_gettextshadow) | Obtains the text shadow options of the text shadow style. |
| [OH_ArkUI_DecorationStyle* OH_ArkUI_DecorationStyle_Create()](#oh_arkui_decorationstyle_create) | Creates an [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| [void OH_ArkUI_DecorationStyle_Destroy(OH_ArkUI_DecorationStyle* decorationStyle)](#oh_arkui_decorationstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetTextDecorationType(OH_ArkUI_DecorationStyle* decorationStyle, ArkUI_TextDecorationType type)](#oh_arkui_decorationstyle_settextdecorationtype) | Sets the decoration type for the text decorative line style. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetTextDecorationType(const OH_ArkUI_DecorationStyle* decorationStyle, ArkUI_TextDecorationType* type)](#oh_arkui_decorationstyle_gettextdecorationtype) | Obtains the decoration type of the text decorative line style. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetColor(OH_ArkUI_DecorationStyle* decorationStyle, uint32_t color)](#oh_arkui_decorationstyle_setcolor) | Sets the decoration color for the text decorative line style. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetColor(const OH_ArkUI_DecorationStyle* decorationStyle, uint32_t* color)](#oh_arkui_decorationstyle_getcolor) | Obtains the decoration color of the text decorative line style. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetTextDecorationStyle(OH_ArkUI_DecorationStyle* decorationStyle, ArkUI_TextDecorationStyle style)](#oh_arkui_decorationstyle_settextdecorationstyle) | Sets the decoration style for the text decorative line style. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetTextDecorationStyle(const OH_ArkUI_DecorationStyle* decorationStyle, ArkUI_TextDecorationStyle* style)](#oh_arkui_decorationstyle_gettextdecorationstyle) | Obtains the decoration style of the text decorative line style. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetThicknessScale(OH_ArkUI_DecorationStyle* decorationStyle, float thicknessScale)](#oh_arkui_decorationstyle_setthicknessscale) | Sets the thickness scaling factor of the text decorative line style. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetThicknessScale(const OH_ArkUI_DecorationStyle* decorationStyle, float* thicknessScale)](#oh_arkui_decorationstyle_getthicknessscale) | Obtains the thickness scaling factor of the text decorative line style. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetEnableMultiType(OH_ArkUI_DecorationStyle* decorationStyle, bool enableMultiType)](#oh_arkui_decorationstyle_setenablemultitype) | Sets whether to enable the display of multiple decorative lines in the text decorative line style. |
| [ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetEnableMultiType(const OH_ArkUI_DecorationStyle* decorationStyle, bool* enableMultiType)](#oh_arkui_decorationstyle_getenablemultitype) | Obtains whether the display of multiple decorative lines is enabled in the text decorative line style. |
| [OH_ArkUI_BaselineOffsetStyle* OH_ArkUI_BaselineOffsetStyle_Create()](#oh_arkui_baselineoffsetstyle_create) | Creates an [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object. |
| [void OH_ArkUI_BaselineOffsetStyle_Destroy(OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle)](#oh_arkui_baselineoffsetstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_BaselineOffsetStyle_SetBaselineOffset(OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle, float baselineOffset)](#oh_arkui_baselineoffsetstyle_setbaselineoffset) | Sets the baseline offset. |
| [ArkUI_ErrorCode OH_ArkUI_BaselineOffsetStyle_GetBaselineOffset(const OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle, float* baselineOffset)](#oh_arkui_baselineoffsetstyle_getbaselineoffset) | Obtains the baseline offset. |
| [OH_ArkUI_LetterSpacingStyle* OH_ArkUI_LetterSpacingStyle_Create()](#oh_arkui_letterspacingstyle_create) | Creates an [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object. |
| [void OH_ArkUI_LetterSpacingStyle_Destroy(OH_ArkUI_LetterSpacingStyle* letterSpacingStyle)](#oh_arkui_letterspacingstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_LetterSpacingStyle_SetLetterSpacing(OH_ArkUI_LetterSpacingStyle* letterSpacingStyle, float letterSpacing)](#oh_arkui_letterspacingstyle_setletterspacing) | Sets the letter spacing. |
| [ArkUI_ErrorCode OH_ArkUI_LetterSpacingStyle_GetLetterSpacing(const OH_ArkUI_LetterSpacingStyle* letterSpacingStyle, float* letterSpacing)](#oh_arkui_letterspacingstyle_getletterspacing) | Obtains the letter spacing. |
| [OH_ArkUI_LineHeightStyle* OH_ArkUI_LineHeightStyle_Create()](#oh_arkui_lineheightstyle_create) | Creates an [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object. |
| [void OH_ArkUI_LineHeightStyle_Destroy(OH_ArkUI_LineHeightStyle* lineHeightStyle)](#oh_arkui_lineheightstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_LineHeightStyle_SetLineHeight(OH_ArkUI_LineHeightStyle* lineHeightStyle, float lineHeight)](#oh_arkui_lineheightstyle_setlineheight) | Sets the line height. |
| [ArkUI_ErrorCode OH_ArkUI_LineHeightStyle_GetLineHeight(const OH_ArkUI_LineHeightStyle* lineHeightStyle, float* lineHeight)](#oh_arkui_lineheightstyle_getlineheight) | Obtains the line height. |
| [ArkUI_ErrorCode OH_ArkUI_LineHeightStyle_SetLineHeightMultiple(OH_ArkUI_LineHeightStyle* lineHeightStyle, float lineHeightMultiple)](#oh_arkui_lineheightstyle_setlineheightmultiple) | Sets a line height multiplier. |
| [ArkUI_ErrorCode OH_ArkUI_LineHeightStyle_GetLineHeightMultiple(const OH_ArkUI_LineHeightStyle* lineHeightStyle, float* lineHeightMultiple)](#oh_arkui_lineheightstyle_getlineheightmultiple) | Obtains the line height multiplier. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetLineSpacingStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_LineSpacingStyle* lineSpacingStyle)](#oh_arkui_spanstyle_setlinespacingstyle) | Sets a line spacing style for the styled string style object. |
| [ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetLineSpacingStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_LineSpacingStyle* lineSpacingStyle)](#oh_arkui_spanstyle_getlinespacingstyle) | Obtains the line spacing style of the styled string style object. |
| [OH_ArkUI_LineSpacingStyle* OH_ArkUI_LineSpacingStyle_Create()](#oh_arkui_linespacingstyle_create) | Creates an [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object. |
| [void OH_ArkUI_LineSpacingStyle_Destroy(OH_ArkUI_LineSpacingStyle* lineSpacingStyle)](#oh_arkui_linespacingstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_LineSpacingStyle_SetLineSpacing(OH_ArkUI_LineSpacingStyle* lineSpacingStyle, float lineSpacing)](#oh_arkui_linespacingstyle_setlinespacing) | Sets line spacing. |
| [ArkUI_ErrorCode OH_ArkUI_LineSpacingStyle_GetLineSpacing(const OH_ArkUI_LineSpacingStyle* lineSpacingStyle, float* lineSpacing)](#oh_arkui_linespacingstyle_getlinespacing) | Obtains line spacing. |
| [ArkUI_ErrorCode OH_ArkUI_LineSpacingStyle_SetOnlyBetweenLines(OH_ArkUI_LineSpacingStyle* lineSpacingStyle, bool onlyBetweenLines)](#oh_arkui_linespacingstyle_setonlybetweenlines) | Sets whether the line spacing takes effect only between lines. |
| [ArkUI_ErrorCode OH_ArkUI_LineSpacingStyle_GetOnlyBetweenLines(const OH_ArkUI_LineSpacingStyle* lineSpacingStyle, bool* onlyBetweenLines)](#oh_arkui_linespacingstyle_getonlybetweenlines) | Obtains whether the line spacing takes effect only between lines. |
| [OH_ArkUI_BackgroundColorStyle* OH_ArkUI_BackgroundColorStyle_Create()](#oh_arkui_backgroundcolorstyle_create) | Creates an [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object. |
| [void OH_ArkUI_BackgroundColorStyle_Destroy(OH_ArkUI_BackgroundColorStyle* style)](#oh_arkui_backgroundcolorstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_BackgroundColorStyle_SetColor(OH_ArkUI_BackgroundColorStyle* style, uint32_t color)](#oh_arkui_backgroundcolorstyle_setcolor) | Sets the background color for the background color style. |
| [ArkUI_ErrorCode OH_ArkUI_BackgroundColorStyle_GetColor(const OH_ArkUI_BackgroundColorStyle* style, uint32_t* color)](#oh_arkui_backgroundcolorstyle_getcolor) | Obtains the background color of the background color style. |
| [ArkUI_ErrorCode OH_ArkUI_BackgroundColorStyle_SetRadius(OH_ArkUI_BackgroundColorStyle* style, float topLeft, float topRight, float bottomLeft, float bottomRight)](#oh_arkui_backgroundcolorstyle_setradius) | Sets the background radii for the background color style. |
| [ArkUI_ErrorCode OH_ArkUI_BackgroundColorStyle_GetRadius(const OH_ArkUI_BackgroundColorStyle* style, float* topLeft, float* topRight, float* bottomLeft, float* bottomRight)](#oh_arkui_backgroundcolorstyle_getradius) | Obtains the background radii of the background color style. |
| [OH_ArkUI_UrlStyle* OH_ArkUI_UrlStyle_Create()](#oh_arkui_urlstyle_create) | Creates an [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object. |
| [void OH_ArkUI_UrlStyle_Destroy(OH_ArkUI_UrlStyle* style)](#oh_arkui_urlstyle_destroy) | Releases the memory occupied by the [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object. |
| [ArkUI_ErrorCode OH_ArkUI_UrlStyle_SetUrl(OH_ArkUI_UrlStyle* style, const char* url)](#oh_arkui_urlstyle_seturl) | Sets the URL content for the URL style. |
| [ArkUI_ErrorCode OH_ArkUI_UrlStyle_GetUrl(const OH_ArkUI_UrlStyle* style, char* buffer, int32_t bufferSize, int32_t* writeLength)](#oh_arkui_urlstyle_geturl) | Obtains the URL content of the URL style. |
| [OH_ArkUI_UserDataSpan* OH_ArkUI_UserDataSpan_Create()](#oh_arkui_userdataspan_create) | Creates an [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object. |
| [void OH_ArkUI_UserDataSpan_Destroy(OH_ArkUI_UserDataSpan* userDataSpan)](#oh_arkui_userdataspan_destroy) | Releases the memory occupied by the [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object. |
| [ArkUI_ErrorCode OH_ArkUI_UserDataSpan_SetUserData(OH_ArkUI_UserDataSpan* userDataSpan, void* userData)](#oh_arkui_userdataspan_setuserdata) | Sets the user data in the user data span style. |
| [ArkUI_ErrorCode OH_ArkUI_UserDataSpan_GetUserData(const OH_ArkUI_UserDataSpan* userDataSpan, void** userData)](#oh_arkui_userdataspan_getuserdata) | Obtains the user data in the user data span style. |
| [OH_ArkUI_CustomSpan* OH_ArkUI_CustomSpan_Create()](#oh_arkui_customspan_create) | Creates an [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object. |
| [void OH_ArkUI_CustomSpan_Destroy(OH_ArkUI_CustomSpan* customSpan)](#oh_arkui_customspan_destroy) | Releases the memory occupied by the [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object. |
| [ArkUI_ErrorCode OH_ArkUI_CustomSpan_RegisterOnMeasureCallback(OH_ArkUI_CustomSpan* customSpan, ArkUI_CustomSpanMetrics*(*onMeasure)(float))](#oh_arkui_customspan_registeronmeasurecallback) | Registers the callback function triggered when metrics are obtained for the custom span. |
| [ArkUI_ErrorCode OH_ArkUI_CustomSpan_RegisterOnDrawCallback(OH_ArkUI_CustomSpan* customSpan, void(*onDraw)(ArkUI_DrawContext*, ArkUI_CustomSpanDrawInfo*))](#oh_arkui_customspan_registerondrawcallback) | Registers the callback function triggered when the custom span is drawn. |
| [OH_ArkUI_ImageAttachment* OH_ArkUI_ImageAttachment_Create()](#oh_arkui_imageattachment_create) | Creates an [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [void OH_ArkUI_ImageAttachment_Destroy(OH_ArkUI_ImageAttachment* imageAttachment)](#oh_arkui_imageattachment_destroy) | Releases the memory occupied by the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetPixelMap(OH_ArkUI_ImageAttachment* imageAttachment, struct OH_PixelmapNative* pixelmap)](#oh_arkui_imageattachment_setpixelmap) | Sets the image data source in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetPixelMap(const OH_ArkUI_ImageAttachment* imageAttachment, struct OH_PixelmapNative** pixelmap)](#oh_arkui_imageattachment_getpixelmap) | Obtains the image data source in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetResource(OH_ArkUI_ImageAttachment* imageAttachment, const char* resource)](#oh_arkui_imageattachment_setresource) | Sets the image resource address in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetResource(const OH_ArkUI_ImageAttachment* imageAttachment, char* buffer, int32_t bufferSize, int32_t* writeLength)](#oh_arkui_imageattachment_getresource) | Obtains the image resource address in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetSizeWidth(OH_ArkUI_ImageAttachment* imageAttachment, float width)](#oh_arkui_imageattachment_setsizewidth) | Sets the image width in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetSizeWidth(const OH_ArkUI_ImageAttachment* imageAttachment, float* width)](#oh_arkui_imageattachment_getsizewidth) | Obtains the image width in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetSizeHeight(OH_ArkUI_ImageAttachment* imageAttachment, float height)](#oh_arkui_imageattachment_setsizeheight) | Sets the image height in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetSizeHeight(const OH_ArkUI_ImageAttachment* imageAttachment, float* height)](#oh_arkui_imageattachment_getsizeheight) | Obtains the image height in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetVerticalAlign(OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_ImageSpanAlignment verticalAlign)](#oh_arkui_imageattachment_setverticalalign) | Sets the image alignment method in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetVerticalAlign(const OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_ImageSpanAlignment* verticalAlign)](#oh_arkui_imageattachment_getverticalalign) | Obtains the image alignment method in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetObjectFit(OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_ObjectFit objectFit)](#oh_arkui_imageattachment_setobjectfit) | Sets the image scaling type in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetObjectFit(const OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_ObjectFit* objectFit)](#oh_arkui_imageattachment_getobjectfit) | Obtains the image scaling type in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetMargin(OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_Margin margin)](#oh_arkui_imageattachment_setmargin) | Sets the image margin in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetMargin(const OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_Margin* margin)](#oh_arkui_imageattachment_getmargin) | Obtains the image margin in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetPadding(OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_Margin padding)](#oh_arkui_imageattachment_setpadding) | Sets the image padding in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetPadding(const OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_Margin* padding)](#oh_arkui_imageattachment_getpadding) | Obtains the image padding in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetBorderRadiuses(OH_ArkUI_ImageAttachment* imageAttachment, float topLeft, float topRight, float bottomLeft, float bottomRight)](#oh_arkui_imageattachment_setborderradiuses) | Sets the image border radii in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetBorderRadiuses(const OH_ArkUI_ImageAttachment* imageAttachment, float* topLeft, float* topRight, float* bottomLeft, float* bottomRight)](#oh_arkui_imageattachment_getborderradiuses) | Obtains the image border radii in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetColorFilter(OH_ArkUI_ImageAttachment* imageAttachment, const float* colorFilter, uint32_t size)](#oh_arkui_imageattachment_setcolorfilter) | Sets the image color filter in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetColorFilter(const OH_ArkUI_ImageAttachment* imageAttachment, float** colorFilter, uint32_t colorFilterSize, uint32_t* writeLength)](#oh_arkui_imageattachment_getcolorfilter) | Obtains the image color filter in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetDrawingColorFilter(OH_ArkUI_ImageAttachment* imageAttachment, const OH_Drawing_ColorFilter* drawingColorFilter)](#oh_arkui_imageattachment_setdrawingcolorfilter) | Sets the image drawing color filter in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetDrawingColorFilter(const OH_ArkUI_ImageAttachment* imageAttachment, OH_Drawing_ColorFilter* drawingColorFilter)](#oh_arkui_imageattachment_getdrawingcolorfilter) | Obtains the image drawing color filter in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetSyncLoad(OH_ArkUI_ImageAttachment* imageAttachment, bool syncLoad)](#oh_arkui_imageattachment_setsyncload) | Sets whether to load the image synchronously in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetSyncLoad(const OH_ArkUI_ImageAttachment* imageAttachment, bool* syncLoad)](#oh_arkui_imageattachment_getsyncload) | Obtains whether the image is loaded synchronously in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetSupportSvg(OH_ArkUI_ImageAttachment* imageAttachment, bool supportSvg)](#oh_arkui_imageattachment_setsupportsvg) | Sets whether to enable the enhanced SVG tag parsing feature in the image style. If this feature is enabled, extended SVG tags and attributes can be parsed. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetSupportSvg(const OH_ArkUI_ImageAttachment* imageAttachment, bool* supportSvg)](#oh_arkui_imageattachment_getsupportsvg) | Obtains whether the enhanced SVG tag parsing feature is enabled in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetResizableSlice(OH_ArkUI_ImageAttachment* imageAttachment, float left, float top, float right, float bottom)](#oh_arkui_imageattachment_setresizableslice) | Sets the image resizable slice in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetResizableSlice(const OH_ArkUI_ImageAttachment* imageAttachment, float* left, float* top, float* right, float* bottom)](#oh_arkui_imageattachment_getresizableslice) | Obtains the image resizable slice in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetResizableLattice(OH_ArkUI_ImageAttachment* imageAttachment, const OH_Drawing_Lattice* lattice)](#oh_arkui_imageattachment_setresizablelattice) | Sets the image resizable lattice in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetResizableLattice(const OH_ArkUI_ImageAttachment* imageAttachment, OH_Drawing_Lattice* lattice)](#oh_arkui_imageattachment_getresizablelattice) | Obtains the image resizable lattice in the image style. |
| [ArkUI_ErrorCode OH_ArkUI_TextEditorChangeEvent_GetRangeBefore(const OH_ArkUI_TextEditorChangeEvent* event, uint32_t* start, uint32_t* end)](#oh_arkui_texteditorchangeevent_getrangebefore) | Obtains the range of the original text to be replaced in the text change information. |
| [ArkUI_ErrorCode OH_ArkUI_TextEditorChangeEvent_GetReplacementStyledString(const OH_ArkUI_TextEditorChangeEvent* event, ArkUI_StyledString_Descriptor* descriptor)](#oh_arkui_texteditorchangeevent_getreplacementstyledstring) | Obtains the styled string used for replacement in the text change information. |
| [ArkUI_ErrorCode OH_ArkUI_TextEditorChangeEvent_GetPreviewStyledString(const OH_ArkUI_TextEditorChangeEvent* event, ArkUI_StyledString_Descriptor* descriptor)](#oh_arkui_texteditorchangeevent_getpreviewstyledstring) | Obtains the styled string of the previewed content in the text change information. |
| [void OH_ArkUI_TextLayoutManager_Dispose(ArkUI_TextLayoutManager* layoutManager)](#oh_arkui_textlayoutmanager_dispose) | Releases the memory occupied by the text layout manager object. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetLineCount(ArkUI_TextLayoutManager* layoutManager, int32_t* outLineCount)](#oh_arkui_textlayoutmanager_getlinecount) | Obtains the number of lines. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetRectsForRange(ArkUI_TextLayoutManager* layoutManager, int32_t start, int32_t end, OH_Drawing_RectWidthStyle widthStyle, OH_Drawing_RectHeightStyle heightStyle, OH_Drawing_TextBox** outTextBoxes)](#oh_arkui_textlayoutmanager_getrectsforrange) | Obtains the drawing area information of characters or placeholders within a specified text range under the given rectangle width and height. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetGlyphPositionAtCoordinate(ArkUI_TextLayoutManager* layoutManager, double dx, double dy, OH_Drawing_PositionAndAffinity** outPos)](#oh_arkui_textlayoutmanager_getglyphpositionatcoordinate) | Obtains the position of the glyph closest to the given coordinates. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetLineMetrics(ArkUI_TextLayoutManager* layoutManager, int32_t lineNumber, OH_Drawing_LineMetrics* outMetrics)](#oh_arkui_textlayoutmanager_getlinemetrics) | Obtains the information about the specified line, including line metrics, text style information, and font properties. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetCharacterPositionAtCoordinate(ArkUI_TextLayoutManager* layoutManager, double dx, double dy, OH_Drawing_PositionAndAffinity** outPos)](#oh_arkui_textlayoutmanager_getcharacterpositionatcoordinate) | Obtains the position information of the character closest to the specified coordinates. The difference between this API and **OH_ArkUI_TextLayoutManager_GetGlyphPositionAtCoordinate** is as follows: This API returns character-level position information, which is applicable to character encoding-based scenarios such as text editing and cursor positioning. **GetGlyphPositionAtCoordinate** returns glyph-level position information, which is applicable to rendering-related precise positioning scenarios. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetGlyphRangeForCharacterRange(ArkUI_TextLayoutManager* layoutManager, OH_Drawing_Range* charRange, OH_Drawing_Range** outGlyphRange, OH_Drawing_Range** outActualCharRange)](#oh_arkui_textlayoutmanager_getglyphrangeforcharacterrange) | Obtains the glyph range generated by the specified character range. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetCharacterRangeForGlyphRange(ArkUI_TextLayoutManager* layoutManager, OH_Drawing_Range* glyphRange, OH_Drawing_Range** outCharRange, OH_Drawing_Range** outActualGlyphRange)](#oh_arkui_textlayoutmanager_getcharacterrangeforglyphrange) | Obtains the character range generated by the specified glyph range. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetCharacterPositionAtCoordinateWithEncoding(ArkUI_TextLayoutManager* layoutManager, double dx, double dy, OH_ArkUI_TextEncoding encoding, OH_Drawing_PositionAndAffinity** outPos)](#oh_arkui_textlayoutmanager_getcharacterpositionatcoordinatewithencoding) | Obtains the position information of the character closest to the specified coordinates based on the specified encoding type. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetGlyphRangeForCharacterRangeWithEncoding(ArkUI_TextLayoutManager* layoutManager, OH_Drawing_Range* charRange, OH_ArkUI_TextEncoding encoding, OH_Drawing_Range** outGlyphRange, OH_Drawing_Range** outActualCharRange)](#oh_arkui_textlayoutmanager_getglyphrangeforcharacterrangewithencoding) | Obtains the glyph range and the actual character range based on the specified encoding type and text character range. |
| [ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetCharacterRangeForGlyphRangeWithEncoding(ArkUI_TextLayoutManager* layoutManager, OH_Drawing_Range* glyphRange, OH_ArkUI_TextEncoding encoding, OH_Drawing_Range** outCharRange, OH_Drawing_Range** outActualGlyphRange)](#oh_arkui_textlayoutmanager_getcharacterrangeforglyphrangewithencoding) | Obtains the character range and the actual glyph range based on the specified encoding type and text glyph range. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetLinearGradient(OH_ArkUI_ParagraphStyle* paragraphStyle, const OH_ArkUI_LinearGradientOptions* linearGradient)](#oh_arkui_paragraphstyle_setlineargradient) | Sets linear gradient for a paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetLinearGradient(const OH_ArkUI_ParagraphStyle* paragraphStyle, OH_ArkUI_LinearGradientOptions* linearGradient)](#oh_arkui_paragraphstyle_getlineargradient) | Obtains the linear gradient of the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetRadialGradient(OH_ArkUI_ParagraphStyle* paragraphStyle, const OH_ArkUI_RadialGradientOptions* radialGradient)](#oh_arkui_paragraphstyle_setradialgradient) | Sets radial gradient for a paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetRadialGradient(const OH_ArkUI_ParagraphStyle* paragraphStyle, OH_ArkUI_RadialGradientOptions* radialGradient)](#oh_arkui_paragraphstyle_getradialgradient) | Obtains the radial gradient of the paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTailIndents(OH_ArkUI_ParagraphStyle* paragraphStyle, const float* tailIndents, uint32_t size)](#oh_arkui_paragraphstyle_settailindents) | Sets tail indentation for a paragraph style. |
| [ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTailIndents(const OH_ArkUI_ParagraphStyle* paragraphStyle, float** tailIndents, uint32_t tailIndentsSize, uint32_t* writeLength)](#oh_arkui_paragraphstyle_gettailindents) | Obtains the tail indentation of the paragraph style. |

#### Enum Description

#### OH_ArkUI_StyledStringKey

```
enum OH_ArkUI_StyledStringKey
```

**Description**

Enumerates the styles of a styled string.

**Since**: 24

| Value | Description |
| --- | --- |
| OH_ARKUI_STYLEDSTRINGKEY_UNSPECIFIED = -1 | No style is specified. |
| OH_ARKUI_STYLEDSTRINGKEY_FONT = 0 | Text font style. |
| OH_ARKUI_STYLEDSTRINGKEY_DECORATION = 1 | Text decorative line style. |
| OH_ARKUI_STYLEDSTRINGKEY_BASELINE_OFFSET = 2 | Text baseline offset style. |
| OH_ARKUI_STYLEDSTRINGKEY_LETTER_SPACING = 3 | Text letter spacing style. |
| OH_ARKUI_STYLEDSTRINGKEY_TEXT_SHADOW = 4 | Text shadow style. |
| OH_ARKUI_STYLEDSTRINGKEY_LINE_HEIGHT = 5 | Text line height style. |
| OH_ARKUI_STYLEDSTRINGKEY_BACKGROUND_COLOR = 6 | Text background color style. |
| OH_ARKUI_STYLEDSTRINGKEY_URL = 7 | URL style. |
| OH_ARKUI_STYLEDSTRINGKEY_LINE_SPACING = 8 | Text line spacing style. **Since**: 26.0.0 |
| OH_ARKUI_STYLEDSTRINGKEY_GESTURE = 100 | Gesture style. |
| OH_ARKUI_STYLEDSTRINGKEY_PARAGRAPH_STYLE = 200 | Text paragraph style. |
| OH_ARKUI_STYLEDSTRINGKEY_IMAGE = 300 | Image style. |
| OH_ARKUI_STYLEDSTRINGKEY_CUSTOM_SPAN = 400 | Custom span style. |
| OH_ARKUI_STYLEDSTRINGKEY_USER_DATA = 500 | User data span style. |

#### OH_ArkUI_SuperscriptStyle

```
enum OH_ArkUI_SuperscriptStyle
```

**Description**

Enumerates the text superscript and subscript styles.

**Since**: 24

| Value | Description |
| --- | --- |
| OH_ARKUI_SUPERSCRIPTSTYLE_NORMAL = 0 | Normal text style, which is applicable to common text scenarios that do not require the superscript or subscript effect. |
| OH_ARKUI_SUPERSCRIPTSTYLE_SUPERSCRIPT = 1 | Superscript text style, which is applicable to scenarios such as exponent representation (for example, x²) in mathematical formulas or footnote reference marks. |
| OH_ARKUI_SUPERSCRIPTSTYLE_SUBSCRIPT = 2 | Subscript text style, which is applicable to scenarios such as element subscript representation (for example, H₂O) in chemical formulas or subscript representation of mathematical variables. |

#### OH_ArkUI_TextEncoding

```
enum OH_ArkUI_TextEncoding
```

**Description**

Enumerates the text encoding types supported by the text layout query API.

**Since**: 26.0.0

| Value | Description |
| --- | --- |
| OH_ARKUI_TEXT_ENCODING_UTF8 = 0 | UTF-8 encoding. The character position or range is calculated based on the UTF-8 byte offset. |
| OH_ARKUI_TEXT_ENCODING_UTF16 = 1 | UTF-16 encoding. The character position or range is calculated based on the UTF-16 code unit offset. |

#### Function Description

#### OH_ArkUI_StyledString_Create()

```
ArkUI_StyledString* OH_ArkUI_StyledString_Create(OH_Drawing_TypographyStyle* style, OH_Drawing_FontCollection* collection)
```

**Description**

Creates a pointer to the **ArkUI_StyledString** object.

When the object is no longer used, call [OH_ArkUI_StyledString_Destroy](#oh_arkui_styledstring_destroy) to destroy it.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_TypographyStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-typographystyle)* style | Pointer to an **OH_Drawing_TypographyStyle** object, obtained using [OH_Drawing_CreateTypographyStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_createtypographystyle). |
| [OH_Drawing_FontCollection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontcollection)* collection | Pointer to an **OH_Drawing_FontCollection** object, obtained using [OH_Drawing_CreateFontCollection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-collection-h#oh_drawing_createfontcollection). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring)* | Pointer to the created **ArkUI_StyledString** object. If a null pointer is returned, the creation fails. The possible causes include insufficient memory or invalid parameters (for example, the **style** or **collection** parameter is a null pointer). |

#### OH_ArkUI_StyledString_Destroy()

```
void OH_ArkUI_StyledString_Destroy(ArkUI_StyledString* handle)
```

**Description**

Releases the memory occupied by the **ArkUI_StyledString** object.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring)* handle | Pointer to an **ArkUI_StyledString** object. |

#### OH_ArkUI_StyledString_PushTextStyle()

```
void OH_ArkUI_StyledString_PushTextStyle(ArkUI_StyledString* handle, OH_Drawing_TextStyle* style)
```

**Description**

Pushes a text style to the top of the style stack of a styled string.

The style pushed by calling this API must be popped out of the stack by calling [OH_ArkUI_StyledString_PopTextStyle](#oh_arkui_styledstring_poptextstyle) after being used. The style that is not popped out of the stack will continuously affect the subsequent text layout. The typical usage process is as follows: **PushTextStyle** → **AddText** → **PopTextStyle**.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring)* handle | Pointer to an **ArkUI_StyledString** object. |
| [OH_Drawing_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-textstyle)* style | Pointer to the [OH_Drawing_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-textstyle) object, which is created by [OH_Drawing_CreateTextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_createtextstyle). |

#### OH_ArkUI_StyledString_AddText()

```
void OH_ArkUI_StyledString_AddText(ArkUI_StyledString* handle, const char* content)
```

**Description**

Adds text for a styled string. The added text uses the typesetting style at the top of the current stack. The style is pushed by [OH_ArkUI_StyledString_PushTextStyle](#oh_arkui_styledstring_pushtextstyle). After the style at the top of the stack is popped out of the stack through [OH_ArkUI_StyledString_PopTextStyle](#oh_arkui_styledstring_poptextstyle), the text added later will use the new style at the top.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring)* handle | Pointer to an **ArkUI_StyledString** object. |
| const char* content | Pointer to the text content. |

#### OH_ArkUI_StyledString_PopTextStyle()

```
void OH_ArkUI_StyledString_PopTextStyle(ArkUI_StyledString* handle)
```

**Description**

Pops the style at the top of the style stack of a styled string.

This API must be called after [OH_ArkUI_StyledString_PushTextStyle](#oh_arkui_styledstring_pushtextstyle) to remove the previously pushed style from the stack. Calling this API on an empty stack has no effect.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring)* handle | Pointer to an **ArkUI_StyledString** object. |

#### OH_ArkUI_StyledString_CreateTypography()

```
OH_Drawing_Typography* OH_ArkUI_StyledString_CreateTypography(ArkUI_StyledString* handle)
```

**Description**

Creates a pointer to the [OH_Drawing_Typography](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-typography) object based on an **ArkUI_StyledString** object for text measurement and typesetting in advance.

The lifecycle of the [OH_Drawing_Typography](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-typography) object is managed by the application. When destroying the object, the application needs to call the **reset** method for [NODE_TEXT_CONTENT_WITH_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-text#node_text_content_with_styled_string) to prevent crashes caused by wild pointers.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring)* handle | Pointer to an **ArkUI_StyledString** object. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_Drawing_Typography](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-typography)* | Pointer to the **OH_Drawing_Typography** object. If a null pointer is returned, the creation fails because the **handle** parameter is a null pointer. |

#### OH_ArkUI_StyledString_AddPlaceholder()

```
void OH_ArkUI_StyledString_AddPlaceholder(ArkUI_StyledString* handle, OH_Drawing_PlaceholderSpan* placeholder)
```

**Description**

Adds a placeholder to reserve a blank area with the specified width and height or embed custom content in a styled string. The size and other information are specified by [OH_Drawing_PlaceholderSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-placeholderspan).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring)* handle | Pointer to an **ArkUI_StyledString** object. |
| [OH_Drawing_PlaceholderSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-placeholderspan)* placeholder | Pointer to an **OH_Drawing_PlaceholderSpan** object. |

#### OH_ArkUI_StyledString_Descriptor_Create()

```
ArkUI_StyledString_Descriptor* OH_ArkUI_StyledString_Descriptor_Create(void)
```

**Description**

Creates an **ArkUI_StyledString_Descriptor** object.

When the object is no longer used, call [OH_ArkUI_StyledString_Descriptor_Destroy](#oh_arkui_styledstring_descriptor_destroy) to destroy it.

**Since**: 14

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* | Pointer to the **ArkUI_StyledString_Descriptor** object, which is used to store the text and style information of the styled string. |

#### OH_ArkUI_StyledString_Descriptor_Destroy()

```
void OH_ArkUI_StyledString_Descriptor_Destroy(ArkUI_StyledString_Descriptor* descriptor)
```

**Description**

Releases the memory occupied by the **ArkUI_StyledString_Descriptor** object.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to an **ArkUI_StyledString_Descriptor** object. |

#### OH_ArkUI_UnmarshallStyledStringDescriptor()

```
int32_t OH_ArkUI_UnmarshallStyledStringDescriptor(uint8_t* buffer, size_t bufferSize, ArkUI_StyledString_Descriptor* descriptor)
```

**Description**

Unmarshals a byte array containing styled string information into a styled string.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| uint8_t* buffer | Pointer to the byte array to be deserialized. |
| size_t bufferSize | Length of the byte array. |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to an **ArkUI_StyledString_Descriptor** object. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. The possible causes are that the input parameter is a null pointer or the parameter value is not within the valid range. Ensure that the parameter is valid. |

#### OH_ArkUI_MarshallStyledStringDescriptor()

```
int32_t OH_ArkUI_MarshallStyledStringDescriptor(uint8_t* buffer, size_t bufferSize, ArkUI_StyledString_Descriptor* descriptor, size_t* resultSize)
```

**Description**

Marshals the styled string information into a byte array.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| uint8_t* buffer | Pointer to the byte array where the serialized data will be stored. |
| size_t bufferSize | Length of the byte array. |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to an **ArkUI_StyledString_Descriptor** object. |
| size_t* resultSize | Pointer to the actual length of the resulting byte array after deserialization. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. The possible causes are that the input parameter is a null pointer or the parameter value is not within the valid range. Ensure that the parameter is valid. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. The possible causes are that the styled string object has been destroyed or not correctly created. Ensure that a valid styled string object is used. |

#### OH_ArkUI_ConvertToHtml()

```
const char* OH_ArkUI_ConvertToHtml(ArkUI_StyledString_Descriptor* descriptor)
```

**Description**

Converts styled string information into HTML.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to an **ArkUI_StyledString_Descriptor** object. |

**Return value**

| Type | Description |
| --- | --- |
| const char* | Pointer to HTML. This pointer is internally managed and is released when [OH_ArkUI_StyledString_Descriptor_Destroy()](#oh_arkui_styledstring_descriptor_destroy) is called. |

#### OH_ArkUI_StyledString_Descriptor_CreateWithString()

```
ArkUI_StyledString_Descriptor* OH_ArkUI_StyledString_Descriptor_CreateWithString(const char* value, const OH_ArkUI_SpanStyle** styles, int32_t length)
```

**Description**

Creates an [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object of the plain text content type.

When the object is no longer used, call [OH_ArkUI_StyledString_Descriptor_Destroy](#oh_arkui_styledstring_descriptor_destroy) to destroy it.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const char* value | Pointer to the plain text content of the styled string. |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)** styles | Double pointer to the style set of the styled string, which points to an [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object array. Before using each **OH_ArkUI_SpanStyle** object in the array, you need to call [OH_ArkUI_SpanStyle_SetStart](#oh_arkui_spanstyle_setstart) and [OH_ArkUI_SpanStyle_SetLength](#oh_arkui_spanstyle_setlength) to set the usage scope of the style. |
| int32_t length | Number of elements in the style object array. The value range is [0, +∞). The value must be the same as the actual length of the array to which the passed **styles** pointer points. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* | Pointer to the created [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. If a null pointer is returned, the creation fails because the input parameter is a null pointer or the parameter value is invalid. |

#### OH_ArkUI_StyledString_Descriptor_CreateWithImageAttachment()

```
ArkUI_StyledString_Descriptor* OH_ArkUI_StyledString_Descriptor_CreateWithImageAttachment(const OH_ArkUI_ImageAttachment* value)
```

**Description**

Creates an [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object of the image content type.

When the object is no longer used, call [OH_ArkUI_StyledString_Descriptor_Destroy](#oh_arkui_styledstring_descriptor_destroy) to destroy it.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* value | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* | Pointer to the created [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. If a null pointer is returned, the creation fails because the input parameter is a null pointer or the parameter value is invalid. |

#### OH_ArkUI_StyledString_Descriptor_CreateWithCustomSpan()

```
ArkUI_StyledString_Descriptor* OH_ArkUI_StyledString_Descriptor_CreateWithCustomSpan(const OH_ArkUI_CustomSpan* value)
```

**Description**

Creates an [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object of the custom span content type.

When the object is no longer used, call [OH_ArkUI_StyledString_Descriptor_Destroy](#oh_arkui_styledstring_descriptor_destroy) to destroy it.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan)* value | Pointer to the [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* | Pointer to the created [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. If a null pointer is returned, the creation fails because the input parameter is a null pointer or the parameter value is invalid. |

#### OH_ArkUI_StyledString_Descriptor_GetLength()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_GetLength(const ArkUI_StyledString_Descriptor* descriptor, int32_t* length)
```

**Description**

Obtains the length of a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| int32_t* length | Pointer to the output parameter, which is used to receive the length of the styled string. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. The possible causes are that the **descriptor** or **length** is a null pointer. Ensure that the parameter is valid. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. The possible causes are that the styled string object has been destroyed or not correctly created. Ensure that a valid styled string object is used. |

#### OH_ArkUI_StyledString_Descriptor_GetString()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_GetString(const ArkUI_StyledString_Descriptor* descriptor, char* buffer, int32_t bufferSize, int32_t* writeLength)
```

**Description**

Obtains the text content of a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| char* buffer | Pointer to the buffer for storing the text content in the memory. You need to allocate the memory. |
| int32_t bufferSize | Buffer size. |
| int32_t* writeLength | Pointer to the length of the data actually written to the buffer if [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned. Pointer to the minimum length required for writing the entire string to the buffer if [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. The possible causes are that the **descriptor**, **buffer**, or **writeLength** is a null pointer. Ensure that the parameter is valid. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. The possible causes are that the styled string object has been destroyed or not correctly created. Ensure that a valid styled string object is used. Returns [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the provided buffer size is less than the length of the data to be written. To solve this issue, obtain the minimum buffer size using the **writeLength** parameter, allocate a buffer of sufficient size, and call the API again. |

#### OH_ArkUI_StyledString_Descriptor_IsEqual()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_IsEqual(const ArkUI_StyledString_Descriptor* firstDescriptor, const ArkUI_StyledString_Descriptor* secondDescriptor, bool* isEqual)
```

**Description**

Checks whether a styled string is the same as another styled string. The two styled strings are the same if they have the same text and style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* firstDescriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* secondDescriptor | Pointer to another [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| bool* isEqual | Pointer to the **isEqual** parameter indicating whether the two styled strings are the same. **true** if the two are the same; returns **false** otherwise. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_SubStyledString()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_SubStyledString(const ArkUI_StyledString_Descriptor* descriptor, ArkUI_StyledString_Descriptor* subDescriptor, uint32_t start, uint32_t length)
```

**Description**

Obtains a sub-styled string of a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* subDescriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) sub-styled string object. |
| uint32_t start | Start position of the sub-styled string. The value range is [0, Length of the styled string]. If the value is out of range, **ARKUI_ERROR_CODE_PARAM_INVALID** is returned. |
| uint32_t length | Length of the sub-styled string. The value range is [0, difference between the length of the styled string and the value of **start**]. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_GetStyles()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_GetStyles(const ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length, OH_ArkUI_StyledStringKey styledKey, OH_ArkUI_SpanStyle** styles, uint32_t stylesSize, uint32_t* writeLength)
```

**Description**

Obtains the style set within a specified range of a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| uint32_t start | Start position of the specified range. The value range is [0, length of the styled string]. |
| uint32_t length | Length of the specified range. The value range is [0, difference between the length of the styled string and the value of **start**]. |
| [OH_ArkUI_StyledStringKey](#oh_arkui_styledstringkey) styledKey | Style type to be obtained. The value is an enumeration in [OH_ArkUI_StyledStringKey](#oh_arkui_styledstringkey). |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)** styles | Pointer to the buffer of the style object array. |
| uint32_t stylesSize | Size of the buffer for the style object array. |
| uint32_t* writeLength | Pointer to the actual size of the array of the style object obtained from the styled string. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_FromHtml()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_FromHtml(ArkUI_StyledString_Descriptor* descriptor, const char* html)
```

**Description**

Converts an HTML string to a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| const char* html | Pointer to the HTML string to be converted into a styled string. Currently, the following HTML tags can be converted: <p>, <span>, <img>, <br>, <strong>, <b>, <a>, <i>, <em>, <s>, <u>, <del>, <sup>, <sub>, <cite>, <dfn>, <small>, <h1>, <h2>, <h3>, <h4>, <h5>, <h6>, <ol>, <ul>, and <li>. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_ReplaceString()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_ReplaceString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length, const char* string)
```

**Description**

Replaces the text within a specified range of a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| uint32_t start | Start position of the specified range. The value range is [0, length of the styled string]. |
| uint32_t length | Length of the specified range. The value range is [0, difference between the length of the styled string and the value of **start**]. |
| const char* string | Pointer to the string to replace the content in the target range. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_InsertString()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_InsertString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, const char* string)
```

**Description**

Inserts text at a specified position of a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| uint32_t start | Insertion position. The value range is [0, length of the styled string]. |
| const char* string | Pointer to the string to insert. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_RemoveString()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_RemoveString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length)
```

**Description**

Removes the text within a specified range of a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| uint32_t start | Start position of the specified range. The value range is [0, length of the styled string]. |
| uint32_t length | Length of the specified range. The value range is [0, difference between the length of the styled string and the value of **start**]. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_ReplaceStyle()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_ReplaceStyle(ArkUI_StyledString_Descriptor* descriptor, const OH_ArkUI_SpanStyle* spanStyle)
```

**Description**

Replaces the style within a specified range of a styled string. The difference between this API and [OH_ArkUI_StyledString_Descriptor_SetStyle](#oh_arkui_styledstring_descriptor_setstyle) is as follows: **ReplaceStyle** clears all existing styles of all types within the specified range and then sets a new style. **SetStyle** sets a style for the specified range and replaces only the existing style of the same type, without affecting other types of styles. You are advised to use **ReplaceStyle** when you need to completely replace the existing style and use **SetStyle** when you need to add a style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. You need to call [OH_ArkUI_SpanStyle_SetStart](#oh_arkui_spanstyle_setstart) and [OH_ArkUI_SpanStyle_SetLength](#oh_arkui_spanstyle_setlength) to set the target range in the object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_SetStyle()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_SetStyle(ArkUI_StyledString_Descriptor* descriptor, const OH_ArkUI_SpanStyle* spanStyle)
```

**Description**

Sets a new style for a specified range of a styled string. The difference between this API and [OH_ArkUI_StyledString_Descriptor_ReplaceStyle](#oh_arkui_styledstring_descriptor_replacestyle) is as follows: **SetStyle** sets a style for a specified range and replaces only the existing style of the same type, without affecting other types of styles. It is applicable to scenarios where styles are overlaid. **ReplaceStyle** clears all existing styles of all types within the specified range and then sets a new style. It is applicable to scenarios where existing styles need to be completely replaced.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. You need to call [OH_ArkUI_SpanStyle_SetStart](#oh_arkui_spanstyle_setstart) and [OH_ArkUI_SpanStyle_SetLength](#oh_arkui_spanstyle_setlength) to set the target range in the object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_RemoveStyle()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_RemoveStyle(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length, OH_ArkUI_StyledStringKey styledKey)
```

**Description**

Removes the specified style for a specified range of a styled string.

After the style is removed, the default style of the corresponding attribute of the **TextEditor** component is used. For example, after the text style is cleared, the default font style of the **TextEditor** component is used.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| uint32_t start | Start position of the specified range. The value range is [0, length of the styled string]. |
| uint32_t length | Length of the specified range. The value range is [0, difference between the length of the styled string and the value of **start**]. |
| [OH_ArkUI_StyledStringKey](#oh_arkui_styledstringkey) styledKey | Style type. The value is an enumeration in [OH_ArkUI_StyledStringKey](#oh_arkui_styledstringkey). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_ClearStyles()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_ClearStyles(ArkUI_StyledString_Descriptor* descriptor)
```

**Description**

Clears all styles of a styled string.

After all styles are cleared, the default style of the corresponding attribute of the **TextEditor** component is used. For example, after the text style is cleared, the default font style of the **TextEditor** component is used.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_ReplaceStyledString()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_ReplaceStyledString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, uint32_t length, const ArkUI_StyledString_Descriptor* other)
```

**Description**

Replaces the styled string within a specified range.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| uint32_t start | Start position of the specified range. The value range is [0, length of the styled string]. |
| uint32_t length | Length of the specified range. The value range is [0, difference between the length of the styled string and the value of **start**]. |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* other | Pointer to the new [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_InsertStyledString()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_InsertStyledString(ArkUI_StyledString_Descriptor* descriptor, uint32_t start, const ArkUI_StyledString_Descriptor* other)
```

**Description**

Inserts a new styled string at a specified position of a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| uint32_t start | Insertion position. The value range is [0, length of the styled string]. |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* other | Pointer to the new [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_AppendStyledString()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_AppendStyledString(ArkUI_StyledString_Descriptor* descriptor, const ArkUI_StyledString_Descriptor* other)
```

**Description**

Appends a new styled string to the end of a styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* other | Pointer to the new [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_StyledString_Descriptor_InvalidateCustomSpan()

```
ArkUI_ErrorCode OH_ArkUI_StyledString_Descriptor_InvalidateCustomSpan(const ArkUI_StyledString_Descriptor* descriptor)
```

**Description**

Actively refreshes the custom span in a styled string.

Calling this API immediately triggers the callback function registered on the custom span using [OH_ArkUI_CustomSpan_RegisterOnDrawCallback](#oh_arkui_customspan_registerondrawcallback).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_INVALID_STYLED_STRING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the styled string is invalid. |

#### OH_ArkUI_TextStyle_Create()

```
OH_ArkUI_TextStyle* OH_ArkUI_TextStyle_Create()
```

**Description**

Creates an [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object.

When the object is no longer used, call [OH_ArkUI_TextStyle_Destroy](#oh_arkui_textstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object, which is used to define the text font style. |

#### OH_ArkUI_TextStyle_Destroy()

```
void OH_ArkUI_TextStyle_Destroy(OH_ArkUI_TextStyle* textStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |

#### OH_ArkUI_TextStyle_SetFontColor()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontColor(OH_ArkUI_TextStyle* textStyle, uint32_t fontColor)
```

**Description**

Sets text color for a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| uint32_t fontColor | Font color, in 0xARGB format. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_GetFontColor()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontColor(const OH_ArkUI_TextStyle* textStyle, uint32_t* fontColor)
```

**Description**

Obtains the text color of a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| uint32_t* fontColor | Pointer to the font color, in 0xARGB format. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_SetFontFamily()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontFamily(OH_ArkUI_TextStyle* textStyle, const char* fontFamily)
```

**Description**

Sets a font family for a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| const char* fontFamily | Pointer to the font family, containing the font names to be set. Different font names are separated by commas (,). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_GetFontFamily()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontFamily(const OH_ArkUI_TextStyle* textStyle, char* buffer, int32_t bufferSize, int32_t* writeLength)
```

**Description**

Obtains the font family of a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| char* buffer | Pointer to the buffer for storing the font family in the memory. You need to allocate the memory. |
| int32_t bufferSize | Maximum number of characters that can be written to the buffer. |
| int32_t* writeLength | Pointer to the length of the string actually written to the buffer if [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned. Pointer to the minimum length required for writing the entire string to the buffer if [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the provided buffer size is less than the length of the data to be written. To solve this issue, obtain the minimum buffer size using the **writeLength** parameter, allocate a buffer of sufficient size, and call the API again. |

#### OH_ArkUI_TextStyle_SetFontSize()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontSize(OH_ArkUI_TextStyle* textStyle, float fontSize)
```

**Description**

Sets font size for a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| float fontSize | Font size, in vp. The value range is [0, +∞). If a negative value is passed, the default font size is used. The default value is 16 vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_GetFontSize()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontSize(const OH_ArkUI_TextStyle* textStyle, float* fontSize)
```

**Description**

Obtains the font size of a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| float* fontSize | Pointer to the font size, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_SetFontWeight()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontWeight(OH_ArkUI_TextStyle* textStyle, uint32_t fontWeight)
```

**Description**

Sets font weight for a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| uint32_t fontWeight | Font weight. The value is an enumerated value of [ArkUI_FontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#arkui_fontweight). The default value is **ARKUI_FONT_WEIGHT_W400**. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_GetFontWeight()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontWeight(const OH_ArkUI_TextStyle* textStyle, uint32_t* fontWeight)
```

**Description**

Obtains the font weight of a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| uint32_t* fontWeight | Pointer to the font weight. The value is an enumerated value of [ArkUI_FontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#arkui_fontweight). The default value is **ARKUI_FONT_WEIGHT_W400**. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_SetFontStyle()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_SetFontStyle(OH_ArkUI_TextStyle* textStyle, ArkUI_FontStyle fontStyle)
```

**Description**

Sets font style for a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| [ArkUI_FontStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#arkui_fontstyle) fontStyle | Font style. The value is an enumerated value of [ArkUI_FontStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#arkui_fontstyle). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_GetFontStyle()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_GetFontStyle(const OH_ArkUI_TextStyle* textStyle, ArkUI_FontStyle* fontStyle)
```

**Description**

Obtains the font style of a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| [ArkUI_FontStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#arkui_fontstyle)* fontStyle | Pointer to the font style. The value is an enumerated value of [ArkUI_FontStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#arkui_fontstyle). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_SetStrokeWidth()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_SetStrokeWidth(OH_ArkUI_TextStyle* textStyle, float strokeWidth)
```

**Description**

Sets stroke width for a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| float strokeWidth | Stroke width, in vp. The value range is (-∞, +∞). A negative value results in solid text. A positive value results in outlined text. A value of **0** applies no stroke effect. Default value: **0vp**. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_GetStrokeWidth()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_GetStrokeWidth(const OH_ArkUI_TextStyle* textStyle, float* strokeWidth)
```

**Description**

Obtains the stroke width of a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| float* strokeWidth | Pointer to the stroke width, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_SetStrokeColor()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_SetStrokeColor(OH_ArkUI_TextStyle* textStyle, uint32_t strokeColor)
```

**Description**

Sets a stroke color for a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| uint32_t strokeColor | Stroke color, in 0xARGB format. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_GetStrokeColor()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_GetStrokeColor(const OH_ArkUI_TextStyle* textStyle, uint32_t* strokeColor)
```

**Description**

Obtains the stroke color of a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| uint32_t* strokeColor | Pointer to the stroke color, in 0xARGB format. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_SetSuperscript()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_SetSuperscript(OH_ArkUI_TextStyle* textStyle, OH_ArkUI_SuperscriptStyle superscript)
```

**Description**

Sets superscript and subscript styles for a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| [OH_ArkUI_SuperscriptStyle](#oh_arkui_superscriptstyle) superscript | Superscript and subscript styles. The value is an enumerated value of [OH_ArkUI_SuperscriptStyle](#oh_arkui_superscriptstyle). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextStyle_GetSuperscript()

```
ArkUI_ErrorCode OH_ArkUI_TextStyle_GetSuperscript(const OH_ArkUI_TextStyle* textStyle, OH_ArkUI_SuperscriptStyle* superscript)
```

**Description**

Obtains the superscript and subscript styles of a text font style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |
| [OH_ArkUI_SuperscriptStyle](#oh_arkui_superscriptstyle)* superscript | Pointer to the superscript and subscript styles. The value is an enumerated value of [OH_ArkUI_SuperscriptStyle](#oh_arkui_superscriptstyle). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_Create()

```
OH_ArkUI_SpanStyle* OH_ArkUI_SpanStyle_Create()
```

**Description**

Creates an [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object.

When the object is no longer used, call [OH_ArkUI_SpanStyle_Destroy](#oh_arkui_spanstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object, which is used to set the scope and specific style of the styled string. |

#### OH_ArkUI_SpanStyle_Destroy()

```
void OH_ArkUI_SpanStyle_Destroy(OH_ArkUI_SpanStyle* spanStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |

#### OH_ArkUI_SpanStyle_GetStyledKey()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetStyledKey(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_StyledStringKey* styledKey)
```

**Description**

Obtains the style of the styled string object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_StyledStringKey](#oh_arkui_styledstringkey)* styledKey | Pointer to the style type. The value is an enumerated value of [OH_ArkUI_StyledStringKey](#oh_arkui_styledstringkey). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetStart()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetStart(OH_ArkUI_SpanStyle* spanStyle, int32_t start)
```

**Description**

Sets the start position for the styled string object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| int32_t start | Start position of the styled string style object. This parameter must be used together with [OH_ArkUI_SpanStyle_SetLength](#oh_arkui_spanstyle_setlength) to specify the scope where the style takes effect. The value range is [0, Length of the styled string]. If the value is out of the range, **0** is used. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetStart()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetStart(const OH_ArkUI_SpanStyle* spanStyle, int32_t* start)
```

**Description**

Obtains the start position of the styled string object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| int32_t* start | Pointer to the start position of the styled string style object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetLength()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetLength(OH_ArkUI_SpanStyle* spanStyle, int32_t length)
```

**Description**

Sets the length for the styled string object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| int32_t length | Length of the styled string style object. This parameter must be used together with [OH_ArkUI_SpanStyle_SetStart](#oh_arkui_spanstyle_setstart) to specify the scope where the style takes effect. The value range is [0, Difference between the length of the styled string and the value of **start**]. If the value is less than 0 or exceeds the difference between the string length and the value of **start**, it is treated as the difference between the string length and the value of **start**. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetLength()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetLength(const OH_ArkUI_SpanStyle* spanStyle, int32_t* length)
```

**Description**

Obtains the length of the styled string object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| int32_t* length | Pointer to the length of the styled string style object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetTextStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetTextStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_TextStyle* textStyle)
```

**Description**

Sets the text font style for the styled string object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetTextStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetTextStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_TextStyle* textStyle)
```

**Description**

Obtains the text font style of the styled string object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle)* textStyle | Pointer to the [OH_ArkUI_TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetParagraphStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetParagraphStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_ParagraphStyle* paragraphStyle)
```

**Description**

Sets the paragraph style for the styled string object.

- This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **TextStyle** and **GestureStyle**) that have been set will be cleared.
- The style of a paragraph is the one (if any) set for the first element or the paragraph style of the bound component.
- In versions earlier than API version 26.0.0, if the first placeholder in a paragraph of a styled string is **OH_ArkUI_CustomSpan** or **OH_ArkUI_ImageAttachment**, the paragraph style set for the paragraph does not take effect. Since API version 26.0.0, the paragraph style takes effect.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetParagraphStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetParagraphStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_ParagraphStyle* paragraphStyle)
```

**Description**

Obtains the paragraph style of the styled string object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetGestureStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetGestureStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_GestureStyle* gestureStyle)
```

**Description**

Sets the gesture style for the styled string object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **TextStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle)* gestureStyle | Pointer to the [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetGestureStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetGestureStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_GestureStyle* gestureStyle)
```

**Description**

Obtains the gesture style of the styled string object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle)* gestureStyle | Pointer to the [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetTextShadowStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetTextShadowStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_TextShadowStyle* textShadowStyle)
```

**Description**

Sets the text shadow style for the styled string object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle)* textShadowStyle | Pointer to the [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetTextShadowStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetTextShadowStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_TextShadowStyle* textShadowStyle)
```

**Description**

Obtains the text shadow style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle)* textShadowStyle | Pointer to the [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetDecorationStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetDecorationStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_DecorationStyle* decorationStyle)
```

**Description**

Sets the text decorative line style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetDecorationStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetDecorationStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_DecorationStyle* decorationStyle)
```

**Description**

Obtains the text decorative line style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetBaselineOffsetStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetBaselineOffsetStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle)
```

**Description**

Sets the baseline offset style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle)* baselineOffsetStyle | Pointer to the [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetBaselineOffsetStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetBaselineOffsetStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle)
```

**Description**

Obtains the baseline offset style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle)* baselineOffsetStyle | Pointer to the [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetLetterSpacingStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetLetterSpacingStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_LetterSpacingStyle* letterSpacingStyle)
```

**Description**

Sets the letter spacing style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle)* letterSpacingStyle | Pointer to the [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetLetterSpacingStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetLetterSpacingStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_LetterSpacingStyle* letterSpacingStyle)
```

**Description**

Obtains the letter spacing style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle)* letterSpacingStyle | Pointer to the [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetLineHeightStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetLineHeightStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_LineHeightStyle* lineHeightStyle)
```

**Description**

Sets the line height style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle)* lineHeightStyle | Pointer to the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetLineHeightStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetLineHeightStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_LineHeightStyle* lineHeightStyle)
```

**Description**

Obtains the line height style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle)* lineHeightStyle | Pointer to the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetUrlStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetUrlStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_UrlStyle* urlStyle)
```

**Description**

Sets the URL style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle)* urlStyle | Pointer to the [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetUrlStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetUrlStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_UrlStyle* urlStyle)
```

**Description**

Obtains the URL style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle)* urlStyle | Pointer to the [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetBackgroundColorStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetBackgroundColorStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_BackgroundColorStyle* backgroundColorStyle)
```

**Description**

Sets the background color style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle)* backgroundColorStyle | Pointer to the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetBackgroundColorStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetBackgroundColorStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_BackgroundColorStyle* backgroundColorStyle)
```

**Description**

Obtains the background color style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle)* backgroundColorStyle | Pointer to the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetUserDataSpan()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetUserDataSpan(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_UserDataSpan* userDataSpan)
```

**Description**

Sets the user data span style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan)* userDataSpan | Pointer to the [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetUserDataSpan()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetUserDataSpan(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_UserDataSpan* userDataSpan)
```

**Description**

Obtains the user data span style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan)* userDataSpan | Pointer to the [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetCustomSpan()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetCustomSpan(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_CustomSpan* customSpan)
```

**Description**

Sets the custom span style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan)* customSpan | Pointer to the [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetCustomSpan()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetCustomSpan(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_CustomSpan* customSpan)
```

**Description**

Obtains the custom span style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan)* customSpan | Pointer to the [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetImageAttachment()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetImageAttachment(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_ImageAttachment* imageAttachment)
```

**Description**

Sets the image style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetImageAttachment()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetImageAttachment(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_ImageAttachment* imageAttachment)
```

**Description**

Obtains the image style of the styled string style object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_Create()

```
OH_ArkUI_LeadingMarginSpanDrawInfo* OH_ArkUI_LeadingMarginSpanDrawInfo_Create()
```

**Description**

Creates an [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object.

When the object is no longer used, call [OH_ArkUI_LeadingMarginSpanDrawInfo_Destroy](#oh_arkui_leadingmarginspandrawinfo_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object, which is used to define the custom drawing information for paragraph indentation. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_Destroy()

```
void OH_ArkUI_LeadingMarginSpanDrawInfo_Destroy(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_SetX()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetX(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float x)
```

**Description**

Sets the horizontal offset of the current line relative to the component in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| float x | Horizontal offset of the current line relative to the component, in px. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_GetX()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetX(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float* x)
```

**Description**

Obtains the horizontal offset of the current line relative to the component in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| float* x | Pointer to the horizontal offset of the current line relative to the component, in px. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_SetTop()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetTop(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float top)
```

**Description**

Sets the distance between the top of a line and the top edge of the component in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| float top | Distance between the top of a line and the top edge of the component, in px. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_GetTop()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetTop(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float* top)
```

**Description**

Obtains the distance between the top of a line and the top edge of the component in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| float* top | Pointer to the distance between the top of a line and the top edge of the component, in px. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_SetBottom()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetBottom(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float bottom)
```

**Description**

Sets the distance between the bottom of a line and the top edge of the component in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| float bottom | Distance between the bottom of a line and the top edge of the component, in px. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_GetBottom()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetBottom(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float* bottom)
```

**Description**

Obtains the distance between the bottom of a line and the top edge of the component in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| float* bottom | Pointer to the distance between the bottom of a line and the top edge of the component, in px. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_SetBaseline()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetBaseline(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float baseline)
```

**Description**

Sets the distance between the baseline of the current line and the top edge of the component in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| float baseline | Distance between the baseline of the current line and the top edge of the component, in px. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_GetBaseline()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetBaseline(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, float* baseline)
```

**Description**

Obtains the distance between the baseline of the current line and the top edge of the component in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| float* baseline | Pointer to the distance between the baseline of the current line and the top edge of the component, in px. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_SetTextDirection()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetTextDirection(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, ArkUI_TextDirection direction)
```

**Description**

Sets the text direction in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| [ArkUI_TextDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdirection) direction | Text direction. The value is an enumerated value of [ArkUI_TextDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdirection). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_GetTextDirection()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetTextDirection(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, ArkUI_TextDirection* direction)
```

**Description**

Obtains the text direction in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| [ArkUI_TextDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdirection)* direction | Pointer to the text direction. The value is an enumerated value of [ArkUI_TextDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdirection). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_SetStart()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetStart(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, uint32_t start)
```

**Description**

Sets the start index of the current line in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| uint32_t start | Start index of the current line. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_GetStart()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetStart(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, uint32_t* start)
```

**Description**

Obtains the start index of the current line in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| uint32_t* start | Pointer to the start index of the current line. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_SetEnd()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetEnd(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, uint32_t end)
```

**Description**

Sets the end index of the current line in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| uint32_t end | End index of the current line. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_GetEnd()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetEnd(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, uint32_t* end)
```

**Description**

Obtains the end index of the current line in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| uint32_t* end | Pointer to the end index of the current line. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_SetFirst()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_SetFirst(OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, bool first)
```

**Description**

Sets whether the current line is the first line of the paragraph in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| bool first | Whether the current line is the first line of the paragraph. **true** indicates the first line, and **false** indicates the opposite. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LeadingMarginSpanDrawInfo_GetFirst()

```
ArkUI_ErrorCode OH_ArkUI_LeadingMarginSpanDrawInfo_GetFirst(const OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo, bool* first)
```

**Description**

Obtains whether the current line is the first line of the paragraph in the custom drawing information object for paragraph indentation.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo)* drawInfo | Pointer to the [OH_ArkUI_LeadingMarginSpanDrawInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo) object. |
| bool* first | Pointer to the **first** parameter indicating whether the current line is the first line of the paragraph. **true** indicates the first line, and **false** indicates the opposite. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_Create()

```
OH_ArkUI_ParagraphStyle* OH_ArkUI_ParagraphStyle_Create()
```

**Description**

Creates an [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object.

When the object is no longer used, call [OH_ArkUI_ParagraphStyle_Destroy](#oh_arkui_paragraphstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object, which is used to define the paragraph style. |

#### OH_ArkUI_ParagraphStyle_Destroy()

```
void OH_ArkUI_ParagraphStyle_Destroy(OH_ArkUI_ParagraphStyle* paragraphStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |

#### OH_ArkUI_ParagraphStyle_SetTextAlign()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTextAlign(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextAlignment align)
```

**Description**

Sets the horizontal text alignment method in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_TextAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textalignment) align | Horizontal text alignment method. The value is an enumerated value of [ArkUI_TextAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textalignment). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetTextAlign()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTextAlign(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextAlignment* align)
```

**Description**

Obtains the horizontal text alignment method in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_TextAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textalignment)* align | Pointer to the horizontal text alignment method. The value is an enumerated value of [ArkUI_TextAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textalignment). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetTextIndent()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTextIndent(OH_ArkUI_ParagraphStyle* paragraphStyle, float textIndent)
```

**Description**

Sets the first-line text indentation in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| float textIndent | First-line indentation value, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetTextIndent()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTextIndent(const OH_ArkUI_ParagraphStyle* paragraphStyle, float* textIndent)
```

**Description**

Obtains the first-line text indentation in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| float* textIndent | Pointer to the first-line indentation value, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetMaxLines()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetMaxLines(OH_ArkUI_ParagraphStyle* paragraphStyle, int32_t maxLines)
```

**Description**

Sets the maximum number of lines in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| int32_t maxLines | Maximum number of lines. The value range is [0, +∞). If a negative number is passed, there is no limit. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetMaxLines()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetMaxLines(const OH_ArkUI_ParagraphStyle* paragraphStyle, int32_t* maxLines)
```

**Description**

Obtains the maximum number of lines in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| int32_t* maxLines | Pointer to the maximum number of lines. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetOverflow()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetOverflow(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextOverflow overflow)
```

**Description**

Sets the display mode when the paragraph is too long in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_TextOverflow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textoverflow) overflow | Display mode when the paragraph is too long. The value is an enumerated value of [ArkUI_TextOverflow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textoverflow). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetOverflow()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetOverflow(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextOverflow* overflow)
```

**Description**

Obtains the display mode when the paragraph is too long in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_TextOverflow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textoverflow)* overflow | Pointer to the display mode when the paragraph is too long. The value is an enumerated value of [ArkUI_TextOverflow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textoverflow). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetWordBreak()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetWordBreak(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_WordBreak wordBreak)
```

**Description**

Sets the word breaking rule in the paragraph style. Different word breaking policies apply to different scenarios. For details, see the enumerated values of [ArkUI_WordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_wordbreak).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_WordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_wordbreak) wordBreak | Word breaking rule. The value is an enumerated value of [ArkUI_WordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_wordbreak). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetWordBreak()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetWordBreak(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_WordBreak* wordBreak)
```

**Description**

Obtains the word breaking rule in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_WordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_wordbreak)* wordBreak | Pointer to the word breaking rule. The value is an enumerated value of [ArkUI_WordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_wordbreak). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetLeadingMarginPixelMap()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetLeadingMarginPixelMap(OH_ArkUI_ParagraphStyle* paragraphStyle, struct OH_PixelmapNative* pixelmap)
```

**Description**

Sets the PixelMap for paragraph indentation in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| struct [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative)* pixelmap | Pointer to the PixelMap for paragraph indentation. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetLeadingMarginPixelMap()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetLeadingMarginPixelMap(const OH_ArkUI_ParagraphStyle* paragraphStyle, struct OH_PixelmapNative** pixelmap)
```

**Description**

Obtains the PixelMap for paragraph indentation in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| struct [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative)** pixelmap | Double pointer to the PixelMap for paragraph indentation. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetLeadingMarginWidth()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetLeadingMarginWidth(OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t width)
```

**Description**

Sets the width for paragraph indentation in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| uint32_t width | Width for paragraph indentation, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetLeadingMarginWidth()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetLeadingMarginWidth(const OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t* width)
```

**Description**

Obtains the width for paragraph indentation in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| uint32_t* width | Pointer to the width for paragraph indentation, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetLeadingMarginHeight()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetLeadingMarginHeight(OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t height)
```

**Description**

Sets the height for paragraph indentation in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| uint32_t height | Height for paragraph indentation, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetLeadingMarginHeight()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetLeadingMarginHeight(const OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t* height)
```

**Description**

Obtains the height for paragraph indentation in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| uint32_t* height | Pointer to the height for paragraph indentation, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetParagraphSpacing()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetParagraphSpacing(OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t paragraphSpacing)
```

**Description**

Sets the paragraph spacing in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| uint32_t paragraphSpacing | Paragraph spacing, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetParagraphSpacing()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetParagraphSpacing(const OH_ArkUI_ParagraphStyle* paragraphStyle, uint32_t* paragraphSpacing)
```

**Description**

Obtains the paragraph spacing in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| uint32_t* paragraphSpacing | Pointer to the paragraph spacing, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetTextVerticalAlign()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTextVerticalAlign(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextVerticalAlignment verticalAlignment)
```

**Description**

Sets the vertical text alignment method in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_TextVerticalAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textverticalalignment) verticalAlignment | Vertical text alignment method. The value is an enumerated value of [ArkUI_TextVerticalAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textverticalalignment). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetTextVerticalAlign()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTextVerticalAlign(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextVerticalAlignment* verticalAlignment)
```

**Description**

Obtains the vertical text alignment method in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_TextVerticalAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textverticalalignment)* verticalAlignment | Pointer to the vertical text alignment method. The value is an enumerated value of [ArkUI_TextVerticalAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textverticalalignment). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_RegisterOnDrawLeadingMarginCallback()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_RegisterOnDrawLeadingMarginCallback(OH_ArkUI_ParagraphStyle* paragraphStyle, void(*onDraw)(ArkUI_DrawContext* context, OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo))
```

**Description**

Registers the callback function triggered when the paragraph indentation is drawn in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| void(*onDraw)(ArkUI_DrawContext* context, OH_ArkUI_LeadingMarginSpanDrawInfo* drawInfo) | Pointer to the callback function triggered when the paragraph indentation is drawn. Callback parameters: **context** indicates the graphics drawing context, and **drawInfo** indicates the custom drawing information object for paragraph indentation. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_RegisterOnGetLeadingMarginCallback()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_RegisterOnGetLeadingMarginCallback(OH_ArkUI_ParagraphStyle* paragraphStyle, float(*leadingMargin)())
```

**Description**

Sets the callback function triggered when the paragraph indentation distance is obtained in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| float(*leadingMargin)() | Callback function triggered when the paragraph indentation distance is obtained. Pointer to the callback return value, indicating the paragraph indentation distance, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetTextDirection()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTextDirection(OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextDirection textDirection)
```

**Description**

Sets the text direction in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_TextDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdirection) textDirection | Text direction. The value is an enumerated value of [ArkUI_TextDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdirection). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetTextDirection()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTextDirection(const OH_ArkUI_ParagraphStyle* paragraphStyle, ArkUI_TextDirection* textDirection)
```

**Description**

Obtains the text direction in the paragraph style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [ArkUI_TextDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdirection)* textDirection | Pointer to the text direction. The value is an enumerated value of [ArkUI_TextDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdirection). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_GestureStyle_Create()

```
OH_ArkUI_GestureStyle* OH_ArkUI_GestureStyle_Create()
```

**Description**

Creates an [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object.

When the object is no longer used, call [OH_ArkUI_GestureStyle_Destroy](#oh_arkui_gesturestyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle)* | Pointer to the [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object, which is used to define the event gesture style. |

#### OH_ArkUI_GestureStyle_Destroy()

```
void OH_ArkUI_GestureStyle_Destroy(OH_ArkUI_GestureStyle* gestureStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle)* gestureStyle | Pointer to the [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object. |

#### OH_ArkUI_GestureStyle_RegisterOnClickCallback()

```
ArkUI_ErrorCode OH_ArkUI_GestureStyle_RegisterOnClickCallback(OH_ArkUI_GestureStyle* gestureStyle, void(*onClick)(ArkUI_NodeEvent*))
```

**Description**

Registers the click event callback in the event gesture style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle)* gestureStyle | Pointer to the [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object. |
| void(*onClick)(ArkUI_NodeEvent*) | Pointer to the callback function for the click event. Callback parameter: **event** indicates the node event object, which contains information about the click event. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_GestureStyle_RegisterOnLongPressCallback()

```
ArkUI_ErrorCode OH_ArkUI_GestureStyle_RegisterOnLongPressCallback(OH_ArkUI_GestureStyle* gestureStyle, void(*onLongPress)(ArkUI_GestureEvent*))
```

**Description**

Registers the long-pressing event callback in the event gesture style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle)* gestureStyle | Pointer to the [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object. |
| void(*onLongPress)(ArkUI_GestureEvent*) | Pointer to the callback function for the long-pressing event. Callback parameter: **event** indicates the gesture event object, which contains information about the long-pressing event. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_GestureStyle_RegisterOnTouchCallback()

```
ArkUI_ErrorCode OH_ArkUI_GestureStyle_RegisterOnTouchCallback(OH_ArkUI_GestureStyle* gestureStyle, void(*onTouch)(ArkUI_NodeEvent*))
```

**Description**

Registers the touch event callback in the event gesture style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle)* gestureStyle | Pointer to the [OH_ArkUI_GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle) object. |
| void(*onTouch)(ArkUI_NodeEvent*) | Pointer to the callback function for the touch event. Callback parameter: **event** indicates the node event object, which contains information about the touch event. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextShadowStyle_Create()

```
OH_ArkUI_TextShadowStyle* OH_ArkUI_TextShadowStyle_Create()
```

**Description**

Creates an [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object.

When the object is no longer used, call [OH_ArkUI_TextShadowStyle_Destroy](#oh_arkui_textshadowstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle)* | Pointer to the [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object, which is used to define the text shadow style. |

#### OH_ArkUI_TextShadowStyle_Destroy()

```
void OH_ArkUI_TextShadowStyle_Destroy(OH_ArkUI_TextShadowStyle* textShadowStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle)* textShadowStyle | Pointer to the [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object. |

#### OH_ArkUI_TextShadowStyle_SetTextShadow()

```
ArkUI_ErrorCode OH_ArkUI_TextShadowStyle_SetTextShadow(OH_ArkUI_TextShadowStyle* textShadowStyle, const OH_ArkUI_ShadowOptions** options, uint32_t length)
```

**Description**

Sets the text shadow options for the text shadow style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle)* textShadowStyle | Pointer to the [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object. |
| const [OH_ArkUI_ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-shadowoptions)** options | Double pointer to the text shadow options, which points to an array of the [OH_ArkUI_ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-shadowoptions) object. |
| uint32_t length | Number of elements in the array of text shadow options. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextShadowStyle_GetTextShadow()

```
ArkUI_ErrorCode OH_ArkUI_TextShadowStyle_GetTextShadow(const OH_ArkUI_TextShadowStyle* textShadowStyle, OH_ArkUI_ShadowOptions** shadowOptions, uint32_t shadowOptionsSize, uint32_t* writeLength)
```

**Description**

Obtains the text shadow options of the text shadow style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle)* textShadowStyle | Pointer to the [OH_ArkUI_TextShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle) object. |
| [OH_ArkUI_ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-shadowoptions)** shadowOptions | Double pointer to the text shadow options, which points to an array of the [OH_ArkUI_ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-shadowoptions) object. |
| uint32_t shadowOptionsSize | Size of the shadow option buffer. |
| uint32_t* writeLength | Pointer to the number of actual text shadow options in the text shadow style. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_Create()

```
OH_ArkUI_DecorationStyle* OH_ArkUI_DecorationStyle_Create()
```

**Description**

Creates an [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object.

When the object is no longer used, call [OH_ArkUI_DecorationStyle_Destroy](#oh_arkui_decorationstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object, which is used to define the text decorative line style. |

#### OH_ArkUI_DecorationStyle_Destroy()

```
void OH_ArkUI_DecorationStyle_Destroy(OH_ArkUI_DecorationStyle* decorationStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |

#### OH_ArkUI_DecorationStyle_SetTextDecorationType()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetTextDecorationType(OH_ArkUI_DecorationStyle* decorationStyle, ArkUI_TextDecorationType type)
```

**Description**

Sets the decoration type for the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| [ArkUI_TextDecorationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdecorationtype) type | Type of the text decorative line. The value is an enumerated value of [ArkUI_TextDecorationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdecorationtype). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_GetTextDecorationType()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetTextDecorationType(const OH_ArkUI_DecorationStyle* decorationStyle, ArkUI_TextDecorationType* type)
```

**Description**

Obtains the decoration type of the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| [ArkUI_TextDecorationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdecorationtype)* type | Pointer to the type of the text decorative line. The value is an enumerated value of [ArkUI_TextDecorationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdecorationtype). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_SetColor()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetColor(OH_ArkUI_DecorationStyle* decorationStyle, uint32_t color)
```

**Description**

Sets the decoration color for the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| uint32_t color | Decoration color, in 0xARGB format. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_GetColor()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetColor(const OH_ArkUI_DecorationStyle* decorationStyle, uint32_t* color)
```

**Description**

Obtains the decoration color of the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| uint32_t* color | Pointer to the decoration color, in 0xARGB format. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_SetTextDecorationStyle()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetTextDecorationStyle(OH_ArkUI_DecorationStyle* decorationStyle, ArkUI_TextDecorationStyle style)
```

**Description**

Sets the decoration style for the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| [ArkUI_TextDecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdecorationstyle) style | Style of the text decorative line. The value is an enumerated value of [ArkUI_TextDecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdecorationstyle). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_GetTextDecorationStyle()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetTextDecorationStyle(const OH_ArkUI_DecorationStyle* decorationStyle, ArkUI_TextDecorationStyle* style)
```

**Description**

Obtains the decoration style of the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| [ArkUI_TextDecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdecorationstyle)* style | Pointer to the style of the text decorative line. The value is an enumerated value of [ArkUI_TextDecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h#arkui_textdecorationstyle). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_SetThicknessScale()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetThicknessScale(OH_ArkUI_DecorationStyle* decorationStyle, float thicknessScale)
```

**Description**

Sets the thickness scaling factor of the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| float thicknessScale | Scaling factor of the decorative line thickness. The value range is [0, +∞). If a negative number is passed, the value does not take effect. Default value: **1**. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_GetThicknessScale()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetThicknessScale(const OH_ArkUI_DecorationStyle* decorationStyle, float* thicknessScale)
```

**Description**

Obtains the thickness scaling factor of the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| float* thicknessScale | Pointer to the scaling factor of the decorative line thickness. The value range is [0, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_SetEnableMultiType()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_SetEnableMultiType(OH_ArkUI_DecorationStyle* decorationStyle, bool enableMultiType)
```

**Description**

Sets whether to enable the display of multiple decorative lines in the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| bool enableMultiType | Whether to enable the display of multiple decorative lines. If **true** is passed, the display of multiple decorative lines is enabled, allowing multiple types of decorative lines (for example, both underline and strikethrough) to be displayed at the same time. This is applicable to scenarios where a composite decorative effect is required. If **false** is passed, the display of multiple decorative lines is disabled, and only a single type of decorative line is displayed. This is applicable to scenarios where only one type of decorative line is required. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_DecorationStyle_GetEnableMultiType()

```
ArkUI_ErrorCode OH_ArkUI_DecorationStyle_GetEnableMultiType(const OH_ArkUI_DecorationStyle* decorationStyle, bool* enableMultiType)
```

**Description**

Obtains whether the display of multiple decorative lines is enabled in the text decorative line style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle)* decorationStyle | Pointer to the [OH_ArkUI_DecorationStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle) object. |
| bool* enableMultiType | Pointer to the **enableMultiType** parameter indicating whether the display of multiple decorative lines is enabled. **true** indicates the display of multiple decorative lines is enabled; **false** otherwise. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_BaselineOffsetStyle_Create()

```
OH_ArkUI_BaselineOffsetStyle* OH_ArkUI_BaselineOffsetStyle_Create()
```

**Description**

Creates an [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object.

When the object is no longer used, call [OH_ArkUI_BaselineOffsetStyle_Destroy](#oh_arkui_baselineoffsetstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle)* | Pointer to the [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object, which is used to define the baseline offset style. |

#### OH_ArkUI_BaselineOffsetStyle_Destroy()

```
void OH_ArkUI_BaselineOffsetStyle_Destroy(OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle)* baselineOffsetStyle | Pointer to the [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object. |

#### OH_ArkUI_BaselineOffsetStyle_SetBaselineOffset()

```
ArkUI_ErrorCode OH_ArkUI_BaselineOffsetStyle_SetBaselineOffset(OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle, float baselineOffset)
```

**Description**

Sets the baseline offset. This API is applicable to scenarios where the text baseline position needs to be adjusted, for example, positioning the superscript and subscript, and vertically aligning the icon with the text in a line.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle)* baselineOffsetStyle | Pointer to the [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object. |
| float baselineOffset | Baseline offset, in vp. The value range is (-∞, +∞). Positive and negative values correspond to different offset directions. The value **0** indicates no offset. The specific direction effect needs to be determined based on the scenario, such as the superscript and subscript. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_BaselineOffsetStyle_GetBaselineOffset()

```
ArkUI_ErrorCode OH_ArkUI_BaselineOffsetStyle_GetBaselineOffset(const OH_ArkUI_BaselineOffsetStyle* baselineOffsetStyle, float* baselineOffset)
```

**Description**

Obtains the baseline offset.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle)* baselineOffsetStyle | Pointer to the [OH_ArkUI_BaselineOffsetStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle) object. |
| float* baselineOffset | Pointer to the baseline offset, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LetterSpacingStyle_Create()

```
OH_ArkUI_LetterSpacingStyle* OH_ArkUI_LetterSpacingStyle_Create()
```

**Description**

Creates an [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object.

When the object is no longer used, call [OH_ArkUI_LetterSpacingStyle_Destroy](#oh_arkui_letterspacingstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle)* | Pointer to the [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object, which is used to define the letter spacing style. |

#### OH_ArkUI_LetterSpacingStyle_Destroy()

```
void OH_ArkUI_LetterSpacingStyle_Destroy(OH_ArkUI_LetterSpacingStyle* letterSpacingStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle)* letterSpacingStyle | Pointer to the [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object. |

#### OH_ArkUI_LetterSpacingStyle_SetLetterSpacing()

```
ArkUI_ErrorCode OH_ArkUI_LetterSpacingStyle_SetLetterSpacing(OH_ArkUI_LetterSpacingStyle* letterSpacingStyle, float letterSpacing)
```

**Description**

Sets the letter spacing. This API is applicable to scenarios where the text spacing needs to be adjusted, for example, increasing the spacing for titles to improve readability or decreasing the spacing for compact typesetting.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle)* letterSpacingStyle | Pointer to the [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object. |
| float letterSpacing | Letter spacing value, in vp. The value range is (-∞, +∞). A positive value indicates that the letter spacing is increased, a negative value indicates that the letter spacing is decreased, and **0** indicates that the default spacing is used. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LetterSpacingStyle_GetLetterSpacing()

```
ArkUI_ErrorCode OH_ArkUI_LetterSpacingStyle_GetLetterSpacing(const OH_ArkUI_LetterSpacingStyle* letterSpacingStyle, float* letterSpacing)
```

**Description**

Obtains the letter spacing.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle)* letterSpacingStyle | Pointer to the [OH_ArkUI_LetterSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle) object. |
| float* letterSpacing | Pointer to the letter spacing value, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LineHeightStyle_Create()

```
OH_ArkUI_LineHeightStyle* OH_ArkUI_LineHeightStyle_Create()
```

**Description**

Creates an [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object.

When the object is no longer used, call [OH_ArkUI_LineHeightStyle_Destroy](#oh_arkui_lineheightstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle)* | Pointer to the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object, which is used to define the line height style. |

#### OH_ArkUI_LineHeightStyle_Destroy()

```
void OH_ArkUI_LineHeightStyle_Destroy(OH_ArkUI_LineHeightStyle* lineHeightStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle)* lineHeightStyle | Pointer to the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object. |

#### OH_ArkUI_LineHeightStyle_SetLineHeight()

```
ArkUI_ErrorCode OH_ArkUI_LineHeightStyle_SetLineHeight(OH_ArkUI_LineHeightStyle* lineHeightStyle, float lineHeight)
```

**Description**

Sets the line height.

If this API and [OH_ArkUI_LineHeightStyle_SetLineHeightMultiple](#oh_arkui_lineheightstyle_setlineheightmultiple) are used at the same time, only **lineHeightMultiple** takes effect. If the value of **lineHeightMultiple** is less than 0, the setting does not take effect. In this case, use **lineHeight** to set the line height.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle)* lineHeightStyle | Pointer to the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object. |
| float lineHeight | Fixed line height, in vp. If both this parameter and [OH_ArkUI_LineHeightStyle_SetLineHeightMultiple](#oh_arkui_lineheightstyle_setlineheightmultiple) are set, only **lineHeightMultiple** takes effect. If **lineHeightMultiple** is set to a value less than 0, the setting does not take effect. In this case, use **lineHeight** to set the line height. The value range is (-∞, +∞). A negative value indicates that the font size is adaptive. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LineHeightStyle_GetLineHeight()

```
ArkUI_ErrorCode OH_ArkUI_LineHeightStyle_GetLineHeight(const OH_ArkUI_LineHeightStyle* lineHeightStyle, float* lineHeight)
```

**Description**

Obtains the line height.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle)* lineHeightStyle | Pointer to the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object. |
| float* lineHeight | Pointer to the fixed line height, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LineHeightStyle_SetLineHeightMultiple()

```
ArkUI_ErrorCode OH_ArkUI_LineHeightStyle_SetLineHeightMultiple(OH_ArkUI_LineHeightStyle* lineHeightStyle, float lineHeightMultiple)
```

**Description**

Sets a line height multiplier.

- If both **lineHeightMultiple** and **lineHeight** or [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) are set, only **lineHeightMultiple** takes effect. The line height is the product of the height of the font with the maximum size in the line and the multiplier.
- If the value of **lineHeightMultiple** is less than 0, it does not take effect. In this case, use **lineHeight** and [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) to set the line height and line spacing.
- You can set **lineHeight** by calling [OH_ArkUI_LineHeightStyle_SetLineHeight()](#oh_arkui_lineheightstyle_setlineheight).
- When **lineHeightMultiple** is set to **0**, it is equivalent to **1**.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle)* lineHeightStyle | Pointer to the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object. |
| float lineHeightMultiple | Line height multiplier. The value range is [0, +∞). If a negative number is passed, the value does not take effect. If 0 is passed, the value is equivalent to 1. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LineHeightStyle_GetLineHeightMultiple()

```
ArkUI_ErrorCode OH_ArkUI_LineHeightStyle_GetLineHeightMultiple(const OH_ArkUI_LineHeightStyle* lineHeightStyle, float* lineHeightMultiple)
```

**Description**

Obtains the line height multiplier.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle)* lineHeightStyle | Pointer to the [OH_ArkUI_LineHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineheightstyle) object. |
| float* lineHeightMultiple | Pointer to the line height multiplier. The value range is [0, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_SetLineSpacingStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_SetLineSpacingStyle(OH_ArkUI_SpanStyle* spanStyle, const OH_ArkUI_LineSpacingStyle* lineSpacingStyle)
```

**Description**

Sets a line spacing style for the styled string style object.

This operation will replace other styles that have been set in the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. A **SpanStyle** object can hold only one type of style. After a new type of style is set, other types of styles (such as **GestureStyle** and **ParagraphStyle**) that have been set will be cleared.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| const [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle)* lineSpacingStyle | Pointer to the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SpanStyle_GetLineSpacingStyle()

```
ArkUI_ErrorCode OH_ArkUI_SpanStyle_GetLineSpacingStyle(const OH_ArkUI_SpanStyle* spanStyle, OH_ArkUI_LineSpacingStyle* lineSpacingStyle)
```

**Description**

Obtains the line spacing style of the styled string style object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle)* spanStyle | Pointer to the [OH_ArkUI_SpanStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle) object. |
| [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle)* lineSpacingStyle | Pointer to the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object, which is used to define the line spacing style. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LineSpacingStyle_Create()

```
OH_ArkUI_LineSpacingStyle* OH_ArkUI_LineSpacingStyle_Create()
```

**Description**

Creates an [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object.

When the object is no longer used, call [OH_ArkUI_LineSpacingStyle_Destroy](#oh_arkui_linespacingstyle_destroy) to destroy it.

**Since**: 26.0.0

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle)* | Pointer to the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object, which is used to define the line spacing style. |

#### OH_ArkUI_LineSpacingStyle_Destroy()

```
void OH_ArkUI_LineSpacingStyle_Destroy(OH_ArkUI_LineSpacingStyle* lineSpacingStyle)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle)* lineSpacingStyle | Pointer to the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object. |

#### OH_ArkUI_LineSpacingStyle_SetLineSpacing()

```
ArkUI_ErrorCode OH_ArkUI_LineSpacingStyle_SetLineSpacing(OH_ArkUI_LineSpacingStyle* lineSpacingStyle, float lineSpacing)
```

**Description**

Sets line spacing.

If this API and [OH_ArkUI_LineHeightStyle_SetLineHeightMultiple](#oh_arkui_lineheightstyle_setlineheightmultiple) are used at the same time, only **lineHeightMultiple** takes effect. If the value of **lineHeightMultiple** is less than 0, the setting does not take effect, and the line spacing takes effect normally.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle)* lineSpacingStyle | Pointer to the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object. |
| float lineSpacing | Line spacing value, in vp. The value range is (-∞, +∞). If both this parameter and [OH_ArkUI_LineHeightStyle_SetLineHeightMultiple](#oh_arkui_lineheightstyle_setlineheightmultiple) are set, only **lineHeightMultiple** takes effect. If the value of **lineHeightMultiple** is less than 0, the setting does not take effect, and the line spacing takes effect normally. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LineSpacingStyle_GetLineSpacing()

```
ArkUI_ErrorCode OH_ArkUI_LineSpacingStyle_GetLineSpacing(const OH_ArkUI_LineSpacingStyle* lineSpacingStyle, float* lineSpacing)
```

**Description**

Obtains line spacing.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle)* lineSpacingStyle | Pointer to the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object. |
| float* lineSpacing | Pointer to the line spacing value, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LineSpacingStyle_SetOnlyBetweenLines()

```
ArkUI_ErrorCode OH_ArkUI_LineSpacingStyle_SetOnlyBetweenLines(OH_ArkUI_LineSpacingStyle* lineSpacingStyle, bool onlyBetweenLines)
```

**Description**

Sets whether the line spacing takes effect only between lines.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle)* lineSpacingStyle | Pointer to the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object. |
| bool onlyBetweenLines | Whether the line spacing takes effect only between lines. **true** indicates that the spacing is added only between lines, and no extra spacing is added above the first line or below the last line. **false** indicates that the complete line spacing is added between all lines, above the first line, and below the last line. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_LineSpacingStyle_GetOnlyBetweenLines()

```
ArkUI_ErrorCode OH_ArkUI_LineSpacingStyle_GetOnlyBetweenLines(const OH_ArkUI_LineSpacingStyle* lineSpacingStyle, bool* onlyBetweenLines)
```

**Description**

Obtains whether the line spacing takes effect only between lines.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle)* lineSpacingStyle | Pointer to the [OH_ArkUI_LineSpacingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-linespacingstyle) object. |
| bool* onlyBetweenLines | Pointer to the **onlyBetweenLines** parameter indicating whether the line spacing takes effect only between lines. **true** indicates that the spacing is added only between lines, and no extra spacing is added above the first line or below the last line. **false** indicates that the complete line spacing is added between all lines, above the first line, and below the last line. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_BackgroundColorStyle_Create()

```
OH_ArkUI_BackgroundColorStyle* OH_ArkUI_BackgroundColorStyle_Create()
```

**Description**

Creates an [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object.

When the object is no longer used, call [OH_ArkUI_BackgroundColorStyle_Destroy](#oh_arkui_backgroundcolorstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle)* | Pointer to the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object, which is used to define the background color style. |

#### OH_ArkUI_BackgroundColorStyle_Destroy()

```
void OH_ArkUI_BackgroundColorStyle_Destroy(OH_ArkUI_BackgroundColorStyle* style)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle)* style | Pointer to the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object. |

#### OH_ArkUI_BackgroundColorStyle_SetColor()

```
ArkUI_ErrorCode OH_ArkUI_BackgroundColorStyle_SetColor(OH_ArkUI_BackgroundColorStyle* style, uint32_t color)
```

**Description**

Sets the background color for the background color style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle)* style | Pointer to the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object. |
| uint32_t color | Background color, in 0xARGB format. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_BackgroundColorStyle_GetColor()

```
ArkUI_ErrorCode OH_ArkUI_BackgroundColorStyle_GetColor(const OH_ArkUI_BackgroundColorStyle* style, uint32_t* color)
```

**Description**

Obtains the background color of the background color style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle)* style | Pointer to the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object. |
| uint32_t* color | Pointer to the background color, in 0xARGB format. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_BackgroundColorStyle_SetRadius()

```
ArkUI_ErrorCode OH_ArkUI_BackgroundColorStyle_SetRadius(OH_ArkUI_BackgroundColorStyle* style, float topLeft, float topRight, float bottomLeft, float bottomRight)
```

**Description**

Sets the background radii for the background color style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle)* style | Pointer to the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object. |
| float topLeft | Radius of the upper left corner, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |
| float topRight | Radius of the upper right corner, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |
| float bottomLeft | Radius of the lower left corner, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |
| float bottomRight | Radius of the lower right corner, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_BackgroundColorStyle_GetRadius()

```
ArkUI_ErrorCode OH_ArkUI_BackgroundColorStyle_GetRadius(const OH_ArkUI_BackgroundColorStyle* style, float* topLeft, float* topRight, float* bottomLeft, float* bottomRight)
```

**Description**

Obtains the background radii of the background color style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle)* style | Pointer to the [OH_ArkUI_BackgroundColorStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-backgroundcolorstyle) object. |
| float* topLeft | Pointer to the radius of the upper left corner, in vp. |
| float* topRight | Pointer to the radius of the upper right corner, in vp. |
| float* bottomLeft | Pointer to the radius of the lower left corner, in vp. |
| float* bottomRight | Pointer to the radius of the lower right corner, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_UrlStyle_Create()

```
OH_ArkUI_UrlStyle* OH_ArkUI_UrlStyle_Create()
```

**Description**

Creates an [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object.

When the object is no longer used, call [OH_ArkUI_UrlStyle_Destroy](#oh_arkui_urlstyle_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle)* | Pointer to the [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object, which is used to define the URL style. |

#### OH_ArkUI_UrlStyle_Destroy()

```
void OH_ArkUI_UrlStyle_Destroy(OH_ArkUI_UrlStyle* style)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle)* style | Pointer to the [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object. |

#### OH_ArkUI_UrlStyle_SetUrl()

```
ArkUI_ErrorCode OH_ArkUI_UrlStyle_SetUrl(OH_ArkUI_UrlStyle* style, const char* url)
```

**Description**

Sets the URL content for the URL style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle)* style | Pointer to the [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object. |
| const char* url | Pointer to the URL content. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_UrlStyle_GetUrl()

```
ArkUI_ErrorCode OH_ArkUI_UrlStyle_GetUrl(const OH_ArkUI_UrlStyle* style, char* buffer, int32_t bufferSize, int32_t* writeLength)
```

**Description**

Obtains the URL content of the URL style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle)* style | Pointer to the [OH_ArkUI_UrlStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle) object. |
| char* buffer | Pointer to the buffer for storing the URL content in the memory. You need to allocate the memory. |
| int32_t bufferSize | Maximum number of characters that can be written to the buffer. |
| int32_t* writeLength | Pointer to the number of characters that are actually written to the buffer if [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned. Pointer to the minimum length required for writing the entire string to the buffer if [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the buffer size is insufficient. You can obtain the minimum required buffer size through the **writeLength** parameter, allocate a buffer of sufficient size, and call this API again. |

#### OH_ArkUI_UserDataSpan_Create()

```
OH_ArkUI_UserDataSpan* OH_ArkUI_UserDataSpan_Create()
```

**Description**

Creates an [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object.

When the object is no longer used, call [OH_ArkUI_UserDataSpan_Destroy](#oh_arkui_userdataspan_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan)* | Pointer to the [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object, which is used to define the user data span style. |

#### OH_ArkUI_UserDataSpan_Destroy()

```
void OH_ArkUI_UserDataSpan_Destroy(OH_ArkUI_UserDataSpan* userDataSpan)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan)* userDataSpan | Pointer to the [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object. |

#### OH_ArkUI_UserDataSpan_SetUserData()

```
ArkUI_ErrorCode OH_ArkUI_UserDataSpan_SetUserData(OH_ArkUI_UserDataSpan* userDataSpan, void* userData)
```

**Description**

Sets the user data in the user data span style.

This API allows you to associate custom data of any type with the current style object, in order to store user data in the styled string.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan)* userDataSpan | Pointer to the [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object. |
| void* userData | Pointer to the user data. You need to manage the data lifecycle. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_UserDataSpan_GetUserData()

```
ArkUI_ErrorCode OH_ArkUI_UserDataSpan_GetUserData(const OH_ArkUI_UserDataSpan* userDataSpan, void** userData)
```

**Description**

Obtains the user data in the user data span style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan)* userDataSpan | Pointer to the [OH_ArkUI_UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan) object. |
| void** userData | Double pointer to the user data. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomSpan_Create()

```
OH_ArkUI_CustomSpan* OH_ArkUI_CustomSpan_Create()
```

**Description**

Creates an [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object.

When the object is no longer used, call [OH_ArkUI_CustomSpan_Destroy](#oh_arkui_customspan_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan)* | Pointer to the [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object, which is used to define the custom span. |

#### OH_ArkUI_CustomSpan_Destroy()

```
void OH_ArkUI_CustomSpan_Destroy(OH_ArkUI_CustomSpan* customSpan)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan)* customSpan | Pointer to the [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object. |

#### OH_ArkUI_CustomSpan_RegisterOnMeasureCallback()

```
ArkUI_ErrorCode OH_ArkUI_CustomSpan_RegisterOnMeasureCallback(OH_ArkUI_CustomSpan* customSpan, ArkUI_CustomSpanMetrics*(*onMeasure)(float))
```

**Description**

Sets the callback function triggered when metrics are obtained for the custom span. This API is applicable to scenarios where the size needs to be calculated based on the content when custom content (such as custom icons, inline controls, and special emojis) is embedded in the text. The size returned by the callback will affect the placeholder size of the span in text typesetting.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan)* customSpan | Pointer to the [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object. |
| ArkUI_CustomSpanMetrics*(*onMeasure)(float) | Pointer to the callback function used to obtain the metrics. **fontSize** indicates the font size of the text in the component, in fp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_CustomSpan_RegisterOnDrawCallback()

```
ArkUI_ErrorCode OH_ArkUI_CustomSpan_RegisterOnDrawCallback(OH_ArkUI_CustomSpan* customSpan, void(*onDraw)(ArkUI_DrawContext*, ArkUI_CustomSpanDrawInfo*))
```

**Description**

Registers the callback function triggered when the custom span is drawn. This API is applicable to scenarios where non-standard text content needs to be drawn, for example, drawing custom icons, decorative graphics, or special marks in text. Through this callback, you can use the graphics drawing context to implement any custom drawing effect.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan)* customSpan | Pointer to the [OH_ArkUI_CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan) object. |
| void(*onDraw)(ArkUI_DrawContext*, ArkUI_CustomSpanDrawInfo*) | Callback function triggered during drawing. Callback parameters: **context** indicates the graphics drawing context, and **drawInfo** indicates the drawing information of the custom span. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_Create()

```
OH_ArkUI_ImageAttachment* OH_ArkUI_ImageAttachment_Create()
```

**Description**

Creates an [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object.

When the object is no longer used, call [OH_ArkUI_ImageAttachment_Destroy](#oh_arkui_imageattachment_destroy) to destroy it.

**Since**: 24

**Return value**

| Type | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object, which is used to define the image style object. |

#### OH_ArkUI_ImageAttachment_Destroy()

```
void OH_ArkUI_ImageAttachment_Destroy(OH_ArkUI_ImageAttachment* imageAttachment)
```

**Description**

Releases the memory occupied by the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |

#### OH_ArkUI_ImageAttachment_SetPixelMap()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetPixelMap(OH_ArkUI_ImageAttachment* imageAttachment, struct OH_PixelmapNative* pixelmap)
```

**Description**

Sets the image data source in the image style.

If both this API and [OH_ArkUI_ImageAttachment_SetResource](#oh_arkui_imageattachment_setresource) are used at the same time, the API set later takes effect.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| struct [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative)* pixelmap | Pointer to the image data source. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetPixelMap()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetPixelMap(const OH_ArkUI_ImageAttachment* imageAttachment, struct OH_PixelmapNative** pixelmap)
```

**Description**

Obtains the image data source in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| struct [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative)** pixelmap | Double pointer to the image data source. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetResource()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetResource(OH_ArkUI_ImageAttachment* imageAttachment, const char* resource)
```

**Description**

Sets the image resource address in the image style.

If both this API and [OH_ArkUI_ImageAttachment_SetPixelMap](#oh_arkui_imageattachment_setpixelmap) are used at the same time, the API set later takes effect.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| const char* resource | Pointer to the image resource address. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetResource()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetResource(const OH_ArkUI_ImageAttachment* imageAttachment, char* buffer, int32_t bufferSize, int32_t* writeLength)
```

**Description**

Obtains the image resource address in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| char* buffer | Pointer to the buffer for storing the image resource address string in the memory. You need to allocate the memory. |
| int32_t bufferSize | Buffer size. |
| int32_t* writeLength | Pointer to the length of the string actually written to the buffer if [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned. Pointer to the minimum length required for writing the entire string to the buffer if [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the buffer size is insufficient. |

#### OH_ArkUI_ImageAttachment_SetSizeWidth()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetSizeWidth(OH_ArkUI_ImageAttachment* imageAttachment, float width)
```

**Description**

Sets the image width in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| float width | Image width, in vp. The value range is [0, +∞). The default value is **0**. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetSizeWidth()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetSizeWidth(const OH_ArkUI_ImageAttachment* imageAttachment, float* width)
```

**Description**

Obtains the image width in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| float* width | Pointer to the image width, in vp. The value range is [0, +∞). The default value is **0**. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetSizeHeight()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetSizeHeight(OH_ArkUI_ImageAttachment* imageAttachment, float height)
```

**Description**

Sets the image height in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| float height | Image height, in vp. The value range is [0, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetSizeHeight()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetSizeHeight(const OH_ArkUI_ImageAttachment* imageAttachment, float* height)
```

**Description**

Obtains the image height in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| float* height | Pointer to the image height, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetVerticalAlign()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetVerticalAlign(OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_ImageSpanAlignment verticalAlign)
```

**Description**

Sets the image alignment method in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [ArkUI_ImageSpanAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-span-h#arkui_imagespanalignment) verticalAlign | Image alignment method. The value is an enumerated value of [ArkUI_ImageSpanAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-span-h#arkui_imagespanalignment). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetVerticalAlign()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetVerticalAlign(const OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_ImageSpanAlignment* verticalAlign)
```

**Description**

Obtains the image alignment method in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [ArkUI_ImageSpanAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-span-h#arkui_imagespanalignment)* verticalAlign | Pointer to the image alignment method. The value is an enumerated value of [ArkUI_ImageSpanAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-span-h#arkui_imagespanalignment). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetObjectFit()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetObjectFit(OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_ObjectFit objectFit)
```

**Description**

Sets the image scaling type in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [ArkUI_ObjectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_objectfit) objectFit | Image scaling type. The value is an enumerated value of [ArkUI_ObjectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_objectfit). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetObjectFit()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetObjectFit(const OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_ObjectFit* objectFit)
```

**Description**

Obtains the image scaling type in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [ArkUI_ObjectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_objectfit)* objectFit | Pointer to the image scaling type. The value is an enumerated value of [ArkUI_ObjectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_objectfit). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetMargin()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetMargin(OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_Margin margin)
```

**Description**

Sets the image margin in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [ArkUI_Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-margin) margin | Image margin, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetMargin()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetMargin(const OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_Margin* margin)
```

**Description**

Obtains the image margin in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [ArkUI_Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-margin)* margin | Pointer to the image margin, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetPadding()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetPadding(OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_Margin padding)
```

**Description**

Sets the image padding in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [ArkUI_Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-margin) padding | Image padding, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetPadding()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetPadding(const OH_ArkUI_ImageAttachment* imageAttachment, ArkUI_Margin* padding)
```

**Description**

Obtains the image padding in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [ArkUI_Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-margin)* padding | Pointer to the image padding, in vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetBorderRadiuses()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetBorderRadiuses(OH_ArkUI_ImageAttachment* imageAttachment, float topLeft, float topRight, float bottomLeft, float bottomRight)
```

**Description**

Sets the image border radii in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| float topLeft | Radius of the upper left corner, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |
| float topRight | Radius of the upper right corner, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |
| float bottomLeft | Radius of the lower left corner, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |
| float bottomRight | Radius of the lower right corner, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetBorderRadiuses()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetBorderRadiuses(const OH_ArkUI_ImageAttachment* imageAttachment, float* topLeft, float* topRight, float* bottomLeft, float* bottomRight)
```

**Description**

Obtains the image border radii in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| float* topLeft | Pointer to the radius of the upper left corner, in vp. Value range: [0, +∞). |
| float* topRight | Pointer to the radius of the upper right corner, in vp. Value range: [0, +∞). |
| float* bottomLeft | Pointer to the radius of the lower left corner, in vp. Value range: [0, +∞). |
| float* bottomRight | Pointer to the radius of the lower right corner, in vp. Value range: [0, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetColorFilter()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetColorFilter(OH_ArkUI_ImageAttachment* imageAttachment, const float* colorFilter, uint32_t size)
```

**Description**

Sets the image color filter in the image style.

If both this API and [OH_ArkUI_ImageAttachment_SetDrawingColorFilter](#oh_arkui_imageattachment_setdrawingcolorfilter) are used at the same time, the API set later takes effect.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| const float* colorFilter | Pointer to the image color filter, which is a float array containing color matrix transformation coefficients used to transform the image color. The array length is specified by the **size** parameter. |
| uint32_t size | Number of elements in the color filter array. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetColorFilter()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetColorFilter(const OH_ArkUI_ImageAttachment* imageAttachment, float** colorFilter, uint32_t colorFilterSize, uint32_t* writeLength)
```

**Description**

Obtains the image color filter in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| float** colorFilter | Double pointer to the buffer for storing the image color filter in the memory. You need to allocate the memory. |
| uint32_t colorFilterSize | Buffer size. |
| uint32_t* writeLength | Pointer to the actual size of the image color filter array. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the buffer size is insufficient. |

#### OH_ArkUI_ImageAttachment_SetDrawingColorFilter()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetDrawingColorFilter(OH_ArkUI_ImageAttachment* imageAttachment, const OH_Drawing_ColorFilter* drawingColorFilter)
```

**Description**

Sets the image drawing color filter in the image style.

If both this API and [OH_ArkUI_ImageAttachment_SetColorFilter](#oh_arkui_imageattachment_setcolorfilter) are used at the same time, the API set later takes effect.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| const [OH_Drawing_ColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorfilter)* drawingColorFilter | Pointer to the image drawing color filter. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetDrawingColorFilter()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetDrawingColorFilter(const OH_ArkUI_ImageAttachment* imageAttachment, OH_Drawing_ColorFilter* drawingColorFilter)
```

**Description**

Obtains the image drawing color filter in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [OH_Drawing_ColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorfilter)* drawingColorFilter | Pointer to the image drawing color filter. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetSyncLoad()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetSyncLoad(OH_ArkUI_ImageAttachment* imageAttachment, bool syncLoad)
```

**Description**

Sets whether to load the image synchronously in the image style.

This attribute is valid only when the image source is set to a resource address by calling [OH_ArkUI_ImageAttachment_SetResource](#oh_arkui_imageattachment_setresource).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| bool syncLoad | Whether to load images synchronously. The value **true** indicates synchronous loading. During synchronous loading, if the UI thread is blocked, the placeholder image is not displayed. The value **false** indicates asynchronous loading. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetSyncLoad()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetSyncLoad(const OH_ArkUI_ImageAttachment* imageAttachment, bool* syncLoad)
```

**Description**

Obtains whether the image is loaded synchronously in the image style.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| bool* syncLoad | Pointer to the **syncLoad** parameter indicating whether the image is loaded synchronously. **true** indicates the image is loaded synchronously; **false** indicates the image is loaded asynchronously. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetSupportSvg()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetSupportSvg(OH_ArkUI_ImageAttachment* imageAttachment, bool supportSvg)
```

**Description**

Sets whether to enable the enhanced SVG tag parsing feature in the image style. After this feature is enabled, more SVG tags and attributes can be parsed, improving the rendering compatibility of SVG images.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| bool supportSvg | Whether to enable the enhanced SVG tag parsing feature. **true** to enable, **false** otherwise. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetSupportSvg()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetSupportSvg(const OH_ArkUI_ImageAttachment* imageAttachment, bool* supportSvg)
```

**Description**

Obtains whether the enhanced SVG tag parsing feature is enabled in the image style. After this feature is enabled, more SVG tags and attributes can be parsed, improving the rendering compatibility of SVG images.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| bool* supportSvg | Pointer to the **supportSvg** parameter indicating whether the enhanced SVG tag parsing feature is enabled. **true** means the enhanced SVG tag parsing feature is enabled, and **false** means the opposite. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetResizableSlice()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetResizableSlice(OH_ArkUI_ImageAttachment* imageAttachment,
    float left, float top, float right, float bottom)
```

**Description**

Sets the image resizable slice in the image style.

**Since**: 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| float left | Left edge width, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |
| float top | Top edge width, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |
| float right | Right edge width, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |
| float bottom | Bottom edge width, in vp. The value range is [0, +∞). If a negative value is passed, the default value **0** is used. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetResizableSlice()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetResizableSlice(const OH_ArkUI_ImageAttachment* imageAttachment,
    float* left, float* top, float* right, float* bottom)
```

**Description**

Obtains the image resizable slice in the image style.

**Since**: 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| float* left | Pointer to the left edge width, in vp. This is an output parameter. Value range: [0, +∞). |
| float* top | Pointer to the top edge width, in vp. This is an output parameter. Value range: [0, +∞). |
| float* right | Pointer to the right edge width, in vp. This is an output parameter. Value range: [0, +∞). |
| float* bottom | Pointer to the bottom edge width, in vp. This is an output parameter. Value range: [0, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_SetResizableLattice()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_SetResizableLattice(
    OH_ArkUI_ImageAttachment* imageAttachment, const OH_Drawing_Lattice* lattice)
```

**Description**

Sets the image resizable lattice in the image style.

**Since**: 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| const [OH_Drawing_Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-lattice)* lattice | Pointer to the image resizable lattice. The parameter type is [OH_Drawing_Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-lattice). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ImageAttachment_GetResizableLattice()

```
ArkUI_ErrorCode OH_ArkUI_ImageAttachment_GetResizableLattice(
    const OH_ArkUI_ImageAttachment* imageAttachment, OH_Drawing_Lattice* lattice)
```

**Description**

Obtains the image resizable lattice in the image style.

**Since**: 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment)* imageAttachment | Pointer to the [OH_ArkUI_ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-imageattachment) object. |
| [OH_Drawing_Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-lattice)* lattice | Pointer to the image resizable lattice. This is an output parameter. The parameter type is [OH_Drawing_Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-lattice). |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextEditorChangeEvent_GetRangeBefore()

```
ArkUI_ErrorCode OH_ArkUI_TextEditorChangeEvent_GetRangeBefore(const OH_ArkUI_TextEditorChangeEvent* event, uint32_t* start, uint32_t* end)
```

**Description**

Obtains the range of the original text to be replaced in the text change information.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const OH_ArkUI_TextEditorChangeEvent* event | Pointer to the [OH_ArkUI_TextEditorChangeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-texteditorchangeevent) object. |
| uint32_t* start | Pointer to the start index of the range of the content to be replaced. |
| uint32_t* end | Pointer to the end index of the range of the content to be replaced. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextEditorChangeEvent_GetReplacementStyledString()

```
ArkUI_ErrorCode OH_ArkUI_TextEditorChangeEvent_GetReplacementStyledString(const OH_ArkUI_TextEditorChangeEvent* event, ArkUI_StyledString_Descriptor* descriptor)
```

**Description**

Obtains the styled string used for replacement in the text change information.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const OH_ArkUI_TextEditorChangeEvent* event | Pointer to the [OH_ArkUI_TextEditorChangeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-texteditorchangeevent) object. |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextEditorChangeEvent_GetPreviewStyledString()

```
ArkUI_ErrorCode OH_ArkUI_TextEditorChangeEvent_GetPreviewStyledString(const OH_ArkUI_TextEditorChangeEvent* event, ArkUI_StyledString_Descriptor* descriptor)
```

**Description**

Obtains the styled string of the previewed content in the text change information.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const OH_ArkUI_TextEditorChangeEvent* event | Pointer to the [OH_ArkUI_TextEditorChangeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-texteditorchangeevent) object. |
| [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor)* descriptor | Pointer to the [ArkUI_StyledString_Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-styledstring-descriptor) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_Dispose()

```
void OH_ArkUI_TextLayoutManager_Dispose(ArkUI_TextLayoutManager* layoutManager)
```

**Description**

Releases the memory occupied by the text layout manager object.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the **ArkUI_TextLayoutManager** object. |

#### OH_ArkUI_TextLayoutManager_GetLineCount()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetLineCount(ArkUI_TextLayoutManager* layoutManager, int32_t* outLineCount)
```

**Description**

Obtains the number of lines.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the **ArkUI_TextLayoutManager** object. |
| int32_t* outLineCount | Pointer to the number of text lines. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_GetRectsForRange()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetRectsForRange(ArkUI_TextLayoutManager* layoutManager, int32_t start, int32_t end, OH_Drawing_RectWidthStyle widthStyle, OH_Drawing_RectHeightStyle heightStyle, OH_Drawing_TextBox** outTextBoxes)
```

**Description**

Obtains the drawing area information of characters or placeholders within a specified text range under the given rectangle width and height.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the **ArkUI_TextLayoutManager** object. |
| int32_t start | Start index. The value of **start** must be greater than or equal to **0**. Otherwise, a parameter error is returned. |
| int32_t end | End index. The value of **end** must be greater than or equal to that of **start**. Otherwise, a parameter error is returned. |
| [OH_Drawing_RectWidthStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_rectwidthstyle) widthStyle | Width style of the rectangle. |
| [OH_Drawing_RectHeightStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_rectheightstyle) heightStyle | Height style of the rectangle. |
| [OH_Drawing_TextBox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-textbox)** outTextBoxes | Level-2 pointer to the **OH_Drawing_TextBox** object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_GetGlyphPositionAtCoordinate()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetGlyphPositionAtCoordinate(ArkUI_TextLayoutManager* layoutManager, double dx, double dy, OH_Drawing_PositionAndAffinity** outPos)
```

**Description**

Obtains the position information of the character closest to the given coordinates. The returned position index is the UTF-16 character offset instead of the glyph offset. A glyph is a rendering visual unit and may have a many-to-many mapping relationship with a character. For example, if a text contains two Chinese characters and five letters, the glyph index range is [0, 7], the corresponding UTF-8 character index range is [0, 11], and the UTF-16 character index range is [0, 7].

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the **ArkUI_TextLayoutManager** object. |
| double dx | X coordinate relative to the control, in px. |
| double dy | Y coordinate relative to the control, in px. |
| [OH_Drawing_PositionAndAffinity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-positionandaffinity)** outPos | Level-2 pointer to the **OH_Drawing_PositionAndAffinity** object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_GetLineMetrics()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetLineMetrics(ArkUI_TextLayoutManager* layoutManager, int32_t lineNumber, OH_Drawing_LineMetrics* outMetrics)
```

**Description**

Obtains the information about the specified line, including line metrics, text style information, and font properties.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the **ArkUI_TextLayoutManager** object. |
| int32_t lineNumber | Index of the line number. It starts from **0**. If the value of **lineNumber** is less than **0** or greater than or equal to the number of text lines, a parameter error is returned. |
| [OH_Drawing_LineMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-linemetrics)* outMetrics | Pointer to the **OH_Drawing_LineMetrics** object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_GetCharacterPositionAtCoordinate()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetCharacterPositionAtCoordinate(ArkUI_TextLayoutManager* layoutManager, double dx, double dy, OH_Drawing_PositionAndAffinity** outPos)
```

**Description**

Obtains the position information of the character closest to the specified coordinates.

The difference between this API and **OH_ArkUI_TextLayoutManager_GetGlyphPositionAtCoordinate** is as follows: This API returns character-level position information, which is applicable to character encoding-based scenarios such as text editing and cursor positioning. **GetGlyphPositionAtCoordinate** returns glyph-level position information, which is applicable to rendering-related precise positioning scenarios.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager) object. |
| double dx | X coordinate relative to the control, in px. |
| double dy | Y coordinate relative to the control, in px. |
| [OH_Drawing_PositionAndAffinity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-positionandaffinity)** outPos | Level-2 pointer to the [OH_Drawing_PositionAndAffinity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-positionandaffinity) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_GetGlyphRangeForCharacterRange()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetGlyphRangeForCharacterRange(ArkUI_TextLayoutManager* layoutManager, OH_Drawing_Range* charRange, OH_Drawing_Range** outGlyphRange,
OH_Drawing_Range** outActualCharRange);
```

**Description**

Obtains the glyph index range generated by the specified character index range and the actual character index range. If the first glyph is a Chinese character, the glyph index range of the character is [0, 1]. A Chinese character occupies three characters, so the corresponding character index range is [0, 3]. If the specified character index range is [0, 1], one third of a Chinese character cannot be parsed, so the actual character index range is [0, 3]. After the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) objects returned by **outGlyphRange** and **outActualCharRange** are used, you need to release them by calling [OH_Drawing_ReleaseRangeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_releaserangebuffer).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager) object. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)* charRange | Pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the character index range. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)** outGlyphRange | Level-2 pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the glyph index range. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)** outActualCharRange | Level-2 pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the actual character index range. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_GetCharacterRangeForGlyphRange()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetCharacterRangeForGlyphRange(ArkUI_TextLayoutManager* layoutManager, OH_Drawing_Range* glyphRange, OH_Drawing_Range** outCharRange,
OH_Drawing_Range** outActualGlyphRange)
```

**Description**

Obtains the character index range generated by the specified glyph index range and the actual glyph index range. If a text contains two Chinese characters and five letters, the glyph index range of the text is [0, 7]. A Chinese character occupies three characters, so the corresponding character index range is [0, 11]. If the specified index range is [0, 11], but there are only seven glyphs, the actual glyph index range is [0, 7]. After the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) objects returned by **outCharRange** and **outActualGlyphRange** are used, you need to release them by calling [OH_Drawing_ReleaseRangeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_releaserangebuffer).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager) object. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)* glyphRange | Pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the glyph index range. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)** outCharRange | Level-2 pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the character index range. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)** outActualGlyphRange | Level-2 pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the actual glyph index range. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_GetCharacterPositionAtCoordinateWithEncoding()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetCharacterPositionAtCoordinateWithEncoding(ArkUI_TextLayoutManager* layoutManager, double dx, double dy, OH_ArkUI_TextEncoding encoding, OH_Drawing_PositionAndAffinity** outPos)
```

**Description**

Obtains the position information of the character closest to the specified coordinates based on the specified encoding type.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager) object. |
| double dx | X coordinate relative to the control, in px. |
| double dy | Y coordinate relative to the control, in px. |
| [OH_ArkUI_TextEncoding](#oh_arkui_textencoding) encoding | Encoding type used for the character position. |
| [OH_Drawing_PositionAndAffinity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-positionandaffinity)** outPos | Level-2 pointer to the [OH_Drawing_PositionAndAffinity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-positionandaffinity) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_GetGlyphRangeForCharacterRangeWithEncoding()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetGlyphRangeForCharacterRangeWithEncoding(ArkUI_TextLayoutManager* layoutManager, OH_Drawing_Range* charRange, OH_ArkUI_TextEncoding encoding,
OH_Drawing_Range** outGlyphRange, OH_Drawing_Range** outActualCharRange)
```

**Description**

Obtains the glyph range and the actual character range based on the specified encoding type and text character range.

After the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) objects returned by **outGlyphRange** and **outActualCharRange** are used, you need to release them by calling [OH_Drawing_ReleaseRangeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_releaserangebuffer).

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager) object. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)* charRange | Pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the character index range. |
| [OH_ArkUI_TextEncoding](#oh_arkui_textencoding) encoding | Encoding type used for the character index range. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)** outGlyphRange | Level-2 pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the glyph index range. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)** outActualCharRange | Level-2 pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the actual character index range. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_TextLayoutManager_GetCharacterRangeForGlyphRangeWithEncoding()

```
ArkUI_ErrorCode OH_ArkUI_TextLayoutManager_GetCharacterRangeForGlyphRangeWithEncoding(ArkUI_TextLayoutManager* layoutManager, OH_Drawing_Range* glyphRange, OH_ArkUI_TextEncoding encoding,
OH_Drawing_Range** outCharRange, OH_Drawing_Range** outActualGlyphRange)
```

**Description**

Obtains the character range and the actual glyph range based on the specified encoding type and text glyph range.

After the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) objects returned by **outCharRange** and **outActualGlyphRange** are used, you need to release them by calling [OH_Drawing_ReleaseRangeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_releaserangebuffer).

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager)* layoutManager | Pointer to the [ArkUI_TextLayoutManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textlayoutmanager) object. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)* glyphRange | Pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the glyph index range. |
| [OH_ArkUI_TextEncoding](#oh_arkui_textencoding) encoding | Encoding type used for the character index range. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)** outCharRange | Level-2 pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the character index range. |
| [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range)** outActualGlyphRange | Level-2 pointer to the [OH_Drawing_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-range) object, indicating the actual glyph index range. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetLinearGradient()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetLinearGradient(OH_ArkUI_ParagraphStyle* paragraphStyle, const OH_ArkUI_LinearGradientOptions* linearGradient)
```

**Description**

Sets linear gradient for a paragraph style.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| const [OH_ArkUI_LinearGradientOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineargradientoptions)* linearGradient | Pointer to the [OH_ArkUI_LinearGradientOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineargradientoptions) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetLinearGradient()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetLinearGradient(const OH_ArkUI_ParagraphStyle* paragraphStyle, OH_ArkUI_LinearGradientOptions* linearGradient)
```

**Description**

Obtains the linear gradient of the paragraph style.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [OH_ArkUI_LinearGradientOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineargradientoptions)* linearGradient | Pointer to the [OH_ArkUI_LinearGradientOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-lineargradientoptions) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetRadialGradient()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetRadialGradient(OH_ArkUI_ParagraphStyle* paragraphStyle, const OH_ArkUI_RadialGradientOptions* radialGradient)
```

**Description**

Sets radial gradient for a paragraph style.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| const [OH_ArkUI_RadialGradientOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-radialgradientoptions)* radialGradient | Pointer to the [OH_ArkUI_RadialGradientOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-radialgradientoptions) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetRadialGradient()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetRadialGradient(const OH_ArkUI_ParagraphStyle* paragraphStyle, OH_ArkUI_RadialGradientOptions* radialGradient)
```

**Description**

Obtains the radial gradient of the paragraph style.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| [OH_ArkUI_RadialGradientOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-radialgradientoptions)* radialGradient | Pointer to the [OH_ArkUI_RadialGradientOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-radialgradientoptions) object. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_SetTailIndents()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_SetTailIndents(OH_ArkUI_ParagraphStyle* paragraphStyle, const float* tailIndents, uint32_t size)
```

**Description**

Sets tail indentation for a paragraph style.

All input pointer parameters must be allocated, managed, and released by the caller.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| const float* tailIndents | Pointer to the tail indentation value array. Unit: fp. The value range is [0, +∞). The valid length is specified by **size**. If the value of **size** is 1, all text lines use the same tail indentation value specified by **tailIndents[0]**. If the value of **size** is greater than 1, the ith line (counted from 0) uses **tailIndents[i]** as the tail indentation value. When the number of text lines exceeds the value of **size**, the value of **tailIndents[size - 1]** is reused for indentation of the excess lines. |
| uint32_t size | Number of valid tail indentation values in the **tailIndents** array. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_ParagraphStyle_GetTailIndents()

```
ArkUI_ErrorCode OH_ArkUI_ParagraphStyle_GetTailIndents(const OH_ArkUI_ParagraphStyle* paragraphStyle, float** tailIndents, uint32_t tailIndentsSize, uint32_t* writeLength)
```

**Description**

Obtains the tail indentation of the paragraph style.

All input pointer parameters must be allocated, managed, and released by the caller.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [const OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle)* paragraphStyle | Pointer to the [OH_ArkUI_ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle) object. |
| float** tailIndents | Double pointer to the tail indentation value array, in fp. |
| uint32_t tailIndentsSize | Size of the **tailIndents** buffer. |
| uint32_t* writeLength | Pointer to the number of tail indentation values actually written to the buffer. |

**Return value**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Return result. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_BUFFER_SIZE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the buffer length is less than the minimum limit. |

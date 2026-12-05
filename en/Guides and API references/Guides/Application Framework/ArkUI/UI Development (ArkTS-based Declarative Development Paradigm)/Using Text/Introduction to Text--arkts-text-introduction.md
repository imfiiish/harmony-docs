---
title: "Introduction to Text"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-text-introduction
fileName: arkts-text-introduction
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Text"
updated: "2026-12-02 11:50:10"
---
# Introduction to Text

Text plays a vital role in the UI, encompassing both the information entered by users and the textual content or symbols displayed to them. The text elements collaborate to bridge the interaction between users and the system, enhancing ease of operation and providing clear information presentation.

For page development, select from the text components below based on your specific requirements.

#### Text Display

To display static text, use the **Text** component for straightforward text display, or combine it with **Span** for more complex text layouts. Alternatively, craft text using [StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring) or [MutableStyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#mutablestyledstring) and integrate it into the **Text** component. For details, see [Text Display (Text/Span)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-text-display).

#### Text Input

Choose **TextInput** for single-line input and **TextArea** for multi-line input. For details, see [Text Input (TextInput/TextArea/Search)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-text-input).

#### Rich Text Editing

For rich text editing, including the insertion of images and custom icons, use the **RichEditor** component. For details, see [Rich Text Editing (RichEditor)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-richeditor).

#### Symbol Glyph

To display small symbolic representations, use the **SymbolGlyph** or **SymbolSpan** component. For details, see [Symbol Glyph (SymbolGlyph/SymbolSpan)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-symbol).

#### Styled String

For character-level or paragraph-level text styling, such as adjusting font sizes, applying colors, adding clickable text spans, or implementing custom text rendering, use the styled string capability. For details, see [Styled String (StyledString/MutableStyledString)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-styled-string).

#### Text and Image Layout

For scenarios where images and text need to be laid out together, you can use [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span) and [ImageSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan). If you need mixed layout effects with diverse styles, you can use styled strings. Refer to the [Text and Image Layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-text-image-layout) chapter.

#### Soft Keyboard Management

You can control the soft keyboard behavior for text input components, including displaying and hiding the keyboard. For details, see [Soft Keyboard Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-manage-keyboard).

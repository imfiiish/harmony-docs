---
title: "Rich Text Editor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-rich-text-editor
fileName: bpta-rich-text-editor
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Social"
updated: "2026-11-23 13:52:35"
---
# Rich Text Editor

#### Overview

In mobile application development, the rich text editor is a core component in scenarios such as social networking, comments, and notes. ArkUI provides the [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) component, which supports the mixed image-text layout and interactive text editing.

This topic explores the use of the [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) component for content publishing, covering the implementation of custom emojis, @mentions, and topics. The provided code samples dive into the logic for handling mentions as atomic entities and for the retrieval and normalization of editor content.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/4BN19SlbRnCBaczy6OFttA/en-us_image_0000002824004361.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FDC6BB7E70C31D98134D88603084D4FDD7B839B45A78A837A3465901CA19192)

#### How to Implement

#### Selecting Content Management Methods for the RichEditor Component

[RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) provides two sets of content management APIs. Method 1 uses the [RichEditor(options: RichEditorStyledStringOptions)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#richeditorstyledstringoptions12) API to create components that manage content based on [StyledString/MutableStyledString](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-styled-string), and method 2 uses the [RichEditor(value: RichEditorOptions)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#richeditoroptions) API to create components that manage content based on Spans. In the content publishing scenario which involves frequent operations such as inputting text, adding emojis, mentioning friends, and deleting content and does not require complex styling, choosing method 2 for content management is more appropriate.

- Method 1: using attributed strings
  - More flexible and convenient for updating content styles
  - Difficult serialization, requiring manual attribute extraction for storage and increasing persistence logic complexity
  - High maintenance cost for dynamic content, unsuitable for frequent addition and deletion operations
- Method 2: using Spans
  - Easy to use, with dynamic content construction and modification by directly operating independent Spans
  - Supporting incremental operations, suitable for scenarios requiring frequent interactions and dynamic modifications (such as inserting emojis or mentioning friends)

#### Selecting Methods for Adding Different Types of Content

The editing area allows users to type texts, add emojis, and mention friends.

- Text can be input via the system keyboard, and the default text style can be set using the RichEditorController.setTypingStyle() method.
- Custom emoji images can be added using the RichEditorController.addImageSpan() method.
- @mentioning friends can be implemented using either RichEditorController.addTextSpan() or RichEditorController.addBuilderSpan().
  The following comparative analysis shows that using **addBuilderSpan()** is more convenient but cannot avoid line-breaking issues. For specific implementations, see [Editing Area](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-comment-reply-pop-up-window#section1318482323916). This topic provides development guidance on using the **addTextSpan()** method to implement custom elements (such as @mentions) that can accommodate line breaks.
  |  | Using addBuilderSpan() | Using addTextSpan() |
  | --- | --- | --- |
  | Content length | Treated as a single unit by default, with its length counted as one character | Added as plain text, with its length equaling the actual text length |
  | Cursor and deletion logic | Handled as an atomic entity, without any additional logic required | Manual implementation required for cursor change and deletion logic |
  | Line-breaking and display rules | Exceeding one line: cursor height auto-adjusted to the height of **builderSpan** Within one line: auto-wrapping as a whole when reaching the boundary | Following standard text line-breaking rules |
  | Data acquisition and maintenance | **builderSpan** content not retrievable | **textSpan** content retrievable, with manual maintenance required for additional carried data |

In the following content, content added to the editing area via **addTextSpan()** and **addBuilderSpan()** is referred to as **textSpan** and **builderSpan**, respectively.

#### Maintaining Input Content

As indicated by the preceding analysis, implementing custom content such as @mentions and topics using the **addTextSpan()** method requires manual management of logic for cursor changes, content deletion, and carried data.

A data structure must be defined to maintain custom textSpans, where **value** stores the displayed text content, **spanRange** records the start and end positions of the content in the editing area for easy lookup, **type** distinguishes categories (for example, @mentions or topics), and **data** carries structured information such as a friend's ID and avatar.

```
interface TextSpan {
  value: string;
  spanRange: [number, number];
  type: string;
  data: ESObject;
}
```

You can maintain a **textSpans** array to record all custom textSpans. If the content in the editing area is added or deleted, the position information (the **spanRange** field) of all textSpans after the current cursor needs to be updated.

```
private textSpans: TextSpan[] = [];
// ...
// Update the textSpans range that come after the current offset
updateTextSpans(insertOffset: number, insertLength: number) {
  this.textSpans.forEach(textSpan => {
    if (textSpan.spanRange[0] >= insertOffset) {
      textSpan.spanRange[0] += insertLength;
      textSpan.spanRange[1] += insertLength;
    }
  })
}
```

#### Adding Custom Emojis

#### When to Use

Tapping the emoji button below switches the system keyboard to the emoji panel. Tapping an emoji icon adds the corresponding emoji content right after the cursor in the editing area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/_ZlcmnjaTWGmdSK3Gqs3DQ/en-us_image_0000002795404390.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=71C57DE58E615E9FB76C87096DC86E249B8CD17412B55A501504B63A4D66344B)

#### How to Develop

1. Bind a custom keyboard to the editing area using the customKeyboard(value: CustomBuilder, options?: KeyboardOptions) property. Control the switch between the system keyboard and the custom keyboard (emoji panel) via the state variable isEmojiKeyboard. Set the supportAvoidance property in KeyboardOptions to true to enable the avoidance function for the custom keyboard.
  ```
  @Link isEmojiKeyboard: boolean;
  // ...
  build() {
    RichEditor({
      controller: this.richEditorController
    })
      .customKeyboard(this.isEmojiKeyboard ? this.EmojiKeyboard() : undefined, {
        supportAvoidance: true
      })
      // ...
  }
  ```
2. When an emoji is tapped in the emoji panel, the addImageSpan() method is called to insert the emoji image to the end of the content in the editing area by default.
  Set the **offset** property to the current cursor position.
  Use the [getCaretOffset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#getcaretoffset10) method to obtain the cursor position. Subsequent similar insertion operations follow this rule.
  ```
  addImageSpan(value: ResourceStr) {
    const controller = this.richEditorController;
    const curOffset = controller.getCaretOffset();
    controller.addImageSpan(value, {
      offset: curOffset,
      imageStyle: {
        size: [16, 16]
      }
    });
    // Update the textSpans spanRange that come after the current offset
    this.updateTextSpans(curOffset, 1);
  }
  ```

#### Mentioning Friends

#### When to Use

Tapping the @ icon in the toolbar below or typing the @ character via the system keyboard navigates to the friend list page. After a friend is selected, the page automatically returns to the editor, and the corresponding @mention span is added to the editing area.

The same logic applies to adding topics and titles.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/3MuFKOJPSfewm81WO_O4Aw/en-us_image_0000002823964383.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AC99BD6C39670AB51E0497576533A6838DA10D0BB199A2D6EFB7913F16D645E)

#### How to Develop

- Navigation upon toolbar @ icon tap

1. A tap on the @ icon in the toolbar navigates to the friend list page. After a friend is selected, the addTextSpan() method inserts the @mention content as text into the editing area. Use the offset and style properties to control the insertion position and appearance, respectively. A space can be appended for visual separation from adjacent content.
  ```
  addTextSpan(value: string, type: string, data: ESObject, style: RichEditorTextStyle) {
    // ...
    const controller = this.richEditorController;
    const curOffset = controller.getCaretOffset();
    controller.addTextSpan(value, {
      offset: curOffset,
      style
    });
    const splitChar = ' ';
    controller.addTextSpan(splitChar, {
      offset: controller.getCaretOffset()
    });
    // ...
  }
  ```
2. Maintain custom textSpan data. Specifically, update the position of all custom textSpans located after the current cursor (shifted backward by the length of the added content), and append the new custom textSpan to the textSpans array.
  ```
  addTextSpan(value: string, type: string, data: ESObject, style: RichEditorTextStyle) {
    // ...
    this.updateTextSpans(curOffset, value.length + splitChar.length);
    this.textSpans.push({
      value,
      type,
      data,
      spanRange: [curOffset, curOffset + value.length],
    })
  }
  ```
3. After the @mention content is added, any text entered before or after it inherits the style of the @mention content and merges into a single textSpan.
  To isolate the @mention content from the custom textSpan, the default style for keyboard input can be defined in the [onReady()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#onready) event callback of the **RichEditor** component.
  ```
  RichEditor({
    controller: this.richEditorController
  })
    // ...
    .onReady(() => {
      this.richEditorController.setTypingStyle({
        fontColor: Color.Black,
      })
    })
  ```

- Navigation via keyboard @ input

1. When navigation is triggered by entering the @ character via the keyboard, the default behavior initially inserts the @ character into the editing area. After a friend is selected, this default-inserted @ character must be deleted before the complete @mention content is added via addTextSpan().
  The state variable **isKeyboardTriggered** indicates whether the navigation was keyboard-triggered. In the [aboutToIMEInput()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#abouttoimeinput) callback, if the inserted character is @, the flag is set to **true** and the contact page is redirected. For a keyboard-triggered case, the character preceding the cursor is deleted, and the flag is reset to **false**.
  ```
  @State isKeyboardTriggered: boolean = false;
  // ...
  deletePrevChar() {
    const controller = this.richEditorController;
    const offset = controller.getCaretOffset();
    const range: RichEditorRange = { start: offset - 1, end: offset };
    controller.deleteSpans(range);
  }
  // ...
  addTextSpan(value: string, type: string, data: ESObject, style: RichEditorTextStyle) {
    if (this.isKeyboardTriggered) {
      this.deletePrevChar()
      this.isKeyboardTriggered = false;
    }
    // ...
  }
  // ...
  aboutToIMEInput: (value: RichEditorInsertValue) => boolean = value => {
    if (value.insertValue === '@') {
      this.isKeyboardTriggered = true;
      this.getUIContext().getRouter().pushUrl({ url: 'pages/ContactListPage' });
      // ...
    }
    return true;
  }
  ```
2. Subsequent steps are consistent with steps 1, 2, and 3 in Navigation upon toolbar @ icon tap.

#### Processing the Cursor Position

#### When to Use

The cursor must not fall inside custom content such as @mentions. Upon a tap on or selection of such content, the cursor should automatically jump to its start or end position.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/9wvflG0oSMuB5_VjZuDICQ/en-us_image_0000002795564330.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=685B0C40DF27D4C9F5866410F647F044098597571736054DDE59ADE72E5318DE)

#### How to Develop

1. Determine whether the current cursor position lies within a custom textSpan. If true, return either the start or end position of the textSpan based on proximity; otherwise, return the current cursor position.
  ```
  snapCaretToTextSpanBoundary(caretOffset: number, type?: 'start' | 'end') {
    const textSpan = this.textSpans.find(textSpan => {
      return caretOffset > textSpan.spanRange[0] && caretOffset < textSpan.spanRange[1];
    });
    if (!textSpan) return caretOffset;
    if (type === 'start') return textSpan.spanRange[0];
    if (type === 'end') return textSpan.spanRange[1];
    const disToStart = caretOffset - textSpan.spanRange[0];
    const disToEnd = textSpan.spanRange[1] - caretOffset;
    if (disToStart <= disToEnd) return textSpan.spanRange[0];
    return textSpan.spanRange[1];
  }
  ```
2. When the @mention content is tapped, recalculate and set the cursor position using setCaretOffset() within the onSelectionChange() callback.
  ```
  onSelectionChange: (range: RichEditorRange) => void = range => {
    // When start and end values are the same, it indicates a cursor position change triggered by a click, with no selected area.
    if (range.start === range.end) {
      const targetCaretOffset = this.snapCaretToTextSpanBoundary(range.start!);
      this.richEditorController.setCaretOffset(targetCaretOffset);
    }
  }
  ```
3. When the selected content changes, obtain its start and end positions in the onSelect() callback.
  - If both positions reside within the same custom textSpan, update both cursor positions to the start and end of that textSpan.
  - Otherwise, update each position to the nearest edge of its respective textSpan.
  Then use the **setSelection()** method to set the calculated selection range.
  ```
  onSelect: (selection: RichEditorSelection) => void = richEditorSelection => {
    const caretStart = richEditorSelection.selection[0];
    const caretEnd = richEditorSelection.selection[1];
    // Determine if the selected content lies within a single textSpan.
    // If it does, adjust the selection range to the start and end of that textSpan.
    const textSpan = this.textSpans.find(textSpan => {
      return caretStart >= textSpan.spanRange[0] && caretEnd <= textSpan.spanRange[1];
    });
    if (textSpan) {
      this.richEditorController.setSelection(textSpan.spanRange[0], textSpan.spanRange[1]);
      return;
    }
    // Both values being -1 indicates clear selection operation.
    if (caretStart === -1 && caretEnd ===  -1) {
      return
    }
    const selectionStart = this.snapCaretToTextSpanBoundary(caretStart);
    const selectionEnd = this.snapCaretToTextSpanBoundary(caretEnd);
    this.richEditorController.setSelection(selectionStart, selectionEnd);
  }
  ```

#### Deleting Content

#### When to Use

When the soft keyboard's delete button is tapped, if the content immediately preceding the cursor is custom content such as an @mention, it is deleted as a whole. No additional logic is required for deleting other content.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/6_JBe8VxTWe9Y7T1eOMuEg/en-us_image_0000002823964381.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5ACF018665AD27C0A8127E8EB151DAD48D884CD2A23C2D0EF82DEBDCC27F68F)

#### How to Develop

1. Obtain the start and end positions of the content to be deleted within the aboutToDelete() callback.
2. If the start position falls within a custom textSpan, update it to that textSpan's start position. Similarly, if the end position falls within a custom textSpan, update it to that textSpan's end position.
3. Use the deleteSpans() method to delete the content within the editing area.
4. Update the manually maintained textSpans array by removing all textSpan data between the start and end positions, and adjust the position information of all subsequent custom textSpans.

```
aboutToDelete: (value: RichEditorDeleteValue) => boolean = deleteValue => {
  // when enables pinyin preview on the screen,each input triggers the aboutToDelete Event.
  // in this case,the default deletion logic is directly applied.
  const previewText = this.richEditorController.getPreviewText().value;
  if (previewText.length !== 0) {
    return true;
  }

  const start = deleteValue.offset;
  const end = start + deleteValue.length;
  const snapStart = this.snapCaretToTextSpanBoundary(start, 'start');
  const snapEnd = this.snapCaretToTextSpanBoundary(end, 'end');
  this.richEditorController.deleteSpans({
    start: snapStart,
    end: snapEnd
  });
  // delete all textSpans in selection
  this.textSpans = this.textSpans.filter(ts => {
    const isInRange = ts.spanRange[0] >= snapStart && ts.spanRange[1] <= snapEnd
    return !isInRange;
  });
  this.updateTextSpans(snapStart, snapStart - snapEnd);
  return false;
}
```

#### Obtaining Content

#### When to Use

During content publishing, the application must retrieve both the plain text from the editing area and the associated structured data (such as a friend's ID) for submission to the server or persistent storage.

#### How to Develop

1. In practice, a unified data structure, defined here as CustomSpan, is required to represent the various content types in the editing area for simpler transmission and storage. The CustomSpan structure includes: value for textual content, resourceValue for emoji image resources, type to categorize the textSpan (for example, an @mention or a topic), and data to store the carried information like a friend's ID.
  ```
  export interface CustomSpan {
    value?: string;
    resourceValue?: ResourceStr;
    type?: string;
    data?: ESObject;
  }
  ```
2. Use the getSpans() method provided by the RichEditor component to obtain the content. However, to obtain the full structured information of elements like @mentions, the manually maintained textSpans array must be queried using positional data. Convert the RichEditorTextSpanResult and RichEditorImageSpanResult objects obtained from getSpans() into the unified CustomSpan format.
  ```
  getData(): CustomSpan[] {
    const customSpans = this.richEditorController.getSpans().map(span => {
      const textSpan = span as RichEditorTextSpanResult;
      const imageSpan = span as RichEditorImageSpanResult;
      // is imageSpan
      if (!textSpan.value) {
        return { resourceValue: imageSpan.valueResourceStr } as CustomSpan;
      }
      // is textSpan
      const customTextSpan = this.textSpans.find(customTextSpan => {
        return this.isTheSameRange(customTextSpan.spanRange, textSpan.spanPosition.spanRange);
      })
      if (!customTextSpan) {
        return { value: textSpan.value } as CustomSpan;
      }
      return {
        value: customTextSpan.value,
        type: customTextSpan.type,
        data: customTextSpan.data
      } as CustomSpan;
    });
    return customSpans;
  }
  ```
3. Modify the serialized data generated by the getData() method (as shown in the accompanying figure) for server interaction or other use cases based on service requirements.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/_k_kPEUFQnyxg7ITQwJAzQ/en-us_image_0000002795404396.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=D495CE51A617444B5200DCC87F94701D7B170D47AF23A77F83E34BC5D14FDF01)
  ```
  [{
    "value": "Hello"
  }, {
    "resourceValue": "resource:///emoji_3.png"
  }, {
    "value": "@A Fei",
    "type": "contact",
    "data": {
      "imgName": "app.media.ic_comm_pic1",
      "name": "A Fei"
    }
  }, {
    "value": " "
  }, {
    "value": "#Crowd test theme contest#",
    "type": "topic",
    "data": {
      "topicId": "1",
      "title": "Crowd test theme contest"
  }, {
    "value": " "
  }]
  ```

#### FAQs

#### How Do I Fix Line-Breaking Issues and Abnormal Cursor Behavior When Using addBuilderSpan for Custom Content?

For use cases that mandate precise line-breaking control, implement the custom content using the **addTextSpan()** method. For details, see [Selecting Methods for Adding Different Types of Content](#section0845456185414).

#### How Do I Handle Rich Text Data During Content Publishing?

This can be implemented by maintaining a custom textSpan data structure. For details, see [Obtaining Content](#section13583102185219).

#### How Do I Customize the Selection Menu?

Different selection menus can be bound to specific Span types using the [bindSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#bindselectionmenu) property. For details, see [Setting the Custom Context Menu on Text Selection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-richeditor#setting-the-custom-context-menu-on-text-selection).

#### Sample Code

- Implementing the Content Publisher Function Based on ArkUI

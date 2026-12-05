---
title: "Text Expansion and Collapse"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-text-unfolding-and-folding
fileName: arkts-text-unfolding-and-folding
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Text"
updated: "2026-12-02 11:51:17"
---
# Text Expansion and Collapse

#### Overview

For compound content components such as blog posts and comments in a list, the expand and collapse functions are triggered when the number of text lines exceeds the preset threshold. When the content that contains emoji images is collapsed, it is difficult to determine the text truncation point due to the variable size and positioning of the images.

This article will introduce the basic logic and solutions to this issue, helping you use the built-in modules to solve it more concisely.

#### Expanding and Collapsing Plain Text

#### Description

In the sample list, implement the expand and collapse functions for plain text, including the display changes of the text and buttons.

1. The text contains only characters.
2. When the text exceeds two lines, ...Expand should be displayed; after expansion, Collapse should be displayed.

#### How to Implement

Calculate the index of the last character before **...** and the line height to determine the positions of the **Collapse** and **Expand** buttons.

Calculate the text height, and combined with the width of the button and **...**, calculate the coordinates of the last character in the collapsed text. Convert these coordinates to the corresponding content index, and truncate the text to display the appropriate content.

Add **Collapse** and **Expand** buttons respectively with their interactions to switch between displaying the truncated text content and the full content.

In this example, the measureTextSize() method is used to determine the text height. Starting from API version 20, the [getParagraphs20+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils#getparagraphs20) method is added to calculate the text. The getParagraphs() method requires less code and can directly obtain the number of lines to be displayed.

#### Development Procedure

1. Calculate the height of the original text.
  Use the [measureTextSize()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils#measuretextsize12) method to determine the total text height.
  ```
  getIsExpanded() {
    let titleSize: SizeOptions = this.uiContext.getMeasureUtils().measureTextSize({
      textContent: this.textSectionAttribute.title,
      lineHeight: this.textSectionAttribute.lineHeight,
      constraintWidth: this.textSectionAttribute.constraintWidth,
      fontSize: this.textSectionAttribute.fontSize
    });
    let height = this.getUIContext().px2vp(Number(titleSize.height));
    if (height <= this.textSectionAttribute.lineHeight * 2) {
      this.textModifier.needProcess = false;
      this.textModifier.title = this.textSectionAttribute.title;
      return;
    } else {
      this.textModifier.needProcess = true;
    }
    if (this.expanded) {
      this.collapseText();
    } else {
      this.expandText();
    }
  }
  ```
2. Calculate the collapsed text height (sample code is from the same source as Step 3).
  Use the **measureTextSize()** method to determine the height of two lines of text. Currently, the collapsed text height is set to the height of two lines of text.
  ```
  const minLinesTextSize: SizeOptions = uiContext?.getMeasureUtils().measureTextSize({
      textContent: text,
      fontSize: fontSize,
      maxLines: maxLines,
      wordBreak: WordBreak.BREAK_ALL,
      constraintWidth: textWidth
    });
    const minHeight: Length | undefined = minLinesTextSize.height;
  ```
3. Obtain the collapsed text and display the **Collapse**/**Expand** button.
  Reduce the number of characters in the received text. When the height of the received text is less than the height of the specified number of lines, display the text in two lines in the collapsed mode.
  ```
  public static getShortText(textSectionAttribute: TextSectionAttribute, lastSpan: string): string {
    let text = TextUtils.getStringFromResource(textSectionAttribute.title);
    const minLinesTextSize: SizeOptions | undefined = uiContext?.getMeasureUtils().measureTextSize({
      textContent: text,
      fontSize: textSectionAttribute.fontSize,
      maxLines: textSectionAttribute.maxLines,
      wordBreak: WordBreak.BREAK_ALL,
      constraintWidth: textSectionAttribute.constraintWidth
    });
    const minHeight: Length | undefined = minLinesTextSize?.height;
    if (minHeight === undefined) {
      return '';
    }
    let textStr: string[] = Array.from(text);
    let leftCursor: number = 0;
    let rightCursor: number = textStr.length;
    let cursor: number = Math.floor(rightCursor / 2);
    let tempTitle: string = '';
    while (true) {
      tempTitle = text.substring(0, cursor) + suffix + lastSpan;
      const currentLinesTextSize: SizeOptions | undefined = uiContext?.getMeasureUtils().measureTextSize({
        textContent: tempTitle,
        fontSize: textSectionAttribute.fontSize,
        wordBreak: WordBreak.BREAK_ALL,
        constraintWidth: textSectionAttribute.constraintWidth
      });
      const currentLineHeight: Length | undefined = currentLinesTextSize?.height;
      if (currentLineHeight === undefined) {
        return '';
      }
      if (currentLineHeight > minHeight) {
        rightCursor = cursor;
        cursor = leftCursor + Math.floor((cursor - leftCursor) / 2);
      } else {
        leftCursor = cursor;
        cursor += Math.floor((rightCursor - cursor) / 2);
      }
      if (Math.abs(rightCursor - leftCursor) <= 1) {
        break;
      }
    }
    return text.substring(0, cursor) + suffix;
  }
  ```

#### Expanding and Collapsing Rich Text

#### Description

In the sample list, implement the expand and collapse functions for rich text, including the display changes of the text and buttons.

1. The text contains emoticons.
2. The text contains characters with different colors and font sizes.
3. When the text exceeds 3 lines, ...Expand should be displayed; after expansion, Collapse should be displayed.
4. Keywords contain hyperlinks.

The currently displayed content needs to be truncated based on the entire text, ultimately showing **...** and **Expand** at the end. For example, the text in the image is relatively long and needs to be truncated at the position of **tide sound and you**. In this scenario, due to the presence of images and different font sizes in the text, it is difficult to calculate the truncation position of the text.

#### How to Implement

Calculate the index of the last character before **...** and the line height to determine the positions of the **Collapse** and **Expand** buttons.

Use layout methods to calculate the actual height of the content that needs to be collapsed. Combined with the width of the button and **...**, calculate the coordinates of the last character in the collapsed text. Convert these coordinates to the corresponding content index, and truncate the text to display the appropriate content.

Add **Collapse** and **Expand** buttons respectively with their interactions to switch between displaying the truncated text content and the full content.

#### Development Procedure

1. Reference the [graphics.text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text) to parse the text and determine the content size.
  Set text parsing rules to parse the string. For example, the image display position, size, text display position, font color, and font size.
2. Set paragraph layout.
  Create a ParagraphBuilder, initialize the text style, and specify the font size and font color. Note that the font size is passed in pixels (px) and needs to be converted using **fp2px**. (During conversion, it is necessary to consider the maximum scale ratio set for the font and the system font scale ratio; specifically, use **min(sysFontScale,maxCustomFontScale)**.)
  ```
  let myTextStyle: text.TextStyle = {
    fontSize: uiContext?.fp2px(fontSize)
  };
  
  let myParagraphStyle: text.ParagraphStyle = {
    textStyle: myTextStyle,
    align: text.TextAlign.START,
    maxLines: 300,
    breakStrategy: text.BreakStrategy.GREEDY,
    wordBreak: text.WordBreak.BREAK_WORD
  };
  
  let fontCollection = new text.FontCollection();
  let paragraphGraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);
  ```
3. Add a placeholder and specify its style.
  Based on the content parsed in the first step, if the content is an image, use **addPlaceholder()** to add an image placeholder. Specify the size of this image (in px), the layout method of the adjacent text, the baseline position of the text, and other such information.
  ```
  paragraphGraphBuilder.addPlaceholder({
    width: item.imgWidth,
    height: item.imgHeight,
    align: text.PlaceholderAlignment.BOTTOM_OF_ROW_BOX,
    baseline: text.TextBaseline.IDEOGRAPHIC,
    baselineOffset: 0
  });
  ```
  If the content to be added is text, use **addText()**. Before adding the text, you can call **pushStyle()** to specify the font size and color.
  ```
  paragraphGraphBuilder.pushStyle({
    fontSize: fontSize,
  });
  paragraphGraphBuilder.addText(item.content);
  ```
  If you need to use the previous text style, pop out the current style using **popStyle()**.
  The size of the text added above and the size of the image placeholder must be consistent with their sizes when displayed in the **Text** control. Otherwise, it will lead to inaccurate calculations.
4. Perform pre-layout.
  After all elements are added, use the **layoutSync()** method of the paragraph to perform pre-layout. The unit of the passed size is also pixels. The width passed to **layoutSync()** must be consistent with the width of **Text** when it is displayed. Otherwise, the calculated result will definitely be inconsistent with the displayed result.
  ```
  let paragraph = paragraphGraphBuilder.build();
  paragraph.layoutSync(textMaxWidth);
  ```
  Calculate the width (**withMore**) of the "..." and the text of the collapse button (expand/collapse).
  ```
  const minLinesTextSize: SizeOptions | undefined = uiContext?.getMeasureUtils().measureTextSize({
    textContent: suffix + lastSpan,
    fontSize: dataModel.fontSize,
  });
  const widthMore = uiContext?.px2vp(Number(minLinesTextSize?.width));
  ```
5. Calculate the coordinates of the truncation position.
  Calculate the Y coordinate of the last character before the ellipsis ("..."). Obtain the height of each line using getLineHeight() and sum them up. For the last line, add half of its height.
  ```
  for (let i = 0; i < textSectionAttribute.maxLines; i++) {
    y += i === textSectionAttribute.maxLines - 1 ? paragraph.getLineHeight(i) / 2 : paragraph.getLineHeight(i);
  }
  ```
6. Calculate the X coordinate of the last character.
  ```
  if (paragraph.getLineWidth(textSectionAttribute.maxLines - 1) + Number(widthMore) >
  textSectionAttribute.constraintWidth) {
    x = textSectionAttribute.constraintWidth - Number(widthMore);
  } else {
    x = paragraph.getLineWidth(textSectionAttribute.maxLines - 1)
  }
  ```
7. Convert the coordinates to the corresponding index.
  Calculate the display index of the last character. After obtaining the X and Y coordinates of the last character, call **getGlyphPositionAtCoordinate()** to retrieve the global index of the character at the given coordinates. This index is the final character index used for display.
  ```
  let positionWithAffinity = paragraph.getGlyphPositionAtCoordinate(x, y);
  let index = 0;
  if (positionWithAffinity.affinity === text.Affinity.UPSTREAM) {
    index = positionWithAffinity.position;
  } else {
    index = positionWithAffinity.position + 1;
  }
  ```
8. Add the **Expand**/**Collapse** button.
  To display the **Expand** button, use the obtained **shortContentArray** for rendering. To display the **Collapse** button, use **textArray** in **RichTextModel** for rendering. Determine whether to display the **Expand** or **Collapse** button based on actual situations and implement it.
  ```
  if (this.textModifier.needProcess && !this.textModifier.exceedOneLine) {
    Span(this.lastSpanAttribute.content[0])
      .fontColor(this.lastSpanAttribute.color)
  } else if (this.textModifier.exceedOneLine) {
    Span(this.lastSpanAttribute.content[1])
      .fontColor(this.lastSpanAttribute.color)
  }
  ```

#### Sample Code

- Implementing the Rich Text Collapse and Expand Function

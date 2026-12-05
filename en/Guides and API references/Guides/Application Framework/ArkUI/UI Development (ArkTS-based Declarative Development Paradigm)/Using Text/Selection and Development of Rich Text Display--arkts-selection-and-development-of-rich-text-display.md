---
title: "Selection and Development of Rich Text Display"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-selection-and-development-of-rich-text-display
fileName: arkts-selection-and-development-of-rich-text-display
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Text"
updated: "2026-12-02 11:51:17"
---
# Selection and Development of Rich Text Display

#### Overview

Rich text format is a text and graphics document format designed for easy viewing across different devices and systems. This topic focuses on the features of components required for displaying rich text data and explores the following common scenarios and their implementation approaches:

- Implementing Highlighted Hyperlink Text
- Implementing Inline Emoji Images
- Implementing Custom Text-Image Elements
- Implementing Icon and Text Composite Elements

#### Capabilities

**Feature**

Rich text in applications may exhibit the following features:

- Diverse text styles: including foreground color, background color, font type, font size, bold, underline, strikethrough, baseline offset, character spacing, line height, and paragraph style.
- Custom effects: supporting borders, shadows, gradients, and background images.
- Mixed text-image layout: capable of embedding emojis, icons, and web images within text.
- Interactive highlighted hyperlinks: highlighting elements like @mentions, #hashtags, phone numbers, email addresses, and HTTPS links.
- Rich gesture interactions: supporting gestures such as click and long press.
- Wide application scope: supporting deployment in any text display area, such as detail pages, list feeds, editors, and popup prompts.

**Capability Support**

The following table summarizes the current capability support of various components (for reference only).

| Technical Solution | [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text)/[RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor)+ [StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring) Styled String | [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text)+[Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span) Child Component | [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text)+ [enableDataDetector()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11) Text Recognition | [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor)+ [addTextSpan()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#addtextspan) | [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-web) | [RichText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richtext)(Deprecated) |
| --- | --- | --- | --- | --- | --- | --- |
| Supported element types | Text, images, and custom elements | [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span), [ImageSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan), [SymbolSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan), [ContainerSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-containerspan) | Types in [TextDataDetectorType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textdatadetectortype11), including phone numbers, links, email addresses, addresses, and time | Text, images, and custom elements | HTML tag elements | Elements within the [tag range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richtext#supported-tags) are supported. |
| Extended element types | Supported | Not supported | Not supported | Supported | Not supported | Not supported |
| Custom element styles | Supported | Style settings within the attribute scope of the [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span), [ImageSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan), [SymbolSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan), [ContainerSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-containerspan) components | Supported (color and decoration line settings) | Supported | Supported (via CSS) | Partially supported (via CSS) |
| Supported element event types | Click and long press | Tap for [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span) and [ImageSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan) | Click | Click and long press | Click | Not supported |
| Custom element events | Supported | Supported | Not supported | Supported | Supported | Not supported |
| Custom extension information | Supported | Self-maintained | Self-maintained | Self-maintained | Self-maintained | Self-maintained |
| Loading and rendering HTML text | Partially supported (only , <span>, and <img>) | Not supported | Not supported | Not supported | Supported | Partially supported: [supported tags](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richtext#supported-tags) |
| Display in a long list | Supported | Supported | Supported | Supported | Not recommended, as it may deteriorate performance. | Not recommended, as it may deteriorate performance. |
| Content-based width/height adaptation | Supported | Supported | Supported | Supported | Not supported | Not supported |

**Suggestions**

You should comprehensively consider features of the requirement scenarios and potential expansion needs, then make technical selections based on capabilities.

| [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text)/[RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor)+ [StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring) Styled String | [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text)+[Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span) and Other Text Child Components | [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) + [enableDataDetector()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11) Text Recognition | [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) + Methods Like [addTextSpan()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#addtextspan) | [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-web) | [RichText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richtext)(Deprecated) |
| --- | --- | --- | --- | --- | --- |
| The style of each element can be updated. The display effect of the rich text format can be customized. The element types can be extended and their styles can be customized. Elements can carry custom extended information. | The structure is clear because it is implemented through the layout of child components. However, it supports only limited element types (such as text, images, and icons). | The usage is relatively simple. Only text content is supported. The recognition capability of the underlying layer is required. Events and menus cannot be customized. | The display effect of the rich text format can be customized. The element types can be extended and the styles can be customized. The style of the custom span cannot be updated. The extended information needs to be maintained by developers. | Supports loading and displaying local web pages, online web pages, and HTML-formatted text; not applicable to specific scenarios such as long lists. | It can load and display text in HTML format and is applicable to scenarios where the element style is within the tag range. It consumes a large amount of memory resources and is not suitable for scenarios such as long lists. It is not suitable for application scenarios where the display effect of HTML strings needs to be customized to a large extent. |

**Selection Roadmap**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/8kl-iaipRK6kKjPcnVeAyg/en-us_image_0000002828549065.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EC4F904BECF2833D9EE4D9FED26BE2F8AA5D95607F231736CC9C19DBCE6A51C)

As shown in the preceding figure, the (https://developer.huawei.com/consumer/en/doc/harmonyos-references/ts-basic-components-text)+[Span](https://developer.huawei.com/consumer/en/doc/harmonyos-references/ts-basic-components-span) component is usually used in simple scenarios because it is easy to use and meets requirements. In contrast,[RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor)+[addTextSpan()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#addtextspan) is more complex and suitable for more complex scenarios. Although the use of [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text)/[RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor)+[StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring) styled strings is more complex, they offer higher compatibility and more extensive functionality. You can customize components based on specific scenarios, making them more versatile. The following sections will detail several common usage examples of attributed strings.

#### Implementing Highlighted Hyperlink Text

#### Description

In social and chat applications, common text elements include highlighted content such as @mentions, #hashtags, and HTTPS links.

#### Implementation

To implement this, simply apply highlighting styles to text elements like @mentions and #hashtags, and add tap events to redirect to their corresponding topic details or user profile pages. The selected approach is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/hwUYjC0CTWOp6cAdAJXXxA/en-us_image_0000002828668993.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=27643DC42AF8352E3C83E20F983DCF941933E4C7BFA25EE7C571A9D625F83398)

You can use the [TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#textstyle) attribute in [StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring) to set the style and use the [GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#gesturestyle) attribute to implement the click event.

#### How to Develop

1. During initialization, define text styles (including font color and size) using the [TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#textstyle) attribute.
  ```
  textAttribute: TextStyle = new TextStyle({
    fontColor: $r('app.color.styled_text_link_font_color'),
    fontSize: LengthMetrics.fp(14)
  });
  ```
2. Use the [GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#gesturestyle) attribute to define the redirection event when a hyperlink is clicked.
  ```
  generateClickStyle(span: MyCustomSpan): GestureStyle {
    return new GestureStyle({
      onClick: () => {
        this.linkClickCallback(span);
      }
    })
  }
  ```
3. Iterate through the text data and generate the styled string.
  ```
  handleStyledString() {
    if (this.systemLanguage === 'zh-Hans') {
      this.spans = TitleLinkMock;
    } else {
      this.spans = TitleLinkMock_EN;
    }
    this.spans.forEach((span) => {
      if (span.url) {
        this.handleLink(span);
      } else {
        this.styledStrings.push(new MutableStyledString(span.content, []));
      }
    });
  
    this.controller = HandleData.handleStyledString(this.styledStrings);
  }
  ```
4. Configure the text styles and click events.
  ```
  handleLink(span: MyCustomSpan) {
    this.styledStrings.push(new MutableStyledString(span.content, [{
      start: 0,
      length: span.content.length,
      styledKey: StyledStringKey.GESTURE,
      styledValue: this.generateClickStyle(span)
    }, {
      start: 0,
      length: span.content.length,
      styledKey: StyledStringKey.FONT,
      styledValue: this.textAttribute
    }
    ]));
  }
  ```
5. Combine the generated attribute information into a styled string and bind it to the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component for rendering.
  ```
  static handleStyledString(styledStrings: MutableStyledString[]): TextController {
    let controller: TextController = new TextController();
    let paragraphStyledString: MutableStyledString = new MutableStyledString('', []);
  
    styledStrings.forEach((mutableStyledString: MutableStyledString) => {
      paragraphStyledString.appendStyledString(mutableStyledString);
    })
  
    controller.setStyledString(paragraphStyledString);
    return controller;
  }
  ```

#### Implementing Inline Emoji Images

#### Description

Custom emoji expressions in text are often transmitted using character sequences like [joy], but are replaced with local or network images during display.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/MQ7yXISRR_C5LxUIMXPxTA/en-us_image_0000002800269110.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBF06F8DEE56021B8C5A6B10A622B89DBFC616B22CAC571B0276056F99A45FAB)

#### Implementation

Displaying emoji images within text requires adjusting style settings without modifying the text content. The following figure shows the available solution.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/TipNyjBVQ6i3vESrsneIBw/en-us_image_0000002800109172.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B32E2D7B599225EFAB49E062113BFDB5B825011275E653895D4505F557F320BB)

You can obtain the image corresponding to the input character, load the image using the [ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#imageattachment) attribute of [StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring), and use the [UserDataSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#userdataspan) attribute to store custom extension information.

#### How to Develop

1. Initialize the mapping between the text and images.
  ```
  export const EMOJI_DATA: Map<string, Resource> = new Map([
    ["[joy]", $r('app.media.smile')]
  ]);
  ```
2. Iterate through the text data and generate the styled string.
  ```
  handleStyledString() {
    this.spans = EmojiMock;
    this.spans.forEach((span) => {
      this.handleEmoji(span);
    });
  
    this.controller = HandleData.handleStyledString(this.styledStrings);
  }
  ```
3. Convert the input text to an image using [ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#imageattachment), and set the image resource and size.
  ```
  handleEmoji(span: MyCustomSpan) {
    this.styledStrings.push(new MutableStyledString(new ImageAttachment({
      resourceValue: EMOJI_DATA.get(span.content),
      size: {
        width: 16,
        height: 16
      }
    })));
  }
  ```
4. Combine the generated attribute information into a styled string and bind it to the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component for rendering.
  ```
  static handleStyledString(styledStrings: MutableStyledString[]): TextController {
    let controller: TextController = new TextController();
    let paragraphStyledString: MutableStyledString = new MutableStyledString('', []);
  
    styledStrings.forEach((mutableStyledString: MutableStyledString) => {
      paragraphStyledString.appendStyledString(mutableStyledString);
    })
  
    controller.setStyledString(paragraphStyledString);
    return controller;
  }
  ```

#### Implementing Custom Text-Image Elements

#### Description

The text contains a combination of a small icon and text, which can be clicked to jump to a details page.

#### Implementation

To implement a text element that integrates a system icon with highlighted text and supports redirection to a details page upon clicks, the following approach can be adopted:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/tyPw-L5RQDODIguMG_HB_w/en-us_image_0000002828549067.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=51F5E3E212D07C3E2564160F7247224249B3F5B128678830CAB4D8933E08D95F)

You need to customize a hyperlink text that contains the system icon. You can use the [ImageAttachment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#imageattachment) attribute in the [StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring) to load the system image, use the [TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#textstyle) attribute to adjust the font style, and use the [GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#gesturestyle) attribute to implement the click event.

#### How to Develop

1. During initialization, define text styles (including font color and size) using the [TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#textstyle) attribute.
  ```
  textAttribute: TextStyle = new TextStyle({
    fontColor: $r('app.color.styled_text_link_font_color'),
    fontSize: LengthMetrics.fp(14)
  });
  ```
2. Use the [GestureStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#gesturestyle) attribute to define the redirection event when a hyperlink is clicked.
  ```
  generateClickStyle(span: MyCustomSpan): GestureStyle {
    return new GestureStyle({
      onClick: () => {
        this.linkClickCallback(span);
      }
    })
  }
  ```
3. Implement the redirection upon clicks.
  ```
  private linkClickCallback: (span: MyCustomSpan) => void =
    (span: MyCustomSpan) => {
      if (span) {
        let uiContext = this.getUIContext();
        let router = uiContext.getRouter();
           if (span.url !== null) {
          router.pushUrl({ url: span.url });
        }
      }
    };
  ```
4. Iterate through the text data and generate the styled string.
  ```
  handleStyledString() {
    if (this.systemLanguage === 'zh-Hans') {
      this.spans = VideoLinkMock;
    } else {
      this.spans = VideoLinkMock_EN;
    }
    this.spans.forEach((span) => {
      if (span.url) {
        this.handleVideoLink(span);
      } else {
        this.styledStrings.push(new MutableStyledString(span.content, []));
      }
    });
  
    this.controller = HandleData.handleStyledString(this.styledStrings);
  }
  ```
5. Configure the small icon, text styles, and click events.
  ```
  handleVideoLink(span: MyCustomSpan) {
    this.styledStrings.push(new MutableStyledString(new ImageAttachment({
      resourceValue: $r('app.media.play_round_rectangle'),
      size: {
        width: $r('app.integer.styled_text_video_link_icon_size'),
        height: $r('app.integer.styled_text_video_link_icon_size')
      },
      verticalAlign: ImageSpanAlignment.CENTER,
      objectFit: ImageFit.Contain
    })));
    this.styledStrings.push(new MutableStyledString(span.content, [{
      start: 0,
      length: span.content.length,
      styledKey: StyledStringKey.GESTURE,
      styledValue: this.generateClickStyle(span)
    }, {
      start: 0,
      length: span.content.length,
      styledKey: StyledStringKey.FONT,
      styledValue: this.textAttribute
    }
    ]));
  }
  ```
6. Combine the generated attribute information into a styled string and bind it to the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component for rendering.
  ```
  static handleStyledString(styledStrings: MutableStyledString[]): TextController {
    let controller: TextController = new TextController();
    let paragraphStyledString: MutableStyledString = new MutableStyledString('', []);
  
    styledStrings.forEach((mutableStyledString: MutableStyledString) => {
      paragraphStyledString.appendStyledString(mutableStyledString);
    })
  
    controller.setStyledString(paragraphStyledString);
    return controller;
  }
  ```

#### Implementing Icon and Text Composite Elements

#### Description

The text contains a custom small icon and text.

#### Implementation

To implement a text-image element that contains a small icon, text, and background color, the following approach can be adopted:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/gmz8PT4fQXiXt-XAY3lm1w/en-us_image_0000002828668995.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=38F9097767798412A026773D063EA79FDAF20CB7B9E36857A8DA56750460A544)

Use [CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#customspan) in [StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring) for rendering.

#### How to Develop

1. Create a [CustomSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#customspan) to draw a custom style.
  ```
  export class MyDrawCustomSpan extends CustomSpan {
    width: number = 0;
    word: string = "drawing";
    height: number = 10;
    systemLanguage: string = 'zh-Hans';
    color: string | undefined = undefined;
    gUIContext: UIContext | undefined = undefined;
  
    // ...
  
    onDraw(context: DrawContext, options: CustomSpanDrawInfo) {
      let canvas = context.canvas;
  
      const brush = new drawing.Brush();
      // ...
  
      let _left = options.x - 50;
      if (this.systemLanguage !== 'zh-Hans') {
        _left = options.x - 40;
      }
  
      let rect: common2D.Rect = {
        left: _left,
        top: options.lineTop + 11,
        right: options.x + this.width,
        bottom: options.lineBottom
      };
  
      let roundRect = new drawing.RoundRect(rect, 10, 10);
      canvas.drawRoundRect(roundRect);
      // ...
  
      const font = new drawing.Font();
      font.setSize(40);
      const textBlob = drawing.TextBlob.makeFromString(this.word, font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
      canvas.attachBrush(brush);
      canvas.drawTextBlob(textBlob, options.x + 5, options.lineBottom - 10);
      canvas.detachBrush();
    }
  
    setWord(word: string) {
      this.word = word;
    }
  }
  ```
2. Iterate through the text data and generate the styled string.
  ```
  handleStyledString() {
    if (this.systemLanguage === 'zh-Hans') {
      this.spans = ImageTextMock;
    } else {
      this.spans = ImageTextMock_EN;
    }
    this.spans.forEach((span) => {
      if (span.url) {
        this.handleImageText(span);
      } else {
        this.styledStrings.push(new MutableStyledString(span.content, []));
      }
    });
  
    this.controller = HandleData.handleStyledString(this.styledStrings);
  }
  ```
3. Configure the custom text-image element.
  ```
  handleImageText(span: MyCustomSpan) {
    let resourceStr = $r('app.media.doc_plaintext_green');
    // ...
  
    this.styledStrings.push(new MutableStyledString(new ImageAttachment({
      resourceValue: resourceStr,
      size: {
        width: 13,
        height: 13
      },
      layoutStyle: {
        margin: { top: 4 }
      },
      verticalAlign: ImageSpanAlignment.CENTER
    })));
    let width = 15 + 40 * span.content.length;
    if (this.systemLanguage !== 'zh-Hans') {
      width = 25 + 21 * span.content.length;
    }
    this.styledStrings.push(new MutableStyledString(new MyDrawCustomSpan(span.content, width, 20,this.systemLanguage,
      span.url, gUIContext)));
  }
  ```
4. Combine the generated attribute information into a styled string and bind it to the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component for rendering and display.
  ```
  static handleStyledString(styledStrings: MutableStyledString[]): TextController {
    let controller: TextController = new TextController();
    let paragraphStyledString: MutableStyledString = new MutableStyledString('', []);
  
    styledStrings.forEach((mutableStyledString: MutableStyledString) => {
      paragraphStyledString.appendStyledString(mutableStyledString);
    })
  
    controller.setStyledString(paragraphStyledString);
    return controller;
  }
  ```

#### Sample Code

- Displaying Rich Text Format Information

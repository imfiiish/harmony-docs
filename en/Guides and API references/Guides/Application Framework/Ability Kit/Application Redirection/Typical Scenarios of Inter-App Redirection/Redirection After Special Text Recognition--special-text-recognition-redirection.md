---
title: "Redirection After Special Text Recognition"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/special-text-recognition-redirection
fileName: special-text-recognition-redirection
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Redirection > Typical Scenarios of Inter-App Redirection"
updated: "2026-12-02 11:50:48"
---
# Redirection After Special Text Recognition

#### Introduction

Special text recognition automatically detects information in a specific format or with specific semantics (such as links, dates, and phone numbers) in text content and assigns interaction functions to the information to implement one-tap redirection or quick operations. This capability allows users to efficiently complete tasks such as accessing web pages, adding events, and making calls without the need to copy and paste, in scenarios like reading, chatting, and office work.

Take social apps as an example. When a user receives a message containing special text during a chat, the system automatically identifies the content and renders it as a clickable link. After the user taps the link, they can quickly perform operations such as opening a web page, jumping to the app details page, making a call, or writing an email, greatly improving user experience and operation efficiency.

This document aims to help developers understand how to identify special text in a text segment in social apps, mark the text as a link, and enable interaction capabilities. Common special text types include:

- HTTP/HTTPS link: After a user taps such a link, the corresponding website is opened in the system browser.
- App Linking link: If the target app has been installed, the user will be redirected to the app details page. If the app has not been installed, the user will be redirected to the web page or AppGallery.
- Date: After a user taps a date, the user can create a schedule.
- Phone number: After a user taps a phone number, the user can choose to make a call, send an SMS message, or save the contact.
- Address: After a user taps an address, the installed map app is launched for navigation.
- Email address: After a user taps an email address, the email app is launched for the user to write an email.

After a user taps the special text, the system automatically displays an operation panel and performs the corresponding action based on the specific type.

#### Typical Scenarios

For example, when users send messages to each other in a social app, the messages may contain standard HTTP/HTTPS links, App Linking links, dates, phone numbers, addresses, and email addresses. These special texts are usually identified as clickable links.

After a user taps the text that has been processed by the system, the corresponding operation menu is displayed. After the user taps an option in the operation menu, the corresponding redirection is performed. The following figures show the effect of tapping various links.

| Type | Standard HTTP/HTTPS link | App Linking link | Date |
| --- | --- | --- | --- |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/Do3ysfeTTyqTtxpyWIxFfQ/en-us_image_0000002828548547.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBA74A7D47494E8C323A8647E31D0F1756674C4163FF931476222DDEA2DEE7E0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/8YgBkRowTqaz4nJHzY9-xw/en-us_image_0000002828668473.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7D4B0CE9BF2439BE34BEB5086F46C1C0E1916171A9AE1B6AD2A648427AA8A84) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/ZwId2qi3RHuVgweBh9d4ew/en-us_image_0000002800268592.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=C135C33F01E675E9350BD8E60BC6DD7B5E01578485DABE5F5F0DA4BFDB2A775D) |
| Type | Phone number | Address | Email address |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/iNV6yCAXRl20_eAo2e-euQ/en-us_image_0000002800108654.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6A28103B6516AFA1D1D832C1C59E955E2A9ADCFC08E002DDD8270C98A7B553B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/6cxRe638S1Sz6rgfgLTXhA/en-us_image_0000002828548549.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=55AEB543D87884C7CB8AFBF00D55B18E54A77ECA9D454A830600E26DFEEE968C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/-pdZAGJXQaSafAIohBwHFg/en-us_image_0000002828668475.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=18243324D7266E78F494D0FFDBA6187BCD09AEFF44517A2E97786D7924BEE940) |

All phone numbers in this document are for reference only and are not real phone numbers.

#### How to Implement

#### Key Technologies

The **Text** component provides the [enableDataDetector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11) attribute. You can set this attribute to true to enable special entity recognition for text. If a text contains standard HTTP/HTTPS links, App Linking links, dates, phone numbers, addresses, and email addresses, these special texts are automatically identified as clickable links. When an entity is tapped or right-clicked, the corresponding entity operation menu is displayed based on the entity type. When an entity is left-clicked, the first option in the menu is directly responded to.

The following table lists whether common text and input components support the [enableDataDetector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11) attribute.

| Component | Whether enableDataDetector Is Supported |
| --- | --- |
| Text | Yes |
| TextArea | No |
| TextInput | No |
| RichEditor | Yes |
| RichText | No |

#### Development Process

1. Define a component with an avatar and text.
  Encapsulate the component such as **TextLink**. The parameters include the avatar resource (**img**) and text content (**text**).
  ```
  @Component
  export default struct TextLink {
    @State enableDataDetector: boolean = true;
    public img: string | PixelMap | Resource = $r('app.media.Public_avatar');
    public text: ResourceStr = '';
  
    // ...
  }
  ```
2. Set the component style.
  Assign appropriate UI styles to elements such as avatar and text to enhance the display effect of chats or content streams.
  ```
  Row() {
    Image(this.img)
      .width(36)
      .height(36)
    Row() {
      Text(this.text)
        .enableDataDetector(this.enableDataDetector)
    }
    .borderRadius({
      topLeft: 2,
      topRight: 16,
      bottomLeft: 16,
      bottomRight: 16
    })
    .margin({ left: 8 })
    .padding({
      left: 12,
      right: 12,
      top: 12,
      bottom: 12
    })
    .backgroundColor(Color.White)
    .constraintSize({ maxWidth: 300 })
    .width('100%')
  }
  .alignItems(VerticalAlign.Top)
  .margin({
    left: 16,
    right: 16,
    bottom: 12
  })
  .width('100%')
  ```
3. Enable special text recognition.
  Enable the [enableDataDetector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11) attribute for the **Text** component to automatically identify and mark special text such as links, dates, phone numbers, addresses, and email addresses in a text segment.
  ```
  Text(this.text)
    .enableDataDetector(this.enableDataDetector)
  ```
4. Verify the recognition effect.
  Pass text content that contains standard HTTP/HTTPS links, App Linking links, dates, phone numbers, addresses, and email addresses to the **TextLink** component. The content is displayed in an interactive manner.

#### Sample Code

- Special Text Recognition Using enableDataDetector

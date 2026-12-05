---
title: "Fitting In the Page Content Layout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-fit-content
fileName: web-fit-content
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Web Rendering and Layout"
updated: "2026-12-02 11:49:53"
---
# Fitting In the Page Content Layout

When using the adaptive page content layout mode of the **Web** component size, [layoutMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#layoutmode11)([WebLayoutMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#weblayoutmode11).FIT_CONTENT), the size of the **Web** component can adapt to the page content.

For details about how to adapt web pages to multiple devices, see [Responsive Layout on Web](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-web-adaptation).

#### When to Use

This mode is applicable to the scenario where the **Web** component needs to be expanded based on the web page height and scrolls with other system components. The following are examples:

- Long articles. In this scenario, there are other system components at the same layout level of the Web component, such as the comment area and toolbar.
- Home page of a long page. In this scenario, there are other system components at the same layout level of the Web component, such as the grid menu.

**System-adaptive web layout**

As shown in Figure 1, the height of the **Web** component is the same as the screen height, and the height of the HTML 5 page is 8000 px, which is greater than the height of the **Web** component. In this case, a scroll bar is displayed in the **Web** component. When the **Web** component is scrolled, a part of the page is hidden, and the screen cannot be fully used to display the web page, resulting in poor user experience, as shown in Figure 2.

| Figure 1 Web layout following the system | Figure 2 Real effect of the web layout |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/LBBkPO8OQTOVvDneIytcoA/en-us_image_0000002800109600.png?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC45585A7C39197EC5D5310FD1CE3AA382493DCACB1A945021A37E7CCF117E5C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/Ffg3c1mDReesIHlkan4puQ/en-us_image_0000002828549493.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA5097EDD05D5093C0106D71CF0AFAF301F11E01471D69A2EAB7289DCCC5B7A7) |

**Content-fitting web layout**

As shown in Figure 3, the height of the **Web** component automatically adapts to the HTML5 page. As shown in the right figure, the height of the **Web** component and the HTML5 page is 8000 px. In this case, no scroll bar is generated in the **Web** component. When a user scrolls the page, other ArkUI components are scrolled at the same time, and the **Web** component is displayed on the entire screen. Figure 4 shows the actual effect.

| Figure 3 Web layout fitting in the page content | Figure 4 Real effect of the web layout |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/gZqRYr__RdiuxfC_EfaxgA/en-us_image_0000002828669421.png?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=174FEE61D14B6E9908F6E0C2DE498FFEFA85958E7D0758567B9148FA482F268C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/95M1OHIARLSxMmq7Ggs1Tg/en-us_image_0000002800269538.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC4864CCE0C3D5E624696FCE0856770CC77A956B4A994EA6C974E39F544706AE) |

#### Specifications and Constraints

1. You are advised to set the rendering mode to synchronous to avoid exceptions (white screen and layout errors) caused by the excessive component size.
2. You are advised to set overScrollMode (over-scroll mode) to disabled. When over-scroll mode is enabled and you slide to the edge of the Web page, the Web component bounces back with an elastic animation, which conflicts with the bounce-back of the Scroll component and affects the user experience.
3. When keyboardAvoidMode is set to RESIZE_CONTENT, this avoidance mode does not take effect.
4. Page gesture zooming is not supported.
5. Using the height attribute of the Web component to change the component height is not supported.
6. Only the component height can adapt to the page content. Adaptive width is not supported.
7. The waterfall page is not supported.

#### Sample Code

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct WebHeightPage {
  private webviewController: WebviewController = new webview.WebviewController();
  private scroller: Scroller = new Scroller();

  build() {
    Navigation() {
      Column() {
        Scroll(this.scroller) {
          Column() {
            Web({
              src: $rawfile('fit_content.html'),
              controller: this.webviewController,
              renderMode: RenderMode.SYNC_RENDER // Set the synchronous rendering mode.
            })
              .layoutMode (WebLayoutMode.FIT_CONTENT) // Set the Web component size to fit in the page content.
              .overScrollMode (OverScrollMode.NEVER) // Disable the overscroll mode.
            Text('Comments')
              .fontSize(28)
              .fontColor('#FF0F0F')
              .height(100)
              .width('100%')
              .backgroundColor('#f89f0f')
          }
        }
      }
    }
    .title('Title')
  }
}
```

The code for the **fit_content.html** page is as follows:

```
<!-- fit_content.html -->
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1, user-scalable=no">
    <title>Fit-Content</title>
</head>
<body>
<div>
    <div><h2 id="When to use">When to use</h2>
        <p>ArkWeb provides Web components to display web page content in applications. The common application scenarios are as follows:</p>
        <ul>
            <li><p>
                Web page integration: Applications can use Web components to embed web page content to reduce development costs and improve development and operation efficiency.</p>
            </li>
            <li><p>
                Web browsing: Browser applications can use Web components to open third-party web pages, browse web pages in traceless mode, and set advertisement blocking.</p>
            </li>
            <li><p>Applet: Host applications of the applet type can use web components to render applet pages. </p></li>
        </ul>
    </div>
    <div><h2 id="Capabilities">Capabilities</h2>
        <p>The Web component provides various capabilities for controlling web pages, including: </p>
        <ul>
            <li><p>Web page loading: Declarative loading and off-screen loading of web pages. </p></li>
            <li><p>Lifecycle management: Managing the lifecycle of components and notifying web pages of loading status changes. </p></li>
            <li><p>Common attributes and events: User-Agent management, cookie and storage management, font and dark mode management, and permission management. </p>
            </li>
            <li><p>
                Interaction with the application UI: The text selection menu, context menu, and file upload page can be customized to interact with the application UI. </p>
            </li>
            <li><p>Applications can interact with web pages through JavaScriptProxy. </p></li>
            <li><p>Security and privacy: Incognito browsing mode, advertisement blocking, and Advanced Security mode. </p></li>
            <li><p>Maintenance and debugging capability: DevTools debugging and Crashpad (used to collect Web component crash information).
            </p></li>
            <li><p>
                Other advanced capabilities: same-layer rendering with system components, network and media playback takeover, and custom input method for Web component text boxes. </p>
            </li>
        </ul>
    </div>
    <div><h2 id="Constraints">Constraints</h2>
        <ul>
            <li>Web kernel version: ArkWeb is developed based on Chromium M114.</li>
        </ul>
    </div>
</div>
</body>
</html>
```

#### FAQs

#### What should I do if the scroll bar still appears in the Web component when FIT_CONTENT is set?

**Possible Causes**

- The height of the internal HTML5 page exceeds 7680 px (physical pixel), but the rendering mode is not set to synchronous rendering mode.
- The metaviewport attribute is not configured.

**Solution**

- Change the rendering mode to synchronous rendering mode.
- Configure <meta name="viewport" content="width=device-width, initial-scale=1.0"> on the HTML5 page.

#### What should I do if a white screen is displayed or the page disappears after FIT_CONTENT is set?

**Possible Causes**

The height of the DOM node of the core content is 0.

There is a calculation conflict between the CSS style height: <number> vh and the adaptive page layout of the **Web** component size. Check whether height: <number> vh is the first height CSS style within the body node. In the following structure, the height of the DOM node with the ID 2 will be 0.

```
<body>
  <div id = "1">
    <div id = "2" style = "height: 100vh">Child DOM</div>
    <div id = "3" style = "height: 20px">Child DOM</div>
  </div>
</body>
```

**Solution**

- Use a specific height style for the child DOM to extend the parent element.
  ```
  <body>
    <div id = "1">
      <div id = "2"><div style = "height: 20px"></div></div>
      <div id = "3" style = "height: 20px">Child DOM</div>
    </div>
  </body>
  ```
- Use the actual height style for the parent element.
  ```
  <body>
    <div id = "1">
      <div id = "2" style = "height: 20px">Child DOM</div>
      <div id = "3" style = "height: 20px">Child DOM</div>
    </div>
  </body>
  ```

---
title: "Using Theme Fonts (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-font-arkts
fileName: theme-font-arkts
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Text > Font Management"
updated: "2026-12-02 11:47:09"
---
# Using Theme Fonts (ArkTS)

#### Overview

Theme fonts are specialized custom fonts available for use in theme applications. You can enable them using specific APIs.

#### Implementation Mechanism

**Figure 1** Switching and using theme fonts

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/5ld73DGoT4CAfZnvaMRo_w/en-us_image_0000002828669989.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=24938EC9CD0FCFD1966713E1566B2C98BA1CBC6968EE49A583E31D2D87F1B124)

For the switching and usage of theme fonts, the application must subscribe to the theme font change event. Upon receiving the event, the application needs to actively trigger a page refresh to enable theme font switching. Otherwise, the theme font changes will only take effect after the application is restarted.

#### Available APIs

The following table lists the APIs for registering and using theme fonts. For details, see [@ohos.graphics.text (Text)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text).

| Name | Description |
| --- | --- |
| getGlobalInstance(): FontCollection | Obtains a global font collection instance. |

#### How to Develop

1. Make sure that you can apply a theme font in the theme applications on your device.
2. Import the required module.
  ```
  import { text } from '@kit.ArkGraphics2D';
  ```
3. Call the **getGlobalInstance()** API to obtain the global font collection object. The system framework only passes theme font information to the global font collection object during theme font registration.
  ```
  // Obtain the global FontCollection instance of the font manager.
  let fontCollection = text.FontCollection.getGlobalInstance();
  ```
4. Create a paragraph style and use the font collection instance to construct a **ParagraphBuilder** instance for generating paragraphs.
  When generating a paragraph object and setting paragraph style parameters, do not specify the fontFamilies attribute. Otherwise, the system prioritizes the specified font over the theme font.
  If no theme font is configured in the system **theme app**, the system default font is used for rendering.
  ```
  // Set the text style.
  let myTextStyle: text.TextStyle = {
    color: { alpha: 255, red: 255, green: 0, blue: 0 },
    fontSize: 33
  };
  // Create a paragraph style object to set the typography style.
  let myParagraphStyle: text.ParagraphStyle = {
    textStyle: myTextStyle,
    align: text.TextAlign.JUSTIFY,
    wordBreak: text.WordBreak.NORMAL
  };
  // Create a paragraph generator.
  let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);
  ```
5. Set the text style, add text content, and generate paragraph text for subsequent text drawing and display.
  ```
  // Set the text style in the paragraph generator.
  paragraphBuilder.pushStyle(myTextStyle);
  // Set the text content in the paragraph generator.
  paragraphBuilder.addText("Hello World. \nThis is the theme font.");
  // Generate a paragraph using the paragraph generator.
  let paragraph = paragraphBuilder.build();
  ```
6. Create a render node and save it to an array. (This sample code is simplified and uses an array as the container. During development, you should choose a proper container based on your use case to ensure that the addition and deletion of nodes correspond to each other.)
  ```
  // Create a render node array.
  const renderNodeMap: Array<RenderNode> = new Array();
  // Create a node controller.
  class MyNodeController extends NodeController {
    private rootNode: FrameNode | null = null;
    makeNode(uiContext: UIContext): FrameNode {
      this.rootNode = new FrameNode(uiContext);
      if (this.rootNode == null) {
        return this.rootNode;
      }
      const renderNode = this.rootNode.getRenderNode();
      if (renderNode != null) {
        renderNode.frame = { x: 0, y: 0, width: 300, height: 50 };
        renderNode.pivot = { x: 0, y: 0 };
      }
      return this.rootNode;
    }
    addNode(node: RenderNode): void {
      if (this.rootNode == null) {
        return;
      }
      const renderNode = this.rootNode.getRenderNode();
      if (renderNode != null) {
        renderNode.appendChild(node);
        // Add the node to the render node array.
        renderNodeMap.push(node);
      }
    }
    clearNodes(): void {
      if (this.rootNode == null) {
        return;
      }
      const renderNode = this.rootNode.getRenderNode();
      if (renderNode != null) {
        renderNode.clearChildren();
        // Remove the node from the render node array.
        renderNodeMap.pop();
      }
    }
  }
  ```
7. Create and export the render node update function for files (such as EntryAbility.ets) to use. The purpose of redrawing the node is to update the font information in the typography. If the font information is not updated, the residual result may be used, causing garbled characters.
  ```
  // Export the render node update function.
  export function updateRenderNodeData() {
    renderNodeMap.forEach((node) => {
      // Trigger node redrawing.
      node.invalidate();
    });
  }
  ```
8. Receive the theme font change event in EntryAbility.ets and call the render node update function.
  ```
  import { AbilityConstant, Configuration, UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { window } from '@kit.ArkUI';
  import { updateRenderNodeData } from '../pages/Index';
  
  // ...
  
  export default class EntryAbility extends UIAbility {
    preFontId = "";
    // ...
  
    onConfigurationUpdate(newConfig: Configuration): void {
      let fontId = newConfig.fontId;
      if (fontId && fontId !== this.preFontId) {
        this.preFontId = fontId;
        updateRenderNodeData();
        // ...
      }
    }
  }
  ```

#### Effect

The following figures show how text is rendered with different theme fonts in a theme application.

The following figures are for reference only.

**Figure 2** Effect of theme font 1

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/SGpxocjWQyi10Njey5OcUA/en-us_image_0000002800270102.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=F26E10EA9E6C0FF59150ECD89C11E66FB0F41F6AA92C39784BE3B6D1219BBE2F)

**Figure 3** Effect of theme font 2

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/a1pAFwdXRL2zfwikpZPGgg/en-us_image_0000002800110164.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=54AFE7617DA21C67D1271C88D4263A92AE6EC49A22227A8431B0E0B97FB078E5)

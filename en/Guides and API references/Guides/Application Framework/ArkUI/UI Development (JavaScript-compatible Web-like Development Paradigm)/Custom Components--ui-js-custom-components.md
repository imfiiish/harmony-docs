---
title: "Custom Components"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-custom-components
fileName: ui-js-custom-components
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm)"
updated: "2026-12-02 11:50:04"
---
# Custom Components

The ArkUI framework that uses the JavaScript-compatible web-like development paradigm supports custom components for you to extend existing components. You can encapsulate custom private attributes and events into new components to reuse them multiple times in your project. This also improves code readability. The following is an example:

- Building a custom component
  ```
  <!-- comp.hml -->
   <div class="item"> 
     <text class="title-style">{{title}}</text>
     <text class="text-style" onclick="childClicked" focusable="true">Click to view the hidden text.</text>
     <text class="text-style" if="{{showObj}}">hello world</text>
   </div>
  ```
  ```
  /* comp.css */
   .item {
     width: 700px;
     flex-direction: column;
     height: 300px;
     align-items: center;
     margin-top: 100px;
   }
   .text-style {
     width: 100%;
     text-align: center;
     font-weight: 500;
     font-family: Courier;
     font-size: 36px;
   }
   .title-style {
     font-weight: 500;
     font-family: Courier;
     font-size: 50px;
     color: #483d8b;
   }
  ```
  ```
  // comp.js
   export default {
     props: {
       title: {
         default: 'title',
       },
       showObject: {},
     },
     data() {
       return {
         showObj: this.showObject,
       };
     },
     childClicked () {
       this.$emit('eventType1', {text: 'Receive the parameters from the child component.'});
       this.showObj = !this.showObj;
     },
   }
  ```
- Importing the custom component
  ```
  <!-- xxx.hml -->
   <element name='comp' src='../../common/component/comp.hml'></element> 
   <div class="container"> 
     <text>Parent component: {{text}}</text>
     <comp title="Custom component" show-object="{{isShow}}" @event-type1="textClicked"></comp>
   </div>
  ```
  ```
  /* xxx.css */
   .container {
     background-color: #f8f8ff;
     flex: 1;
     flex-direction: column;
     align-content: center;
   }
  ```
  ```
  // xxx.js
   export default {
     data: {
       text: 'Start',
       isShow: false,
     },
     textClicked (e) {
       this.text = e.detail.text;
     },
   }
  ```

In this example, the parent component passes the customized attribute through **title** to the child component, and the child component receives the attribute value in **props**. The child component passes **text** to the parent through the bound event, and the passed value is obtained via **e.detail**. To successfully bind the child component event to the parent component, ensure that the event name meet the requirements for event binding. For details, see [Basic Usage of Custom Components](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-custom-basic-usage). The following figures show how the custom component works.

**Figure 1** Running effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/Hs9-wICLSjSi_oL_23arXQ/en-us_image_0000002800109534.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EF01E34CD54F2396FFE273B9C92CC6BAA188D76007C6B82D36E28C88D9F497E)

---
title: "slot"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-custom-slot
fileName: js-components-custom-slot
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Custom Components"
updated: "2026-12-02 11:59:52"
---
# slot

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### Default Slot

You can use the **<slot>** tag in a custom component to carry the content defined in the parent component. Using the **<slot>** tag allows more flexible control over the content elements of a custom component. The usage is as follows:

```
<!-- comp.hml -->
<div class="item">  
   <text class="text-style">The following uses the content defined in the parent component.</text> 
   <slot></slot> 
</div>
```

The following references the custom component:

```
<!-- xxx.hml --> 
 <element name='comp' src='../common/component/comp.hml'></element>  
 <div class="container">  
   <comp>
     <text class="text-style">Content defined in the parent component</text> 
   </comp>  
 </div>
```

#### Named Slot

When multiple slots are needed inside a custom component, you can name them, so that you can specify the slot in which you want to fill content by setting the **<name>** attribute.

```
<!-- comp.hml -->
<div class="item">  
   <text class="text-style">The following uses the content defined in the parent component.</text> 
   <slot name="first"></slot>
   <slot name="second"></slot> 
</div>
```

The following references the custom component:

```
<!-- xxx.hml --> 
 <element name='comp' src='../common/component/comp.hml'></element>  
 <div class="container">  
   <comp>
     <text class="text-style" slot="second">Fill in the second slot.</text> 
     <text class="text-style" slot="first">Fill in the first slot.</text>
   </comp>  
 </div>
```

**<name>** and **<slot>** do not support dynamic data binding.

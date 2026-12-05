---
title: "Supporting SmartFill for HTML5"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-h5
fileName: scenario-fusion-h5
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill > Integrating SmartFill to Apps Using Third-Party Frameworks and HTML5"
updated: "2026-12-02 11:49:27"
---
# Supporting SmartFill for HTML5

This section describes how to implement SmartFill when an HTML5 file is loaded in web components within ArkWeb.

#### Prerequisites

- The SmartFill function has been enabled on the user device. To enable the function, a user needs to go to **Settings** > **Privacy and security** > **SmartFill** on their device.
- The device has been connected to the Internet and a HUAWEI ID has signed in on the device.
- The app has integrated [SmartFill](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-introduction-to-smart-fill#requesting-to-integrate-smartfill).

#### Display Effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/OFV6k6XlRuek4vmiqAhsnw/en-us_image_0000002800110634.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F22557B55796B9E113DF0DECEB2260A58ECB87F4F98A7F46BDC849731174A7C)

#### Sample Code 1

Load HTML5 files in [web components](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web) within ArkWeb.

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct Index {
  controller: webview.WebviewController = new webview.WebviewController();
  build() {
    Column() {
      // Load the HTML5 file during component creation.
      Web({ src: $rawfile('autofill_h5.html'), controller: this.controller })
    }
  }
}
```

#### Sample Code 2

The following is an example of loading **autofill_h5.html**: Configure the [autocomplete](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-mappingrelationship#mapping-between-html5-autocomplete-and-harmonyos-contenttype) attribute for the input box (subnode of the form) to support SmartFill. In the code, include the form submission API link in **action**. After form submission and the page navigation information changes, if the conditions for saving recent forms are met, the corresponding pop-up will be displayed. The following is a configuration example:

```
<!DOCTYPE html>
<html>
<head>
    <meta content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=0;" name="viewport"/>
    <title>SmartFill H5 Test</title>
</head>
<body>
<h4>SmartFill H5 Test</h4>
<!--The link of the form submission interface must be configured for the value of the action tag.-->
<form method="POST" action="">
    <label for="nickname" style="width: 90px; display: inline-block; text-align: end;">Nickname:</label>
    <!--Smart fill is supported by configuring the autocomplete attribute.-->
    <input type="text" id="nickname" autocomplete="nickname"/><br/><br/>
    <label for="name" style="width: 90px; display: inline-block; text-align: end;">Name:</label>
    <input type="text" id="name" autocomplete="name"/><br/><br/>
    <label for="tel-national" style="width: 90px; display: inline-block; text-align: end;">Phone:</label>
    <input type="number" id="tel-national" autocomplete="tel-national"/><br/><br/>
    <label for="email" style="width: 90px; display: inline-block; text-align: end;">Email:</label>
    <input type="text" id="email" autocomplete="email"/><br/><br/>
    <label for="id-card-number" style="width: 90px; display: inline-block; text-align: end;">ID number:</label>
    <input type="number" id="id-card-number" autocomplete="id-card-number"/><br/><br/>
    <label for="street-address" style="width: 90px; display: inline-block; text-align: end;">Address with street information:</label>
    <input type="text" id="street-address" autocomplete="street-address"/><br/><br/>
    <div align="center">
        <button type="submit" style="width: 80px">Submit</button>
    </div>
</form>
</body>
</html>
```

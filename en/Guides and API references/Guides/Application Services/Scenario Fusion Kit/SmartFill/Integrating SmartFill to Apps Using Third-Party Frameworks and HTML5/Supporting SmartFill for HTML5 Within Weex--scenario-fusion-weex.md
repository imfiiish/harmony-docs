---
title: "Supporting SmartFill for HTML5 Within Weex"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-weex
fileName: scenario-fusion-weex
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill > Integrating SmartFill to Apps Using Third-Party Frameworks and HTML5"
updated: "2026-12-02 11:49:37"
---
# Supporting SmartFill for HTML5 Within Weex

**Note:**

Currently, only apps that use HarmonyOS-adapted third-party frameworks are supported.

#### Prerequisites

- The SmartFill function has been enabled on the user device. To enable the function, a user needs to go to **Settings** > **Privacy and security** > **SmartFill** on their device.
- The device has been connected to the Internet and a HUAWEI ID has signed in on the device.
- The app has integrated [SmartFill](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-introduction-to-smart-fill#requesting-to-integrate-smartfill).

#### Development Preparations

Configure a HarmonyOS-adapted Weex project.

#### Display Effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/C-hKPaggS5qxJnzjoUUnGg/en-us_image_0000002800110636.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=5912DD66F63BE214079FF844001F96248433A1133CAD0920AC77F3A8E487C37C)

#### Sample Code

Configure the [autocomplete](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-mappingrelationship#mapping-between-html5-autocomplete-and-harmonyos-contenttype) attribute for the input box (subnode of the form) to support SmartFill. In the code, include the form submission API link in **action**. After form submission and the page navigation information changes, if the conditions for saving recent forms are met, the corresponding pop-up will be displayed. The code is as follows:

```
<template>
  <div class="text-auto-fill">
    <text class="header">Weex H5 Test</text>
    <form action="">
      <div class="form-item">
        <label for="nickname" class="label">Nickname</label>
        <div class="input">
          <input id="nickname" type="text" class="form-value" name="nickname" autocomplete="nickname">
        </div>
      </div>
      <div class="form-item">
        <label for="name" class="label">Name</label>
        <div class="input">
          <input id="name" type="text" class="form-value" name="name" autocomplete="name">
        </div>
      </div>
      <div class="form-item">
        <label for="tel-national" class="label">Phone</label>
        <div class="input">
          <input id="tel-national" type="number" class="form-value" name="tel-national" autocomplete="tel-national">
        </div>
      </div>
      <div class="form-item">
        <label for="email" class="label">Email</label>
        <div class="input">
          <input id="email" type="text" class="form-value" name="email" autocomplete="email">
        </div>
      </div>
      <div class="form-item">
        <label for="id-card-number" class="label">ID card number</label>
        <div class="input">
          <input id="id-card-number" type="number" class="form-value" name="id-card-number" autocomplete="id-card-number">
        </div>
      </div>
      <div class="form-item">
        <label for="street-address" class="label">Address with street information</label>
        <div class="input">
          <input id="street-address" type="text" class="form-value" name="street-address" autocomplete="street-address">
        </div>
      </div>
      <div class="form-button">
        <button class="button" type="submit">Submit</button>
      </div>
    </form>
  </div>
</template>
<script>
export default {
  data () {
    return {}
  }
}
</script>
<style scoped>
.header {
  width: 100%;
  display: flex;
  justify-content: center;
  font-size: 20px;
}
.form-item {
  display: flex;
  flex-wrap: wrap;
  flex-direction: row;
  align-items: center;
  justify-content: flex-start;
  margin-top: 20px;
  .label {
    width: 30%;
    line-height: 1.6;
    text-align: right;
  }
  .input {
    width: 50%;
    .form-value {
      width: 100%;
      line-height: 1.6;
      border-style: solid;
      border-width: 1px;
      border-color: #333333;
    }
  }
}
.form-button {
  width: 100%;
  margin-top: 20px;
  display: flex;
  align-items: center;
  .button {
    background-color:  blue;
    color: white;
    height: 25px;
    border: 0;
    font-size: 15px;
    border-radius: 10px;
    width: 120px;
    text-align: center;
  }
}
</style>
```

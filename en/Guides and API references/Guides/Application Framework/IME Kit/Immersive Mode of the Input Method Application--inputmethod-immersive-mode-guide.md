---
title: "Immersive Mode of the Input Method Application"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-immersive-mode-guide
fileName: inputmethod-immersive-mode-guide
lang: en
section: "Guides and API references > Guides > Application Framework > IME Kit"
updated: "2026-12-02 11:49:45"
---
# Immersive Mode of the Input Method Application

#### When to Use

To implement consistent immersive experience, a communication mechanism between foreground applications and input method applications is provided. You can set the immersive input mode based on the immersive mode of the foreground application.

#### Working Principles

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/yMn01UnrRpW6gn1zmn3Rrg/en-us_image_0000002828669555.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8C92ACE5E4A2952AC7F6437AA26569C9C96EF169B956F8BDAA744B19575A414)

- The foreground application sets the desired immersive mode based on the application scenario.
- The desired immersive mode of the foreground application is then passed to the input method application through the input method framework.
- The input method application determines the final immersive mode for the input method framework based on the immersive mode of the foreground application.

#### Access Guide

1. The foreground app sets the immersive mode for the edit box through [keyboardappearance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#keyboardappearance15). The following is the sample code.
  ```
  TextArea({placeholder: 'Immersive mode'})
    .keyboardAppearance(KeyboardAppearance.IMMERSIVE)
  
  TextArea({placeholder: 'Non-immersive mode'})
    .keyboardAppearance(KeyboardAppearance.NONE_IMMERSIVE)
  ```
2. The input method app subscribes to the editor attribute change event [editorAttributeChanged](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#oneditorattributechanged10), and detects the immersive mode expected by the foreground app through the immersiveMode field in the callback parameter EditorAttribute. The following is the sample code.
  ```
  // Check whether the immersive mode is used. If the immersive mode is used, select the immersive mode.
  inputMethodEngine.getKeyboardDelegate().on("editorAttributeChanged", (attr : inputMethodEngine.EditorAttribute) => {
    console.info('recv editorAttributeChanged, immersiveMode: ', attr.immersiveMode);
    if (attr.immersiveMode == inputMethodEngine.ImmersiveMode.DARK_IMMERSIVE) {
      this.panel?.setImmersiveMode(inputMethodEngine.ImmersiveMode.DARK_IMMERSIVE);
      console.info('recv editorAttributeChanged, panel:', this.panel?.getImmersiveMode());
    }
  })
  ```
3. The input method app sets the immersive mode through [setimmersivemode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#setimmersivemode15).
  - The **IMMERSIVE** mode is determined by the input method application.
  - The input method application cannot set the **IMMERSIVE** mode to the input method framework.
  - If the input method app receives IMMERSIVE as the immersive mode expected by the foreground app, it is recommended that the input method app set the final immersive mode to light immersive mode (LIGHT_IMMERSIVE) or dark immersive mode (DARK_IMMERSIVE) based on the current system theme mode.
  The following sample code shows how to set the immersive mode. You must first use [createPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#createpanel10) to obtain a panel instance, and then call the **setImmersiveMode** API using the obtained instance.
  ```
  // Check whether the immersive mode is used. If the immersive mode is used, select the immersive mode.
  inputMethodEngine.getKeyboardDelegate().on("editorAttributeChanged", (attr : inputMethodEngine.EditorAttribute) => {
    console.info('recv editorAttributeChanged, immersiveMode: ', attr.immersiveMode);
    if (attr.immersiveMode == inputMethodEngine.ImmersiveMode.DARK_IMMERSIVE) {
      this.panel?.setImmersiveMode(inputMethodEngine.ImmersiveMode.DARK_IMMERSIVE);
      console.info('recv editorAttributeChanged, panel:', this.panel?.getImmersiveMode());
    }
  })
  ```

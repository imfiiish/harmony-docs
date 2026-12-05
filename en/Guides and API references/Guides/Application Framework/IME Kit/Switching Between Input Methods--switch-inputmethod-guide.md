---
title: "Switching Between Input Methods"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/switch-inputmethod-guide
fileName: switch-inputmethod-guide
lang: en
section: "Guides and API references > Guides > Application Framework > IME Kit"
updated: "2026-12-02 11:49:44"
---
# Switching Between Input Methods

You can use the APIs of the input method framework service to easily switch between input methods and input method subtypes.

1. The following APIs can be called only in the current input method application.
2. This example assumes that an input method application has been executed. For details about how to implement an input method application, see [Implementing an Input Method Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-application-guide).

#### Switching Between Input Method Subtypes

1. In the input method application in use, call [switchCurrentInputMethodSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod#inputmethodswitchcurrentinputmethodsubtype9) with the target [InputMethodSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod-subtype#inputmethodsubtype) to switch to another subtype of the current input method.
  ```
  async switchCurrentInputMethodSubtype(item: InputMethodSubtype) {
    try {
      let isSuccess = await inputMethod.switchCurrentInputMethodSubtype(item);
      if (isSuccess) {
        this.currentInputMethodSubtype = inputMethod.getCurrentInputMethodSubtype().id;
      }
    } catch (err) {
      let error: BusinessError = err as BusinessError;
      console.error(`SwitchCurrentInputMethodSubtype error: ${error.code} ${error.message}`);
    }
  }
  ```
2. Register a listener in the input method application for subtype changes, so as to load a subtype-specific keyboard UI.
  ```
  // Register a listener in the input method application for subtype changes.
  inputMethodAbility.on('setSubtype', (inputMethodSubtype: InputMethodSubtype) => {
    if (inputMethodSubtype.id === 'InputMethodExtAbility') {
      AppStorage.setOrCreate('subtypeChange', CustomInputMethodSubtype.english);
    }
    if (inputMethodSubtype.id === 'InputMethodExtAbility1') {
      AppStorage.setOrCreate('subtypeChange', CustomInputMethodSubtype.chinese);
    }
  });
  ```

#### Switching Between Input Methods

In the input method application in use, call [switchInputMethod](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod#inputmethodswitchinputmethod9) with the target [InputMethodProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod#inputmethodproperty8) to switch to another input method.

```
async switchInputMethod(item: string) {
  try {
    this.inputMethods = await inputMethod.getSetting().getInputMethods(true); // Obtain the list of enabled input methods.
    let currentInputMethod = inputMethod.getCurrentInputMethod(); // Obtain the current input method.
    for (let i = 0; i < this.inputMethods.length; i++) {
      if (this.inputMethods[i].name === item && item != currentInputMethod.name) { // Switch only if this is the target input method and is not the current input method.
        await inputMethod.switchInputMethod(this.inputMethods[i]);
        this.currentInputMethodName = inputMethod.getCurrentInputMethod().name; // Update the current input method.
        this.currentInputMethodSubtype = inputMethod.getCurrentInputMethodSubtype().id; // Update the current subtype.
      }
    }
  } catch (err) {
    let error = err as BusinessError;
    console.error(`switchInputMethod catch error: ${error.code} ${error.message}`);
  }
}
```

#### Switching Between Input Methods and Subtypes

In the input method application in use, call [switchCurrentInputMethodAndSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod#inputmethodswitchcurrentinputmethodandsubtype9) with the target [InputMethodProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod#inputmethodproperty8) and [InputMethodSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod-subtype#inputmethodsubtype) to switch to the specified subtype of another input method.

```
async switchInputMethodAndSubtype(targetProperty: inputMethod.InputMethodProperty, subtype: InputMethodSubtype) {
  try {
    let isSuccess = await inputMethod.switchCurrentInputMethodAndSubtype(targetProperty, subtype); // Switch to the specified subtype of the target input method.
    if (isSuccess) {
      this.currentInputMethodName = inputMethod.getCurrentInputMethod().name; // Update the current input method.
      this.currentInputMethodSubtype = inputMethod.getCurrentInputMethodSubtype().id; // Update the current subtype.
    }
  } catch (err) {
    let error: BusinessError = err as BusinessError;
    console.error(`Failed to switchInputMethodAndSubtype, code: ${error.code}, message: ${error.message}`);
  }
}
```

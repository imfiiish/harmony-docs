---
title: "How do I ensure API compatibility on devices with different system versions?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faq-basics-service-kit-18
fileName: faq-basics-service-kit-18
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Basic Functions > Basic Services"
updated: "2026-11-13 02:32:09"
---
# How do I ensure API compatibility on devices with different system versions?

**Question**

For example, if an application uses the API of version 6.0.0(20) for a feature, how do I implement compatibility protection on devices of an earlier version (for example, 5.0.0(17))?

**Solution**

- API compatibility protection based on the ArkTS language
  Use the **distributionOSApiVersion** property of the [@ohos.deviceInfo (Device Information)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-device-info) module to obtain the SDK version of the current device and compare it with the target version.
  For example, the following sample code uses the [HdsActionBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsactionbar) component supported since 6.0.0(20). In 6.0.0(20) and later versions, the **HdsActionBar** component is used to implement the operation bar component. In versions earlier than 6.0.0(20), the **Row** and **Button** components are used together to implement the operation bar component.
  ```
  NavDestination() {
    Column() {
      // Regarding the proprietary interfaces of HarmonyOS, specifically the interfaces marked as since M.F.S(N).
      // Compatibility judgment, the value corresponding to version 6.0.0(20) is 60000,
      // which is derived from the new interface's since field 6*10000 + 0*100 + 0.
      if (deviceInfo.distributionOSApiVersion >= 60000) {
        // Component that calls the API of version 6.0.0(20)
        HdsActionBar({
          startButtons: [new ActionBarButton({
            baseIcon: $r('sys.symbol.stopwatch_fill')
          })],
          endButtons: [new ActionBarButton({
            baseIcon: $r('sys.symbol.mic_fill')
          })],
          // ...
        })
      } else {
        // Downgrading plan
        Row({ space: 25 }) {
          // ...
        }
        // ...
      }
    }
    // ...
  }
  .title($r('app.string.action_bar_scene'))
  .backgroundColor($r('app.color.common_backgroundColor'))
  ```
- API compatibility protection based on the C++ language
  Use the [OH_GetDistributionOSApiVersion()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-deviceinfo-h#oh_getdistributionosapiversion) method to obtain the SDK version of the current device and compare it with the target version.
  The following uses the **Button** component on the native side as an example. In 5.1.1(19) or later versions, use **ARKUI_BUTTON_ROUNDED_RECTANGLE** of the [ArkUI_ButtonType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-button-h#arkui_buttontype) enumeration to set the rounded corner effect of the button. In versions earlier than 5.1.1(19), use **ARKUI_BUTTON_TYPE_CAPSULE** to set the rounded corner effect of the button.
  ```
  std::shared_ptr<ArkUIBaseNode> CreateButtonExample()
  {
      auto textNode = std::make_shared<ArkUIButtonNode>();
      textNode->SetTextContent(std::string("Hello World"));
      // ...
      // Regarding the proprietary interfaces of HarmonyOS, specifically the interfaces marked as since M.F.S(N).
      // Compatibility judgment, the value corresponding to version 5.1.1(19) is 50101,
      // which is derived from the new interface's since field 5*10000 + 1*100 + 1.
      if (OH_GetDistributionOSApiVersion() >= MIN_API_VERSION_5_1_1) {
          textNode->SetButtonType(ARKUI_BUTTON_ROUNDED_RECTANGLE);
      } else {
          textNode->SetButtonType(ARKUI_BUTTON_TYPE_CAPSULE);
      }
      return textNode;
  }
  ```
  ```
  void ArkUIButtonNode::SetButtonType(int32_t buttonType)
  {
      assert(handle_);
      ArkUI_NumberValue value[] = {{.i32 = buttonType}};
      ArkUI_AttributeItem item = {value, 1};
      nativeModule_->setAttribute(handle_, NODE_BUTTON_TYPE, &item);
  }
  ```

**Reference**

[Implementing Multi-API Version Compatibility](https://gitcode.com/harmonyos_samples/APILevelAdapt)

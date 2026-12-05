---
title: "What Can I Do If an Error Similar to 'UIContent is nullptr' Occurs After Second-Level Game Launch, Causing Sign-in and Other Exceptions?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-7
fileName: graphics-accelerate-launch-faq-7
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:22"
---
# What Can I Do If an Error Similar to "UIContent is nullptr" Occurs After Second-Level Game Launch, Causing Sign-in and Other Exceptions?

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/VTGkV9y5Tf6b3_iYPDgZlw/en-us_image_0000002828550139.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A09FC19C7EC8D480DA0F234F4AA02518DE89A795B15A286E7C1FC49FF5A751F7)

This error usually occurs because the game does not re-obtain and update the [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) after being started in seconds. As a result, the subsequent logic still uses the old context object. When the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability) is re-created, if related modules or third-party SDKs continue to use the old UIAbilityContext, API calling exceptions, asset access failures, or SDK function exceptions may occur.

Key check points:

1. Check whether the **UIAbilityContext** value is updated after the game enters the **onCreate** lifecycle method upon startup.
  Take [Sample Project](https://gitcode.com/HarmonyOS_Codelabs/graphics-accelerate-kit-launch-acceleration-codelab-arkts/blob/master/entry/src/main/ets/ability/TuanjiePlayerAbilityBase.ets) as an example. The value of **AbilityContext** must be assigned outside the **isFirstLaunchFlag** judgment to ensure that the UIAbilityContext of the current UIAbility can be updated each time the UIAbility is started (including second-level startup).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/U4aFbXQCQH20ytHMT7trtA/en-us_image_0000002828670065.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CAF81CC579D03277B9539FE8B2013C720D6070C5AD6F675BB87F365AE43D85E)
2. Check whether the context is updated each time the third-party SDK that depends on UIAbilityContext is started.
  If the third-party SDK depends on UIAbilityContext during initialization or calling, the latest UIAbilityContext needs to be passed to the SDK when the UIAbility is re-created to avoid using the old context instance.

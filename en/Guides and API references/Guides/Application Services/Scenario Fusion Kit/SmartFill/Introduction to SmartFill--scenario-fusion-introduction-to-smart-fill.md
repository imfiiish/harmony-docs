---
title: "Introduction to SmartFill"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-introduction-to-smart-fill
fileName: scenario-fusion-introduction-to-smart-fill
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill"
updated: "2026-12-02 11:48:36"
---
# Introduction to SmartFill

SmartFill offers scenario-specific input suggestions to realize one-tap filling of complex forms for users. It helps you with system development for your app or atomic service to unleash peak input efficiency within the HarmonyOS ecosystem. This function can be started using just a single line of code after you integrate ArkUI input components (including [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) and [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea)).

#### Constraints

SmartFill supports phones, tablets, and (since 5.1.0(18)) PCs/2-in-1 devices.

#### Requesting to Integrate SmartFill

#### Precautions About Using SmartFill

- SmartFill is available only to [enterprise developers who have passed identity verification](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489).
- Fields that SmartFill supports meet your service requirements. For details about the supported fields, please refer to [ContentType Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-intelligentfilling-appendix).
- Since HarmonyOS 7.0.0.109, the intelligent recognition mode has been introduced, so SmartFill is now compatible with both **ContentType** and intelligent recognition modes. The intelligent recognition mode is available only for apps that have integrated SmartFill. This mode intelligently identifies the types of fields on a form, allowing you to complete integration without the need to adapt to **ContentType**, thereby providing a seamless SmartFill experience.

#### Integrating SmartFill

To integrate SmartFill, you need to send an application and wait for approval. The application process is as follows:

1. Create an app ID for your HarmonyOS app or atomic service by referring to [Creating a HarmonyOS App or Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createharmonyapp-0000001945392297).
2. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
3. Select your app, find **SmartFill** on the **Manage open capabilities** tab page, and click the apply button on the right.
4. In the **New request** dialog box, enter your application reason, upload the required attachment, and submit.
  - Request reason: Describe your scenario for using SmartFill. (For example: App XXX is XXX (app introduction) and needs SmartFill to support XXX fields in the scenario XXX to improve the form filling efficiency for users.) For details about the supported fields, please refer to ContentType Scenarios.
  - Attachment: Upload screenshots or videos that demonstrate how your app uses SmartFill.
  Apply only for necessary fields to be supported by SmartFill based on your service needs and use them properly. If your app uses SmartFill improperly, we will withdraw the service authorization.
5. Go to the interaction center and check your request.
6. Go back to the **Manage open capabilities** tab page. The switch of SmartFill is dimmed, and the apply button text changes, indicating that the capability is being requested.
7. Wait for approval. Once your application is approved, you will receive a notification at the interaction center. Then your app has integrated SmartFill successfully.
  The capability will take effect in about 30 minutes after approval.

#### Prerequisites

- SmartFill has been enabled on the target device. To enable the function, a user can go to Settings > Privacy and security > SmartFill on their device. On the page, the user can check the Statement About SmartFill and Privacy and Permissions Notice.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/BDQ3EU9sR8KAJkNexK5k6g/en-us_image_0000002800270556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEA665EC27F4A34301EBA30DB0D38FDD1DF4ACB3917043F8750E4A73C9557E16)

- The SmartFill function can be triggered in scenarios specified in the [ContentType](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-intelligentfilling-appendix) attribute of the input component for your app or atomic service.
- The device is connected to the Internet.

#### Intelligent Form Filling

#### Suggestions for Form Filling

In the form, when a user taps any input component with the **ContentType** attribute set, input suggestions will be displayed below. For details about the data sources, please refer to [Data Sources and Logic of Suggestions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-intelligentfilling-explain).

- When a user taps an input component whose ContentType is PERSON_FULL_NAME, or one of the input components whose ContentType is PERSON_LAST_NAME and PERSON_FIRST_NAME in a form, data of other ContentType settings in the form is also suggested. This is called the multi-box input scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/yS29wg6SR--P5BI8z9x76Q/en-us_image_0000002800110622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CAD5895210928C28D52A4E89208706F239000AE9753CF00C2FFEB40C56D9DFB)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/qCzo5_fvQjCjAtIrqeCMGw/en-us_image_0000002828550515.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD14E502FC60616CE79B9D748F229090F86D715E736A50E8EB8A2A795873F7F8)

- When a user taps an input component whose ContentType is not PERSON_FULL_NAME, PERSON_LAST_NAME, or PERSON_FIRST_NAME, the data of only the specified scenario setting is suggested. For example, if a user taps the input component whose ContentType is NICKNAME, only nickname data is suggested. This is called the single-box input scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/SJ0MMo6BTmKhrPZd6Kbinw/en-us_image_0000002828670447.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=38372F592855B5FA76517E4CCAFAC494BCD0426FA4C737D35E66B5878E36B07E)

- In the scenario where a form contains an input component whose ContentType is PERSON_FULL_NAME or contains two input components whose ContentType is PERSON_LAST_NAME and PERSON_FIRST_NAME respectively, and the corresponding information has been filled, if a user taps another input component with ContentType set to another value, input suggestions associated with the filled name information are displayed. For example, if the name Zhang San is filled, when a user taps the input component used for mobile number input, information associated with Sam Smith will be obtained from the data source for suggestions.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/e6mgJHikQD-J2Z0JYiffnQ/en-us_image_0000002800270558.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=9027E90C58548C1945A56C911017A7339D3C79387A08E7A8718A411DB8ACF79B)

- If a form contains an input component with a ContentType of PERSON_FULL_NAME (full name), PERSON_LAST_NAME (last name), or PERSON_FIRST_NAME (first name), as well as an address input component, when the user taps an input component for a name- or address-related ContentType, the system checks whether the recommended data includes data from the HUAWEI ID data source. If the number of recommendations from the HUAWEI ID data source is less than the total number of HUAWEI ID shipping addresses, the user can tap Other addresses to open the page for selecting another shipping address.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/CPZKw2FbQRG2zwo3mMnSJA/en-us_image_0000002800110624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C713B178FE2851BB6DE5E201AC0E822A15F6F60451EF95FDDCB08726523042A)

#### Nickname Suggestion

If a form requires nickname input, related suggestions can be obtained from Account Kit.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/pAMoaUNoThOZyt2rc3cQ9w/en-us_image_0000002828670447.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=48B62A82FBAD93C40D73EE93F075A6B40D0FB0DE71C01ADD0D18EBCFA3824599)

#### Calendar Event Suggestion

If a form contains a text input component with **ContentType** set to **FORMAT_ADDRESS** (detailed address), data will be obtained from events information generated in recent 2 hours for suggestions.

Currently, only Chinese addresses are supported for suggestions based on calendar events data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/XtKtGjzLQrS_i6snUy8hbQ/en-us_image_0000002828550517.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACD688147F2FB78CE4E428E9F5066F3A992F0863B2959C7EDCFE0110434578AC)

#### Contact Information Suggestion

When a user taps an input component whose **ContentType** is **PHONE_NUMBER**, if the form contains an input component whose **ContentType** is **PERSON_FULL_NAME** or contains two input components whose **ContentType** is **PERSON_LAST_NAME** and **PERSON_FIRST_NAME** respectively that have been filled, contacts information will be recommended based on the input name information.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/7djsK4fxTySqfGLi3FqJqQ/en-us_image_0000002828670449.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C01CD490E3CBFD49ACAFD22C9EBA7F6B7BADACDF52657EE081C2D70390B44A7)

#### License Plate Information Suggestion

SmartFill supports license plate number filling suggestions since version 5.1.0(18).

When the license plate number needs to be entered in the form, the license plate information can be obtained from the historical form input and HUAWEI ID data source.

Starting from API version 26.0.0, the HUAWEI ID data source is supported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/_AvpT-zjTx6dAmlnZRlQAA/en-us_image_0000002800270560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F826EA8C3E50E851498B80CBC0AB0CEF10450C9DB755B8CD7D66905C0BBCC3C)

#### Passport Information Suggestion

SmartFill supports passport information filling suggestions since version 5.1.0(18).

In the scenario where a form contains an input component whose **ContentType** is **COUNTRY_ADDRESS** (nationality), **PASSPORT_NUMBER** (passport number), **VALIDITY** (expiration date), or **ISSUE_AT** (issuance place), if a component requires name input is tapped, passport information can be obtained from recent forms to offer suggestions.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/kuk7Xk3EQfuMOz32vZSZJg/en-us_image_0000002800110626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=522251F61B1EFCD04D2657F97272FE875E7A35EA980A9A291B666D5277EDC22E)

#### Invoice Title Suggestion

SmartFill supports invoice title information filling suggestions since version 5.1.0(18).

In the scenario where a form contains an input component whose **ContentType** is **ORGANIZATION** (organization name) and also an input component whose **ContentType** is **TAX_ID**, suggestions can be made. If the former component (**ORGANIZATION**) is tapped, suggestions can be made either based on the data obtained from Account Kit or based on the user input. Then suggestions for the component with **ContentType** set to **TAX_ID** will be provided based on the organization name input. If only one of the components exists, suggestions will not be available.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/PoLDUQq8Qi2Nmlf1kzWwSg/en-us_image_0000002828550519.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=35AAB9AEB1D98727990E55A623F7C7494958D92CA14FB92DF4D8369E82E1EEA4)

#### Displaying Filling Suggestions by Launching SmartFill from the Navigation Bar in Intelligent Recognition Mode

Starting from HarmonyOS 7.0.0.109, filling suggestions can be provided by launching SmartFill from the navigation bar in intelligent recognition mode.

- This feature is available only to apps that have integrated SmartFill. For details about the integration, see [Integrating SmartFill](#integrating-smartfill).
- To use the intelligent recognition mode, go to **Settings** > **Privacy & security** > **SmartFill** on the device and enable **Smart form recognition**. Then, go to **Settings** > **Celia** > **Celia Suggestions** > **Navigation bar** and enable **Scenario awareness**.

When no **ContentType** is configured for a form input component, the system can intelligently identify the types of form fields on the screen and recommend data to populate them. When a user enters a form screen, if matching autofill data is available, the navigation bar displays the SmartFill option. After the user taps the option, a semi-modal window with recommended data is displayed. The user can select a data item to complete the form.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/QRY7-yFLRWynQ8CVfg2l6A/en-us_image_0000002828670451.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=36BA1C628303DCAAEE5543138E4FB0414749DD77CC21BE42FDFE51B0883CC518)

When a form screen is opened, if the form contains a **name** field (only Chinese names supported) or separate **family-name and given-name** fields (only pinyin names supported) that are already populated, the system checks for matching data. If matching autofill data is available, the SmartFill option will be displayed in the navigation bar. Tap the option to open the recommended data in a semi-modal window, and select an entry to fill in the form.

To use Celia Memory as a data source for filling, go to **Settings** > **Privacy & security** > **SmartFill** > **Celia Memory** on the device and enable **Use information from Celia Memory**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/_0qRKbhZRwed65FpSqjDzg/en-us_image_0000002800270562.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D24B90A8215D04C8B10D1CA91E167C85EC5CD72B89472C8B345AA644FF252E0)

When on a form screen, users can long-press the navigation bar to trigger SmartFill. If matching autofill data is available, the SmartFill option will be displayed in the navigation bar. Tap the option to open the recommended data in a semi-modal window, and select an entry to fill in the form.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/JCXbwTC6Q0inc3V-gH_85g/en-us_image_0000002800110628.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7A85BD3D223B0CCA6AA7A8661BCF5F9CD3DCDCD54C0200FE23AC48F0DCE8EFA)

#### Recent Forms

Previously filled form information can be saved in your app or atomic service for later filling suggestions.

#### Saving Recent Forms

When a user fills a form, input components with the **ContentType** attribute set will trigger recent form saving, asking the user whether to save the input. If the user confirms, they will be then asked whether to enable SmartFill, so that forms can be filled in with a single tap later.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/0wLieSv2TCOnCFnyWemq2Q/en-us_image_0000002828550521.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE55347F4E28A8AC2CA030B4A0C035468DF173D4A59F73AF45D90684E06DB7D2)

- When a user switches or exits a form screen for which SmartFill is enabled, the [requestAutoSave](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-autofillmanager#autofillmanagerrequestautosave) API is called to show the saving page, asking the user whether to save the input in a pop-up. You can also actively call this API to save recent forms.
- When an app controls the display of the form filling scenario in conditional rendering mode, the [requestAutoSave](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-autofillmanager#autofillmanagerrequestautosave) API needs to be called to trigger the saving of historical form input.
- After the user taps the button to confirm saving of recent forms on the displayed page, if the SmartFill function has not been enabled, the user will be further prompted to enable this function. Only by enabling the function will recent forms be saved.
- If the user ignores saving of recent forms, the same app will not ask the user again within 24 hours. If saving of recent forms is ignored for five times on the same device, the user will be prompted to choose whether they don't want to be asked again.

#### Updating Recent Forms

In the scenario where a form contains an input component whose **ContentType** is **PERSON_FULL_NAME** as well as another input component with the **ContentType** attribute set, if a user enters a name that already exists but other input information is different from recent form information saved for the name, the user will be asked whether to update the saved input or save the current input as a new record.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/sFofY4YqScmIClWVEk-frg/en-us_image_0000002828670453.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB0D2A9256D3347B60961933D0DB093FA07CFD34B7DD8FA6875AA199F83A323B)

#### Adding or Modifying Recent Forms Manually

A user can manage recent forms under **Smart fill** or **Personal info**. They can either add new records or modify or delete existing records. If a lock screen password is set for the device, the user needs to enter the password to check recent forms.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/yZ5zhyP3QjyPhEqyUuZFbA/en-us_image_0000002800270564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F60F6CE7C3896CA4DFB260C9F4DDE724CCA244ED839F6AEB4866CF68C3AC278)

#### Data Synchronization with Cloud Space Service

Data is synchronized across multiple devices under the same HUAWEI ID through the cloud space service.

#### Data Synchronization Across Multiple Devices with Cloud Space Service

After a user signs in to their HUAWEI ID, SmartFill is enabled under **Cloud**, and recent form data can be synchronized between multiple devices.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/jWKNc5MOS3Kbv5BJxrwl8w/en-us_image_0000002800110630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A7D6150672403BEB31E26D04F81A4321BB386362D544D0E73445CF09F641B2F)

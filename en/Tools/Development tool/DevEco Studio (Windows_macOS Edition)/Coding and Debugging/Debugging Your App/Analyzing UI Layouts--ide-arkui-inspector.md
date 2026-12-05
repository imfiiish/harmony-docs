---
title: "Analyzing UI Layouts"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-inspector
fileName: ide-arkui-inspector
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App"
updated: "2026-12-03 06:51:08"
---
# Analyzing UI Layouts

You can use ArkUI Inspector to view how your app looks on a real device via DevEco Studio and interact with the app to detect and analyze UI problems.

You can use ArkUI Inspector to:

- View the UI display effect of an app on a device.
- Export and import app UI snapshots, and view the UI display effect without the device.
- View component attributes on the UI by selecting a UI component from the component tree.
- View component attributes in the component tree by clicking a component on the UI.
- Jump to the source code from a UI component.
- View the display areas of all components on the current page.
- View the state variables configured for the selected component as well as affected components.
- View window interaction events, including touchscreen, mouse, key, scroll wheel, and window focus change events.
- Expand the app in 3D by component, making it easy to view the nesting and occlusion relationships between components.

#### Scenarios

For apps with complex GUI, you can use ArkUI Inspector to:

- View the parent-child relationship of components in the component tree to check for redundant components.
- Analyze and locate UI display exceptions that occur when the app runs on a real device or the Emulator, especially UI errors and background logic errors that occur after complex UI operations.

#### Constraints

- ArkUI Inspector works only when a device is connected using a USB cable or via Wi-Fi.
- Only the projects developed using the stage model are supported.
- Only full-screen apps are supported.
- Apps signed with a release certificate on AppGallery are not supported.

#### Procedure

1. Choose **View** > **Tool Windows** > **ArkUI Inspector** from the menu bar or **ArkUI Inspector** in the lower part of the DevEco Studio UI to open ArkUI Inspector.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/W2HxE9TmQeisgK-kmQceqw/en-us_image_0000002821822491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD913DF115546B81FC3BDA286119092675109E100460EC0CEE6FCBB800C687E7)
2. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/At4usYaSTxi5OCSAHYLHKg/en-us_image_0000002821822525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F5015F0EC1528160E62A05E3CC9DE8EA416B152B89C7410BB8D0355B7CDD569) **Run** or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/0wVTmsu0SnG-Qt8SRMN15g/en-us_image_0000002793022600.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7AF1D5A18ACB119C15F9A20C5F1B1DDBC2B77597EDE56D3DEA91C9FABC9B81C) **Debug** to push the app package to the connected device. In the device app list, select the UI process that is currently displayed in the foreground.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/1vhwgd_ASQSqUkf674qgUQ/en-us_image_0000002821822477.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C789C431CBFA94F106DA7E6AE34B26467042BAD1C9E6F0277D51EC815AEF0B04)
3. The left pane of ArkUI Inspector displays the component tree structure, the middle pane displays the UI of the current device, and the right pane displays the attributes of the selected component. You can select a component from the component tree on the left pane or click the component on the UI in the middle pane. When the UI on the device changes, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/uRVk2FeBTGSRfTaTe5fTdA/en-us_image_0000002792862626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E359016BA4250A9A0065A6F264AA1B11E2E24DE9B01D6B6335D03F6D66C8F988) in the upper right corner of the middle pane to refresh the UI effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/zFS6vo_7Qo6Ciphjbi08Tw/en-us_image_0000002821742501.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=80A29A72DC0645CD57AC0230BD24DB4AC2B75938FABEBC9D49EDE51C6E5ADFA5)
4. In the device box, click **Stop inspector** to disconnect from the device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/LmYt2BjERD-Ym_znBz6QWA/en-us_image_0000002821742513.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=0215DAFD46906A19ADE39B27EC7D9E8E491AFF5157ECD725532A0491E74939A7)

#### Displaying Component Information

- Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/ewGAfOZuRgGe9ZSnpWQrPQ/en-us_image_0000002793022562.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=37A1AB09B7673A9FF8B88F35FBC5FCC4EDCD9E13512CC1D73766FBCD5715660D) and select Show Tree Statistics to display the component information in the component tree.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/_x8QiZ8ISWCAAJoiba_vVw/en-us_image_0000002821822521.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BF39BB6789FF4B926460FE815510D1B22A20E47ACC9D185276638E74CCD4956)
- Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/9X1XUg51SSKyBUY6HuoOxA/en-us_image_0000002821822517.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D242BB5E9787BAD4798AFEB6C8845AF26234C8BF4B73438C1427D8B953B775A0) and select Show Hidden Components to display hidden components.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/knIjMAwgQn2Lk6wpDD2qpQ/en-us_image_0000002821822481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E7AFE412DAB432FDA402B40BB90627B7D5950F569A8485D77C30A0D0ACE7283)
- Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/LtcJ7ie3RWKYfCWZc9Ob_Q/en-us_image_0000002792862566.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CE7870A6A60490B041CA1B4B60B297F651AA70AE798F1C4569FB8C3DA4E0236) and select Show Custom Components to filter custom components.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/u-sToDQtRmGF9b_T9-lj2w/en-us_image_0000002793022560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=24E881D12FDA1ADC0E67FA74DD9D0FEB860586DE19F4B201A72918FF7BE6A3DA)
- Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/qnFemUneRP-rGJZryVk1Wg/en-us_image_0000002821742525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=65C0B7FC15086DECA7FE78046A173DC2D357CF6229B31C64CD08AD4E9CC26AE3) and select Show System Components to filter system components.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/cNfOTE92Ri2P_o0juVJf1g/en-us_image_0000002821822497.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E53554630CB3E5B93583AB7DA9743E584632EF18F1EE910682EFF9EAC153D14)

#### Importing/Exporting UI Snapshots

UI snapshots enable you to view the UI display effects without the device.

- To import a local UI snapshot, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/lg37B1A3Sfiuhk03xwOaRw/en-us_image_0000002793022534.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=392F0C0C64A5FB7D2164E596A38EF722D7E707BFDB4905F38764BBCCFA67540D) in the middle pane. The imported snapshot is opened in DevEco Studio.
- To export an app UI snapshot, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/dLsgbEjoR4mgXICdYl8DGA/en-us_image_0000002792862630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D66CB6B1B255ECD0EA8A9E1C93BDD116BCFED7C85FCB21E0278977BE950AB27D) in the middle pane. The exported snapshot is opened in DevEco Studio by default.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/fJt1F22fQxOvgLjyeCKZFA/en-us_image_0000002793022594.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F4C752F4F6A0853FBAB2252CECBBD96F61A8F06EE96FB27FE8CF49E47C2D609)

#### Navigating to Source Code from UI Components

1. Choose Run > Edit Configurations, select Enable DebugLine, and click OK to enable source code navigation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/BcnT9rPxQOC2Lj57W3E1BA/en-us_image_0000002821822531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=90E51FF10DA4C9A1F1DB5FBC4186392B18A92379D0BA212CD453596ED8093E46)
2. In ArkUI Inspector, select a UI component and click the redirect button in the right pane to go to the source code of the UI component.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/kSatL-r9Qpa8PMJ62MPE2A/en-us_image_0000002792862606.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=304C4AC1BDF7E53FECC2D553CCB76C9E0114141EC0ED249EE124812BC4AA9FB0)

#### Displaying Layout Bounds

In the UI display settings, select **Show Component Border** to display the layout bounds for all components on the current canvas.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/yr_2ghx9Qki-1yRU0_j86A/en-us_image_0000002821742507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECB7FE06EA4EB98949A85FF061373749AB07015BCEF37A5551A45ECA5CFA394D)

#### Viewing State Variables of UI Components

Click a custom component to view its state variables, as well as the next layer of components that are influenced by these state variables.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/PijjSUS1QKOmgUCtePkY1g/en-us_image_0000002792862590.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FA33EF8A6DA90112FC0BEBB964CAC5D8CC75FA7695666112C701A1D7207F1AA)

#### Viewing Window Interaction Events

Since DevEco Studio 6.1.0 Beta1, you can view [window interaction events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-capability-overview), including touchscreen, mouse, key, scroll wheel, and window focus change events. This helps you locate issues such as focus loss, focus gain, and redrawing.

Click the **WindowEvents** tab and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/H58uIfWgQCiUoBZ7WLU-ZA/en-us_image_0000002793022550.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=40D8D1923562710BA8D67CE3A7452FC96CE1BC0152285FED3B204F989B6034B5) to start reporting events, including the event timestamp, window ID, event type, coordinates, and more. Events can be filtered by event type. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/Bw6L3gYcReyxS10JF8APCA/en-us_image_0000002821742521.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1CCE974991EE0A61666CC4AD4628CCC1C736B2B23525823312F5B5CBDCF57FC) to stop reporting events.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/GzV_MhfhT_enqGpE9H-0oQ/en-us_image_0000002821742511.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC7D2CADC1CEC948DF922893C42C0172E4C4771C35CAE387C3037A0C3777D752)

#### Expanding Applications in 3D

ArkUI Inspector supports 3D expansion of applications at the component granularity, which means the UI can expand along the Z-axis, making it easy to view the nesting and occlusion relationships between components.

This feature is available since DevEco Studio 6.0.0 Beta1. To use it, the device system version must be upgraded to API 20.

#### Scenarios

- Clicking a layer allows accurate selection and viewing of occluded components, which can be used to locate issues such as whether a component is occluded.
- The 3D view visualizes all components from the component tree that are involved in rendering. This allows you to identify which components require rendering, such as extensive lists or off-screen elements, and optimize your app's rendering performance accordingly.
- For scenarios with complex pages and many small components, where component selection is difficult in the component tree or 2D view, the increased distance between layers in the 3D view can effectively highlight small components, making them easier to select.

#### Accessing the 3D View

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/2OPFOyAJSIW4U0lTs_LXag/en-us_image_0000002792862612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BC92B6107964E5C19BC7BFBC3C06F906E83FC4F88E20DBF3F180526F42590E1) **3D View** to access the 3D view. The first access to the 3D view triggers 3D data loading. Wait for the data loading to complete.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/k2ZfdsYcQU6-QN2vUNtstQ/en-us_image_0000002793022546.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=38FB4D5F2797793AA4DFE3986A504D352E79B827C60877BCF89955F249F04EA3)

#### Basic Operations

- Rotating the view: Hold down the left mouse button and move.
- Panning the view: Hold down the right mouse button and move.
- Zooming in/out on the view: Scroll the mouse wheel.

#### Hiding Front Layers

After selected, the layer will display a blue border. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/9Bp6s87FRkuTC4Qu1898Mg/en-us_image_0000002793022538.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D5B734B0BC3F28ED0DA029717817DB08CD61F2AFC0510EF091DD2C8E9C4AD0E) **Hide Views in Front** to hide all layers in front of the currently selected layer (facing the user), avoiding interference from unnecessary layers.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/Dl7JkwXTREW2LQpxsRWAoA/en-us_image_0000002792862598.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=63E9FF5EF8AF32BCE9E5D323221688D676F8C580F5CF119EE8390783B67B62DE)

#### Hiding Rear Layers

The operation is similar to that of hiding front layers. After selecting a layer, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/Mi2T617sTh6UgNs52V12FA/en-us_image_0000002792862614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0977FBD1D392972499AC08F7305A577E3995FAC34ECA85FB28724A1E65EA83E) **Hide Views Behind** to hide all layers behind the currently selected layer.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/7pBNjKMcSqGRYhDN3CSFnw/en-us_image_0000002821822499.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED398ED1FB8384E304A0E2458D160CD27B86E73A629CDD02CF26EF427570114A)

#### Restoring Hidden Layers

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/nbTO14D5Q6mrH-9d5xMjKw/en-us_image_0000002821742543.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=37540010DBB3D050FB439A2DDDE912B082314A36A8D1C76BB0DBEF0CA77553F4) **Restore Hidden Views** to restore all hidden front and rear layers.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/GX3dsJ6yQAObTp2VrA8Nrg/en-us_image_0000002821822485.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE78B0B11F52D894930BCD053D6476F0FA4180108D532A4A185259BE3CA403FE)

#### Switching the Layer Arrangement Order

There are two layer arrangement orders: ID order and layer order.

- ID order: The default order, which follows the rendering sequence and actual display order of components. The occlusion relationships between layers are consistent with those in the actual application, with each layer displayed on a separate Z-axis plane. However, a large number of layers may result in an excessively long Z-axis, making operations inconvenient.
- Layer order: Components at the same layer in the component tree are displayed on the same Z-axis plane in the 3D view, which can effectively reduce the Z-axis length in the 3D view.

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/vreSns1vT7yFezD5Dzjp6w/en-us_image_0000002821742539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E60BC994B8ABD1E124BF0CABFBFDF24CE6BF52FF5E9FCDCDDE1770CACCF88A4) **Switch to Layer Order**/**Switch to Id Order** to implement switching between two orders.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/mLr9HY63SqW5_vMKBvc5pw/en-us_image_0000002792862584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8645748D985260C6682EADCD92038F5AB0A6ED7BDC671660B25EC07851F492A8)

#### Adjusting the Layer Spacing

Hover the mouse over ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/VrhPzKe_SC2ENDdH4j_b7A/en-us_image_0000002793022576.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4244BB86C8A1F1BE22D841F851CF1D3EEABF41D7C98A8BA712742819D8803BE) **Adjust the Gap of Layers** to display a slider and drag the slider to adjust the distance between layers, with a range of 0 px to 100 px.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/lCqDfXdUTDKi7S-PQTwKwg/en-us_image_0000002793022544.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C435F6C05CF179E2DCFBD3D82D8B969BB9F1697F4BE9EAE2927C94B7F8F7B2C5)

#### Showing/Hiding Layer Borders

DevEco Studio adds borders to layers by default. These borders are not part of the application and are used to facilitate viewing of transparent layers. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/pM43nxshQhW1VeiDZtNKfA/en-us_image_0000002792862628.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=314271D6E8DFD909F5B8529193CB15C2E203D1C511F0CB0C97980C7F728746E9) **Hide Border** or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/mWeu2we7R7eb-x96CumYvQ/en-us_image_0000002821822509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=583EFF226AE4043F221FDA9FD9A7FB14604E2C49036F1747E014627CA3BD3462) **Show Border** to hide or show layer borders.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/f0hGtBTxTBGO8NSb0h5Xvw/en-us_image_0000002793022582.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F4E6798CC7982AE7F7206C7B0EEA812EEFD65DE267EADA8B5DF1C0C89FC230A)

#### Zooming In or Out on the View

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/A0s2kS_FRrKOMWxkhbZmqg/en-us_image_0000002821742531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCD9169DF251906505C7C352EF4784554A0207CCC67D36F1B7BCD5C218490BEA) **Zoom In** or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/chPdIYzvTdeisaD_-6rObA/en-us_image_0000002821822501.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=57F326CE492D872F9210D2E2C44E6B74E0276884CBE799F9FA3FB52DB40C0CE6) **Zoom Out** to zoom in or out on the 3D view.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/44N4xrptTTWJBuk_6NrOpg/en-us_image_0000002821742537.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC8BE94CC3814A9BCE254136FBA41A99A0F367D3E9DD66055F887D614C6E8722)

#### Fitting to Window

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/6xb0WAHLRyGy9eVR5l_mQQ/en-us_image_0000002821742493.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEDCF8B9BBA9040A3860694698AB62A31A9D30EE520646710DA78B3D3A5E19C6) **Zoom to Fit Screen** to automatically adjust the scaling ratio of the 3D layer based on the window size and move the 3D view to the center of the area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/_wzAl0bgScSNQTVJw0ZANg/en-us_image_0000002792862618.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=14BD1EBD36529C49CC557A09D054AE842F6E08EF05C22E1EFABDD34C28CC7F62)

#### Switching Between the Front and Side Views

By default, DevEco Studio displays the side view. After complex rotation, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/tWvwm4meTjOA8_popuKevQ/en-us_image_0000002792862622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA21B7A44429CA013F5AC95954F86D9FE31792D714025F0484FA50CC11DA604A) **Switch to Front View** or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/gmRx1bCiQ4S7A286dpgNKQ/en-us_image_0000002793022598.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EDB9B539C22616E949F3BA4B7B51939A1C34D7ACBF75ECA2DA6890031AC143D) **Switch to Side View** to automatically adjust the 3D view to the preset front or side view.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/hbKa6SraT5C94cDABrwM-A/en-us_image_0000002821822483.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC067916D21C33F54A1042569E3C0A8CA4D6DFAACE1DA52F9ECE850B4D17B9BE)

#### Returning to the 2D View

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/0Vk9XylrQ5aaaIPDFXQCgQ/en-us_image_0000002793022556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=75E0F4824FF9356FE94082DB797B48B8388652928663DB2AE771A0331A5AA6D2) **2D View** to switch to the 2D view.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/7296fy1lTwe-sDBFNQfHkQ/en-us_image_0000002821742527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB30B78CE079B901DC563A406CFADD24DB7E609F1E3AFFF387AE29A6EB31ED23)

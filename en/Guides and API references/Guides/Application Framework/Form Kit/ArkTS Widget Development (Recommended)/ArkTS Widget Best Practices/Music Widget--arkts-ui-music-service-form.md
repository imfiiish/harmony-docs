---
title: "Music Widget"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-music-service-form
fileName: arkts-ui-music-service-form
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Best Practices"
updated: "2026-12-02 11:50:19"
---
# Music Widget

#### Overview

A service widget (or "widget"), as a carrier for information display and interaction, presents key information and core functionalities extracted from apps or atomic services. Users can access services directly by interacting with service widgets on the home screen for better experience.

A music widget is a typical use scenario. It displays important information and core functionalities about a music app, in types of widgets such as playback control, recommendation, heartbeat lyrics, and scrolling lyrics. Users can quickly access the core features of the music app via the music widgets without opening the app.

**Figure 1** Music widget effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/We-eaGqNQk6Fa6ZSFqK9xg/en-us_image_0000002800269638.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=C63B88810913E5D59A1519167B8793A37AB7284A5751C4AD7078A71C2DCF0658)

This section uses the music widget as an example to introduce how to implement the preceding four types of widgets. Additionally, it covers widget design, function development, and FAQs. With this section, you can better understand the interaction between widgets and apps, and how widget data updates, so as to develop service widgets efficiently.

#### Scenario

#### Playback Control Widget

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/h0rjC04HRQue5Z9xW0vIEQ/en-us_image_0000002800109702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AE32032D47B802EF883DAE254CA631F62E0A7DCC1CDAAF91FBC9ED462B1493D)

Scenario definition:

- Experience: Users can directly control basic music playback on the widget without opening the app, enhancing experience.
- Feature: Users can directly perform playback controls, including playing/pausing a song, skipping previous or next, and adding a song to favorites.

#### Scrolling Lyrics Widget

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/hW8b2PeITAuGnc80P-6uMQ/en-us_image_0000002828549595.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CF9C4CCBFC9C4BAE83CEB46686B276820778E41F504A14612E2B941DBFEB650)

Scenario:

- Experience: Users can play music and simultaneously view time-synced lyrics, enhancing the overall experience.
- Feature: Users can perform operations on a scrolling lyrics widget, including playing/pausing a song, skipping previous or next, and viewing time-synced lyrics.

#### Recommendation Widget

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/yxnzYGHXSTiQZkggsTGrpw/en-us_image_0000002828669523.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=E12F3A746D4447DAFFCBD5CBFBADA73798D2AFDD0D791B99541082B8B6C71B97)

Scenario:

- Experience: Users can view the recommended playlist during music playback, and switch and add songs to favorites with a tap, facilitating music selection and enhancing personalized experience.
- Feature: The service widget can recommend related songs or playlists in real time based on users' preferences and the music being played. Users can tap My Favorites to go to the favorites list, and tap Hot Playlists to go to the playlist.

#### Heartbeat Lyrics Widget

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/FhdzQDD_SqaZuQfh9aIQng/en-us_image_0000002800269640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D5F6FCE9A167C2105BC84EE267FED84FB65DB6D581F160EDD879066B0D1253A)

Scenario:

- Experience: The widget provides highly personalized music experience with lyrics igniting users' emotional resonance based on technical innovations.
- Feature: Lyrics widgets are recommended based on users' music playback history and preferences.

#### Interactive Widget

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/2iBlTBfiTBmiG5Nde4M_2w/en-us_image_0000002800109704.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=615790BE9EDAD934CC041F7E14307CF7AD4D8BCA78A3D38156EFC35F2B6C7A3F)

Scenario:

- Experience: Users can tap a widget to view its overflow animation for an innovative and engaging experience.
- Feature: Users can enjoy interesting interactions with widgets.

#### Widget Design

In terms of design, service widgets must comply with the service content, limited operation space, necessary information and images, and lightweight interaction [experience principle](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-service-widget-0000002087671904#section111mcpsimp). The widget content design must comply with the [widget content design](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-service-widget-0000002087671904#section248mcpsimp) specifications. For example, the widget immersive experience design includes images and immersive widgets with rich colors, and the background color is extracted.

**Figure 2** Music widget immersive effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/JWDdEN-NQpO169bTKGkwHA/en-us_image_0000002828549597.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA812DBAEA7BD6006776DC65A0AD1E7214BF35C64A593EF9A56D56F0019C092D)

The following displays the effects of the playback control widget, recommendation widget, heartbeat lyrics widget, and scrolling lyrics widget.

**Table 1** Music widget design effect

| Widget Name | Widget Dimension | Function Overview | Widget Effect 1 | Widget Effect 2 | Home Screen Effect |
| --- | --- | --- | --- | --- | --- |
| Playback Control Widget | [2x2] [2x4] | 1. Enables users to control music playback by tapping **Previous** or **Next**. The music cover will change accordingly. 2. Enables users to favorite or unfavorite songs. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/bEGwv_FjSOy-D_lQNjFvDQ/en-us_image_0000002828669525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9F8F0CA46EC8D88F904768E20D83119EBFE7945475891315683E496837EE484) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/th5-JpIIRiOmp5ksg2lmbg/en-us_image_0000002800269642.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF241959BEFDEEDC30AE97110C86D3B3854EE2D248844FD2541A80618D37902C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/AMQ1h_0EQV6VvoLl-5n8qA/en-us_image_0000002800109706.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A117BA94C96CDD55EDF3ADA6A5ECF05062534402AC3A67F282A0190309CCC1B) |
| Recommendation | [1x2] [2x4] | 1. Enables users to tap **My Favorites** to go to the favorites list. 2. Enables users to tap **Hot Playlists** to navigate to the playlist. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/dCa9ZN3lTWi2hMTwjSpxWw/en-us_image_0000002828549599.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=620B72D0BA51050C961EADD63FA54B93A62C84E82BD4311464F2E03FFCD5E48E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/2r1iXLXWQgGz4rkjEB_xwQ/en-us_image_0000002828669527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=514CF959B4A5643D521208087C8328CB01E8CE6FC9D5E0D7FE9701331E74714D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/vsbRWCuuQCipuLK6bj9ZMg/en-us_image_0000002800269644.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=9083FD14D3C1B970FD456120D27B4C7BA3D65B5A308ADE3DB6477E0BAD0FF0B4) |
| Heartbeat Lyrics Widget | [2x4] [4x4] | 1. Displays heartbeat lyrics and song information. 2. Enables users to tap the widget to open the song playback page. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/QcqMvLqWQbaGIRclOvJZ7g/en-us_image_0000002800109708.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=C68539F3A3BEE4AD51EF6551B84E18FF7D02F09E3FB77389A84A749CE4BE5A86) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/zhJI0ZSjRze8lDhRtTWtMA/en-us_image_0000002828549601.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1114940A08C5CB62B51F52FCE178DE7E8C78ECA70FD08C89CB1679014A95EF9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/o35cFKtUSpyI5JYjWhCCEQ/en-us_image_0000002828669529.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EB804AD1E1E4485B70E0C15878284FE5F2884AE091CA5267A4CF38957512F25) |
| Scrolling Lyrics Widget | [2x4] | 1. Enables users to control music playback by tapping **Previous** or **Next**. The music cover will change accordingly. 2. Enables users to view time-synced lyrics. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/Mh_J8DFbR-GJsFnUnn94OA/en-us_image_0000002800269646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE11535B81BE7F2EA7EB3C42FF94AE3FA645702B65CEE3A4391949C9F02DBF48) | N/A | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/SxCogSi3QzieKTkP9-MSVQ/en-us_image_0000002800109710.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=471C469AF048677540487B871DABCDCB84FCB53AE58ADAE56CD1AF4B6D95E076) |

#### Solution

#### Overview

The music app functions as the [widget provider](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/formkit-overview#widget-architecture) and provides the content display, widget layout, and interaction logic for the music service widget. The home screen functions as the [widget host](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/formkit-overview#widget-architecture), that is, the sink main app of the widget, and controls the position and content of the widget displayed on the home screen. The widget framework manages the widget lifecycle, update mechanism, and widget page rendering. For details about the widget host, provider, and framework, see [ArkTS Implementation Principles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#how-to-implement).

**Figure 3** Running mechanism of the Music service widget

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/-5HLiABEQdyijmeOHKkZTw/en-us_image_0000002828549603.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=75EC419BB282C90FF3D13320EE25D607A0311B636DAC684B3E6E324021FE051B)

The Music app consists of two processes: [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) (main process) and [FormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability) (service widget process). The main process contains functional modules such as playback control, favorites, hot playlists, and lyrics processing. The widget process is the widget service logic module that provides lifecycle callbacks for widget creation, update, and destruction. The following figures show the effects.

**Figure 4** Process structure of the Music app

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/ossHLpJLRzu_ykFKIEE6Rg/en-us_image_0000002828669531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=883ED982DBEF071231C5D4E38F69221D00BBA9281CFAFB7C533B552512C7E07D)

You can perform operations such as persisting and updating widget data in the corresponding callback method based on the **FormExtensionAbility** lifecycle callback. The following table describes the callback timing and function implementation.

**Table 2** Widget lifecycle

| Lifecycle | Callback Timing |
| --- | --- |
| [onAddForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonaddform) | After a user long presses an app icon or a widget and touches **Service widget** to start a widget view |
| [onUpdateForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonupdateform) | Upon interval-based update, time-specific update, or update requested by the widget host |
| [onFormEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonformevent) | The callback is executed when the user triggers the message event in the postCardAction or FormLink component on the widget. |
| [onRemoveForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonremoveform) | After a user long presses the widget and selects **Remove** |

#### Interactive widget

Scenario-based interactive widgets are enhanced versions of common widgets. You should first develop a common widget. Then request and call relevant APIs to trigger animations specific to interactive widgets. For details, see [Interactive Widget Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-liveform).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/1FoYZgFoTymgmoCgjKbFPg/en-us_image_0000002800269648.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7FD61E194F1044104BACE25F6223132D28826CC2903A6A3A284FABEB341CAA0)

#### Key Technologies

Service widget development uses various key technologies to implement different types of widgets, including widget specification selection, immersive widget effect, and widget update and data persistence. The key technologies are described as follows:

1. **Widget selection**
  - Dynamic widget: With support for common events and custom animations, this type of widget is applicable to scenarios involving complex service logic and interactions. It provides enhanced capabilities at the cost of high memory overhead.
  - Static widget: This type of widget provides UI components and layout capabilities, but does not support universal events or custom animations. It displays content in a static form and only allows for redirection to a specified UIAbility through the FormLink component. It is applicable for information display (where the UI is relatively fixed), consuming significantly less memory than the dynamic widget.
  The playback control widget and scrolling lyrics widget should be designed as dynamic widgets, since they need to support essential playback features such as play/pause, previous/next, and adding to favorites, which require robust playback control logic and interactive capabilities. In contrast, the recommendation widget and heartbeat lyrics widget can be designed as static widgets, as they primarily involve page redirection and have relatively simple service logic and interactions.
2. **Immersive widget**
  The immersive widget design can bring a better visual experience to users. You can use the [getMainColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-effectkit#getmaincolor) method of ColorPicker in the [@ohos.effectKit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-effectkit) module to obtain the dominant color of the song cover image and use it as the background color of the widget. In this way, the widget and the song cover image are integrated, achieving the immersive effect of the widget. In some scenarios, you can also add a background image to the widget and use the blur property of the Image component or the [blur()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-effectkit#blur) method of the @ohos.effectKit module to blur the image, achieving the immersive effect.
3. **Widget update and data interaction**
  For widgets with multiple types and specifications, such as music service widgets, you are advised to use the relational database [relationalStore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-relationalstore) to persistently store widget data.
  The main process of your app uses the [updateForm()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider#formproviderupdateform) method of FormProvider to proactively update the widget, for example, to update song information and lyrics. The onUpdateForm() lifecycle callback method of FormExtensionAbility is used to implement the passive widget update logic, for example, scheduled and fixed-point update.
  For details about the data interaction and update mechanism of the service widget, see [Widget Updates and Data Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/form-refresh-and-data-interaction).

#### Widget Implementation

**Playback control widget**

- The playback control widget is designed as a dynamic widget, as it needs to support essential playback features such as play/pause, previous/next, and adding to favorites, which require robust playback control logic and interactive capabilities.
- A dynamic widget can implement multiple interactions between the music playback control and the app. It also supports common events and custom animations, applicable to scenarios involving complex service logic and interactions. For details about how to create a dynamic widget, see Creating an ArkTS Widget.
- The widget interacts with the main process of the app through the call event, such as playing, pausing, and favoriting. For details about how to send and subscribe to call events, see Updating Widget Content Using the Router or Call Event.
- In this example, AVPlayer is used for music playback. For details, see Using AVPlayer to Play Audio (ArkTS). To ensure that music can be played in the background or when the screen is off, you need to use the AVSession and continuous task to prevent the playback from being forcibly interrupted by the system.
- LiveFormExtensionAbility is used in interactive widgets for layout and rendering.

**Scrolling Lyrics Widget**

- The scrolling lyrics widget supports song switching, playback control, and redirection. For more information, refer to the introduction of the playback control widget.
- The scrolling lyrics can be displayed in real time, matching the current playback progress. During song switching, the lyrics will update in sync with the song information, restart from the beginning, and follow the playback progress. You need to obtain the lyrics during widget development. During the playback of a lyric or when different songs are switched, the lyric needs to be smoothed through animation transition effect. You need to preprocess the lyrics array during widget initialization, and in the audio progress callback, match the lyrics with time and update the widget.
- Users can add a widget to the home screen by long pressing a specified element in the app, and tap the Add to home screen option on the menu displayed. For details about how to press and hold the menu for adding a widget to the home screen, see the FormMenu component.

**Recommendation widget**

- A static widget is used for recommendation as there is no complex service logic or interaction. Users typically tap the components on the recommendation widget and start the app main process for page redirection.
- Page redirection is implemented through the router event of the FormLink component.
- Network images will be loaded when a widget is created. For details about how to update a network image, see Updating Local and Online Images in the Widget.

**Heartbeat Lyrics Widget**

- The heartbeat lyrics widget can be designed as a static widget, as it primarily involves page redirection and relatively simple interaction between the app main process. You can use the FormLink component to implement widget redirection.
- The heartbeat lyrics widget data is updated passively through the onUpdateForm() method of FormExtensionAbility. You can set the update interval by configuring the updateDuration parameter in the widget configuration file form_config. For details, see Passive Update of ArkTS Widgets.

#### Scenario Implementation

#### Playback Control Widget

How to Implement

The implementation procedure of the music playback control widget is as follows: ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/mhT41pRtSyWZHiVA1WmP9A/en-us_image_0000002800109712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7D097F35E143FB0AD6C4E227D40DA1F782649313A276779E029611D71C301B6)

The playback control function is implemented through data interaction across multiple modules such as the widget, database, and media playback. The following diagram shows its implementation sequence.

**Figure 5** Timing diagram of the music playback control widget

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/GSpqAEMtTHyQD74Tmq_zTQ/en-us_image_0000002828549605.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=61A0E33F0C2E57D6E7D4C5E838ADFD23AEA44A4143D5205806C5B3154293FA21)

The detailed development process of the playback control widget is as follows:

1. Develop a widget UI layout.
  **Figure 6** Music playback control widget effect
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/xIjQKDt4RV-DCbkykvou8g/en-us_image_0000002828669533.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=353FF0FA4A08EC02C3E0F3CA362AB4F413C2ACCEDA523B36BF7725AC93DF35E5)
  Create two dynamic widgets in 2 x 2 and 2 x 4 layouts. For details, see [Creating an ArkTS Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation). For a complex layout, the [RelativeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-relative-layout) layout is preferred to reduce performance overhead. Since the 2 x 4 widget covers the functionality of the 2 x 2 widget, the following will use the 2 x 4 widget as an example to describe how to implement the playback control widget.
  Define the variable information required by the widget in the widget layout file and use the [@LocalStorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstorageprop) decorator to receive data from the application. isPlay and isCollected indicate the playback and favorites status of a song, respectively. Different icons are displayed based on the status. The sample code is as follows:
  ```
  // src/main/ets/widget/pages/PlayControlCard2x4.ets
  let storageUpdateCall = new LocalStorage();
  
  @Entry(storageUpdateCall)
  @Component
  struct PlayControlCard2x4 {
    @LocalStorageProp('formId') formId: string = '';
    @LocalStorageProp('isNeedRequestUpdate') @Watch('requestData') isNeedRequestUpdate: boolean = false;
    @LocalStorageProp('isPlay') isPlay: boolean = false;
    @LocalStorageProp('title') title: string = 'SongName';
    @LocalStorageProp('isCollected') isCollected: boolean = false;
    @LocalStorageProp('musicCover') musicCover: Resource = $r('app.media.ic_dream');
    @LocalStorageProp('singer') singer: string = 'Singer';
    @LocalStorageProp('songId') songId: string = '';
    @LocalStorageProp('imageColor') imageColor: string = 'rgba(76, 72, 68, 1)';
    @LocalStorageProp('imageColorHex') imageColorHex: string = '18191d';
  
    requestData() {
      ActionUtils.updateControlCardAction(this, this.formId);
    }
  
    build() {
      RelativeContainer() {
        Image(this.musicCover)
          // ...
        SymbolGlyph(this.isCollected ? $r('sys.symbol.heart_fill') : $r('sys.symbol.heart'))
          // ...
        Row() {
          SymbolGlyph($r('sys.symbol.backward_end_fill'))
            // ...
          SymbolGlyph(this.isPlay ? $r('sys.symbol.pause') : $r('sys.symbol.play_fill'))
            // ...
          SymbolGlyph($r('sys.symbol.forward_end_fill'))
            // ...
        }
        // ...
      }
      // ...
    }
  }
  ```
2. Initialize the widget data.
  After a user long presses an app icon on the home screen, a dialog box for adding a widget will be displayed. At this time, you need to initialize the widget data to give the user a clear view of the service content, functionality, and style of the widget. In addition, the preview data of the playback control widget should be consistent with the song currently being played in the app.
  **Figure 7** Preview effect of the music playback control widget
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/6kwDOA-4Sb6VfYFwRKY5gQ/en-us_image_0000002800269650.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D180F7E64C8CA6F06496B70F91831152DA59E8251FEF540D373739ABFE26242)
  In a music app, **EntryFormAbility** inherits the **FormExtensionAbility** class and implements its lifecycle callback method. When a user previews the widget, the **onAddForm()** method of **EntryFormAbility** is triggered to display the widget name and widget ID. If the widget is a playback control widget according to the widget name, call the **FormUtils.updateMusicControlCard()** method to update widget data. To add, remove, or update the widget, you can use the widget management utility class FormUtils. The sample code is as follows:
  ```
  export default class EntryFormAbility extends FormExtensionAbility {
    onAddForm(want: Want) {
      // ...
      if (want.parameters) {
        let formId = want.parameters['ohos.extra.param.key.form_identity'] as string;
        let formName = want.parameters['ohos.extra.param.key.form_name'] as string;
        // ...
        this.trigger3DLiveRequest(formId);
  
        if (formName.includes('PlayControlCard')) {
          FormUtils.updateMusicControlCard(formId, true);
        }
        // ...
      }
      return formBindingData.createFormBindingData('');
    }
  
    // ...
  }
  ```
  Since the playback status of a song cannot be directly obtained from the **FormExtensionAbility** process, the main process of the app needs to proactively update the playback status of the widget. You can pass the **isNeedRequestUpdate** identifier to the widget using **FormExtensionAbility**. After receiving this identifier, the widget will send the call event to the main process of the app for widget information update.
  ```
  // src/main/ets/utils/FormUtils.ets
  class FormUtils {
    // ...
    public updateMusicControlCard(formId: string, needUpdate: boolean) {
      Logger.info(TAG, `updateMusicControlCard formId:${formId},needUpdate:${needUpdate}`);
      let updateData: UpdateData = {
        isNeedRequestUpdate: needUpdate,
        formId: formId,
      };
      this.updateForm(formId, updateData);
    }
  
    // ...
  
    private updateForm(formId: string, updateData: object) {
      Logger.info(TAG, `updateForm  updateData: ${JSON.stringify(updateData)}}`);
      let formMsg: formBindingData.FormBindingData = formBindingData.createFormBindingData(updateData);
      formProvider
        .updateForm(formId, formMsg)
        .then(() => {
          Logger.info(TAG, `updateForm success formId:  ${formId}}`);
        })
        .catch((error: BusinessError) => {
          Logger.error(TAG, `updateForm failed: ${JSON.stringify(error)}`);
        });
    }
  
  
  
  }
  ```
  The playback control widget subscribes to the **isNeedRequestUpdate** change, and sends the call event to request widget update.
  ```
  // src/main/ets/widget/pages/PlayControlCard2x4.ets
  let storageUpdateCall = new LocalStorage();
  
  @Entry(storageUpdateCall)
  @Component
  struct PlayControlCard2x4 {
    @LocalStorageProp('formId') formId: string = '';
    @LocalStorageProp('isNeedRequestUpdate') @Watch('requestData') isNeedRequestUpdate: boolean = false;
    // ...
    requestData() {
      ActionUtils.updateControlCardAction(this, this.formId);
    }
  
    // ...
  }
  ```
  ```
  // src/main/ets/widget/model/ActionUtils.ets
  public updateControlCardAction(component: Object, formId: string) {
    postCardAction(component, {
      action: FormCarAction.CALL,
      abilityName: ENTRY_ABILITY,
      params: {
        method: CallMethod.REQUEST_UPDATE_CARD,
        formId: formId,
      },
    });
  }
  ```
  The main process of the app receives the call event, and updates the widget data based on the widget ID.
  ```
  // src/main/ets/entryability/EntryAbility.ets
  export default class EntryAbility extends UIAbility {
    // ...
    requestUpdatePlayCard = (data: rpc.MessageSequence) => {
      try {
        Logger.info(TAG, 'requestUpdatePlayCard');
        let params: Record<string, string> = JSON.parse(data.readString());
        let formId = params.formId;
        if (formId) {
          FormUtils.updateMusicControlSingle(context, formId);
        }
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `requestUpdatePlayCard err, code: ${error.code}, mesage: ${error.message}`);
      }
      return null;
    };
    // ...
    onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
      // ...
        this.callee.on('requestUpdatePlayCard', this.requestUpdatePlayCard);
        // ...
  }
  ```
  Before update, you need to obtain the widget update data, playback status (**isPlay**), information of the song that is being played (**songItem**), and the favoriting status (**isCollected**) of the song. Then call the **updateForm()** method of FormUtils to update the widget.
  ```
  // src/main/ets/utils/FormUtils.ets
  class FormUtils {
    // ...
  
    // src/main/ets/utils/FormUtils.ets
    public async updateMusicControlSingle(context: Context, formId: string) {
      let isPlay = AppStorage.get('isPlay') as boolean;
      let songItem: SongItem = AppStorage.get('currentSong') as SongItem;
      // ...
      let collectedSongList: Array<SongItem> = await SongRdbHelper.getInstance(context).queryCollectedSongs();
      // ...
      let formData = new FormControlData();
      formData.isPlay = isPlay;
      formData.formId = formId;
      formData.singer = songItem.singer;
      formData.title = songItem.title;
      formData.songId = songItem.id;
      formData.musicCover = songItem.label;
      formData.isCollected = collectedSongList.findIndex((item) => item.id === songItem.id) >= 0;
      // ...
      this.updateForm(formData.formId, formData);
    }
  
    // ...
  }
  ```
3. Store widget data persistently.
  The playback control widget has two types of layout: 2 x 2 and 2 x 4. Multiple widgets can be created for each specification. The widgets should be managed in a unified manner based on the unique ID, so that the displayed widget information updates with the song that is switched. Therefore, you need to store the widget data persistently so that you can obtain the data and update the widget content, ensuring data consistency.
  When a user long presses an app icon on the home screen to display the widget list, the lifecycle method **onAddForm()** of **EntryFormAbility** is triggered. In this callback function, you can use **relationalStore** to store widget information, such as the widget ID and name. When a widget is removed, delete the corresponding record in the database synchronously in the **onRemoveForm()** callback function. The sample code is as follows:
  ```
  export default class EntryFormAbility extends FormExtensionAbility {
    onAddForm(want: Want) {
      hilog.info(0x0000, TAG, 'onAddForm');
      if (want.parameters) {
        let formId = want.parameters['ohos.extra.param.key.form_identity'] as string;
        let formName = want.parameters['ohos.extra.param.key.form_name'] as string;
        let formDimension = want.parameters['ohos.extra.param.key.form_dimension'] as string;
  
        let formInfo = new FormInfo();
        formInfo.formId = formId;
        formInfo.formDimension = formDimension;
        formInfo.formName = formName;
        hilog.info(0x0000, TAG, `onAddForm formInfo: ${JSON.stringify(formInfo)}`);
        FormRdbHelper.getInstance(this.context).insertForm(formInfo);
        // ...
      }
      return formBindingData.createFormBindingData('');
    }
  
    // ...
    onRemoveForm(formId: string) {
      hilog.info(0x0000, TAG, 'onRemoveForm');
      // Called to notify the form provider that a specified form has been destroyed.
      FormRdbHelper.getInstance(this.context).deleteForm(formId);
    }
  
    // ...
  }
  ```
4. Implement widget playback control.
  To ensure that the playback status of the widget remains synchronized with that of the app, the playback information should be updated in real time when a user plays or pauses a song, or skips previous/next on the app playback page or on the widget.
  1. Send the call event for playback control.
    Bind the onClick event to playback control components such as the play/pause button. Call the [postCardAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-postcardaction) method to trigger the call event and send music playback control information to the music app. The **postCardAction** method is encapsulated in ActionUtils. The **action** parameter indicates the event type with the value of **FormCarAction.CALL** (enumerated as **call**), the **method** parameter represents the name of the method to be invoked within UIAbility, and **type** refers to the operation type of playback control, such as **PlayActionType.PLAY** for playback.
    ```
    // src/main/ets/widget/pages/PlayControlCard2x4.ets
    let storageUpdateCall = new LocalStorage();
    
    @Entry(storageUpdateCall)
    @Component
    struct PlayControlCard2x4 {
      @LocalStorageProp('formId') formId: string = '';
      // ...
      @LocalStorageProp('isPlay') isPlay: boolean = false;
      // ...
      build() {
        RelativeContainer() {
          // ...
          Row() {
            SymbolGlyph($r('sys.symbol.backward_end_fill'))
              .fontSize(24)
              .fontColor(['#E5FFFFFF'])
              .onClick(() => {
                ActionUtils.playByAction(this, PlayActionType.PREVIOUS, this.formId);
              })
            SymbolGlyph(this.isPlay ? $r('sys.symbol.pause') : $r('sys.symbol.play_fill'))
              // ...
              .onClick(() => {
                if (this.isPlay) {
                  ActionUtils.playByAction(this, PlayActionType.PAUSE, this.formId);
                } else {
                  ActionUtils.playByAction(this, PlayActionType.PLAY, this.formId);
                }
              })
            SymbolGlyph($r('sys.symbol.forward_end_fill'))
              // ...
              .onClick(() => {
                ActionUtils.playByAction(this, PlayActionType.NEXT, this.formId);
              })
          }
          // ...
    
        }
        // ...
      }
    }
    ```
    ```
    // src/main/ets/widget/model/ActionUtils.ets
    public playByAction(component: Object, type: PlayActionType, formId: string) {
      postCardAction(component, {
        action: FormCarAction.CALL,
        abilityName: ENTRY_ABILITY,
        params: {
          method: CallMethod.PLAY_BY_ACTION,
          playActionType: type,
          formId: formId,
        },
      });
    }
    ```
  2. Subscribe to and process the call event sent by the widget.
    In the **onCreate** method of the EntryAbility (that is, the entry UIAbility of the main app process), call the **callee.on()** method to subscribe to the call event sent by the widget. After the EntryAbility receives the call event, it controls music playback based on the event type specified by **playActionType** by calling the **playByAction()** method in **MediaService**. MediaService encapsulates the media playback functions of [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avplayer), such as loading, playing, and pausing songs. For details about the implementation, see the MediaService.ets source code in the [Music Service Widget](https://gitcode.com/harmonyos_samples/MusicCard) sample code.
    ```
    // src/main/ets/entryability/EntryAbility.ets
    export default class EntryAbility extends UIAbility {
      playByActionCall = (data: rpc.MessageSequence) => {
        try {
          let params: Record<string, string> = JSON.parse(data.readString());
          Logger.info(TAG, `playByActionCall playActionType:${params.playActionType}`);
          if (params.playActionType) {
            let playActionType: PlayActionType = params.playActionType as PlayActionType;
            if (isInitSuccess) {
              MediaService.getInstance().playByAction(playActionType);
            } else {
              this.initSongData().then(() => {
                MediaService.getInstance().playByAction(playActionType);
              });
            }
          }
        } catch (err) {
          let error = err as BusinessError;
          Logger.error(TAG, `playByActionCall err, code: ${error.code}, mesage: ${error.message}`);
        }
        return null;
      };
    
      // ...
      onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
        // ...
        try {
          this.callee.on('playByAction', this.playByActionCall);
          // ...
        } catch (error) {
          Logger.error(TAG, `playByAction register failed with error ${JSON.stringify(error)}`);
        }
        // ...
      onDestroy() {
        try {
          Logger.info(TAG, 'Ability onDestroy');
          this.callee.off('playByAction');
          // ...
        } catch (err) {
          let error = err as BusinessError;
          Logger.error(TAG, `onDestroy err, code: ${error.code}, mesage: ${error.message}`);
        }
      }
    
      // ...
    }
    ```
    ```
    // src/main/ets/utils/MediaService.ets
    public playByAction(action: PlayActionType): void {
      switch (action) {
        case PlayActionType.PAUSE:
          this.pause();
          break;
        case PlayActionType.PLAY:
          this.isFirstLoadAsset = false;
          this.play();
          break;
        case PlayActionType.PREVIOUS:
          this.playPrevious();
          break;
        case PlayActionType.NEXT:
          this.playNext();
          break;
        default:
          break;
      }
    }
    ```
  3. Update the widget and app playback page based on media playback status.
    When a user taps the play/pause button on a widget to start the EntryAbility to play or pause a song in the background, the playback status on the widget needs to be updated synchronously.
    In the **onCreate** method of EntryAbility, call the **setOnPlayStateCall()** method of **MediaService** to listen for playback status changes such as play/pause, or previous/next. In the **setOnPlayStateCall()** callback function, store playback status and song information to **AppStorage** to update the app UI synchronously. Then, call the **updateMusicControlCards()** method of FormUtils to update the widget data. The sample code is as follows:
    ```
    // src/main/ets/entryability/EntryAbility.ets
    export default class EntryAbility extends UIAbility {
      // ...
      onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
        // ...
        MediaService.getInstance().setOnPlayStateCall(async (data: SongChangedData) => {
          // ...
          AppStorage.setOrCreate('isPlay', data.isPlay);
          AppStorage.setOrCreate('selectIndex', data.selectIndex);
          AppStorage.setOrCreate('currentSong', data.songItem);
          PreferencesUtil.getInstance().putCurrentSong(context, data.songItem);
          FormUtils.updateMusicControlCards(this.context, data.songItem, data.isPlay);
    
          // ...
        });
    
        // ...
    }
    ```
    Call the **formProvider.updateForm()** method to update a widget based on the widget ID. Before update, obtain the set of all widgets to be updated from the database, traverse the set, and update all playback control widgets of the 2 x 2 and 2 x 4 specifications in batches based on **formId** to ensure data consistency. The content to be updated includes the playback status, singer, and music cover.
    ```
    // src/main/ets/utils/FormUtils.ets
    class FormUtils {
      // ...
    
      public async updateMusicControlCards(context: Context, songItem: SongItem, isPlay: boolean) {
        // ...
        let formList: Array<FormInfo> = await FormRdbHelper.getInstance(context).queryFormByName('PlayControlCard');
        let formData = new FormControlData();
        formData.isPlay = isPlay;
        formData.singer = songItem.singer;
        formData.title = songItem.title;
        formData.songId = songItem.id;
        formData.musicCover = songItem.label;
        formData.isCollected = isCollected;
        formData.imageColor = imageDealData.imageColor;
        formData.imageColorHex = imageDealData.imageColorHex;
    
        formList.forEach((formInfo) => {
          this.updateForm(formInfo.formId, formData);
        });
      }
    
    
    
      // ...
    
      private updateForm(formId: string, updateData: object) {
        Logger.info(TAG, `updateForm  updateData: ${JSON.stringify(updateData)}}`);
        let formMsg: formBindingData.FormBindingData = formBindingData.createFormBindingData(updateData);
        formProvider
          .updateForm(formId, formMsg)
          .then(() => {
            Logger.info(TAG, `updateForm success formId:  ${formId}}`);
          })
          .catch((error: BusinessError) => {
            Logger.error(TAG, `updateForm failed: ${JSON.stringify(error)}`);
          });
      }
    
    
    
    }
    ```
    **Table 3** Music playback control widget update effect
    | Widget Update in Batches | Switching Music on the Widget for Widget and App Updates | Switching Music in the App for Widget and App Updates |
    | --- | --- | --- |
    | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/in306pkyT62wXKU11IKMnw/en-us_image_0000002800109714.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=89D09325BDDAB5BD529D0F3E8098B4B96E0568D3EBBF6001206C12787F056A4E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/D2WlK5SwSz-nh_XnR35H9A/en-us_image_0000002828549607.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=13B400F3CB7E7EB3A9DAD443A204BE8013B8A421A2FE39C8B2C9694A7EA72FD0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/Ipn44ZoVRx2PEfQkL3v6HQ/en-us_image_0000002828669535.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=411FDD338748C1A60B9C040B696FB933B3DE9C207643DF73344DA82921ACAB77) |
  4. Update the playback status before the app process is destroyed.
    When the app process is destroyed, if the music widget is in the playing state (displaying the pause icon), the app should update the widget to the unplayed state (displaying the play icon) and synchronize the status update to the widget UI. Before the main process of the app is destroyed, the **onDestroy()** lifecycle callback in EntryAbility will be triggered. In this method, you can execute the widget update logic to update the widget playback status (**isPlay**) to **false**. The sample code is as follows:
    ```
    // src/main/ets/entryability/EntryAbility.ets
    export default class EntryAbility extends UIAbility {
      // ...
      onDestroy() {
        try {
          // ...
          let isPlay = AppStorage.get('isPlay') as boolean;
          // ...
          if (isPlay) {
            FormUtils.updateCardPlayStatus(this.context, false);
            // ...
          }
        } catch (err) {
          let error = err as BusinessError;
          Logger.error(TAG, `onDestroy err, code: ${error.code}, mesage: ${error.message}`);
        }
      }
    
      // ...
    }
    ```
    ```
    public async updateCardPlayStatus(context: Context, isPlay: boolean) {
      class CardUpdateData {
        isPlay: boolean = isPlay;
      }
    
      let data = new CardUpdateData();
      let formList: Array<FormInfo> = await FormRdbHelper.getInstance(context).queryFormByName('PlayControlCard');
      Logger.info(TAG, `updateCardPlayStatus formList length:  ${formList.length}`);
      formList.forEach((formInfo) => {
        this.updateForm(formInfo.formId, data);
      });
    }
    ```
5. Favorite songs on the widget.
  Similar to the implementation of playback control, the main process of the app is started to the background through the call event. After listening for the call event for favoriting through **callee.on()**, the main process of the app processes the favoriting service and updates the widget.
  1. Send the call event for favoriting to the app.
    Add the **onClick** event to the favorites icon on the widget, bind the **postAction** event, and send the call event for favoriting songs. The variable **isCollected** indicates the song is favorited. It is used to receive the favoriting status data from the app.
    ```
    // src/main/ets/widget/pages/PlayControlCard2x4.ets
    let storageUpdateCall = new LocalStorage();
    
    @Entry(storageUpdateCall)
    @Component
    struct PlayControlCard2x4 {
      @LocalStorageProp('formId') formId: string = '';
      // ...
      @LocalStorageProp('isPlay') isPlay: boolean = false;
      // ...
      @LocalStorageProp('isCollected') isCollected: boolean = false;
      @LocalStorageProp('musicCover') musicCover: Resource = $r('app.media.ic_dream');
      @LocalStorageProp('singer') singer: string = 'Singer';
      @LocalStorageProp('songId') songId: string = '';
      // ...
      // ...
      build() {
        RelativeContainer() {
          Image(this.musicCover)
            // ...
          SymbolGlyph(this.isCollected ? $r('sys.symbol.heart_fill') : $r('sys.symbol.heart'))
            // ...
            .onClick(() => {
              if (this.isCollected) {
                ActionUtils.collectAction(this, CollectAction.UNCOLLECTED, this.formId, this.songId);
              } else {
                ActionUtils.collectAction(this, CollectAction.COLLECTED, this.formId, this.songId);
              }
            })
          // ...
          Row() {
            // ...
          }
          // ...
    
        }
        // ...
      }
    }
    ```
    ```
    // src/main/ets/widget/model/ActionUtils.ets
    collectAction(component: Object, type: string, formId: string, songId: string) {
      postCardAction(component, {
        action: FormCarAction.CALL,
        abilityName: ENTRY_ABILITY,
        params: {
          method: CallMethod.COLLECT_ACTION,
          collectActionType: type,
          formId: formId,
          songId: songId,
        },
      });
    }
    ```
  2. Subscribe to and process the call event sent from the widget for favoriting.
    In the **onCreate** method of EntryAbility, subscribe to the call event sent by the widget and obtain the **collectActionType** parameter carried in the call event. If the value of **collectActionType** is **CollectAction.COLLECTED**, it indicates favoriting a song. If the value is **CollectAction.UNCOLLECTED**, it indicates unfavoriting a song. You need to update the favoriting status data in the database based on the value of **collectActionType**, and update the favoriting status of the widget.
    ```
    // src/main/ets/entryability/EntryAbility.ets
    export default class EntryAbility extends UIAbility {
      // ...
    
      collectActionCall = (data: rpc.MessageSequence) => {
        try {
          let params: Record<string, string> = JSON.parse(data.readString());
          if (params.collectActionType) {
            let songRdbHelper = SongRdbHelper.getInstance(context);
            if (params.collectActionType === CollectAction.COLLECTED) {
              songRdbHelper.updateCollected(params.songId, CollectAction.COLLECTED);
              FormUtils.updateCardCollectStatus(context, true);
              context.eventHub.emit('collected', params.songId, CollectAction.COLLECTED);
            } else {
              songRdbHelper.updateCollected(params.songId, CollectAction.UNCOLLECTED);
              FormUtils.updateCardCollectStatus(context, false);
              context.eventHub.emit('collected', params.songId, CollectAction.UNCOLLECTED);
            }
          }
        } catch (err) {
          let error = err as BusinessError;
          Logger.error(TAG, `collectActionCall err, code: ${error.code}, mesage: ${error.message}`);
        }
        return null;
      };
      // ...
      onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
        // ...
        try {
          // ...
          this.callee.on('collectAction', this.collectActionCall);
          // ...
        } catch (error) {
          Logger.error(TAG, `playByAction register failed with error ${JSON.stringify(error)}`);
        }
        // ...
      onDestroy() {
        try {
          // ...
          this.callee.off('collectAction');
          // ...
        } catch (err) {
          let error = err as BusinessError;
          Logger.error(TAG, `onDestroy err, code: ${error.code}, mesage: ${error.message}`);
        }
      }
    
      // ...
    }
    ```
  3. Update widgets in batches.
    Similar to the update logic of playback control, the favoriting status of a widget needs to be updated in batches. Before update, query all the playback control widgets on the home screen, and traverse them for update.
    ```
    // src/main/ets/utils/FormUtils.ets
    class FormUtils {
      // ...
    
      public async updateCardCollectStatus(context: Context, isCollected: boolean) {
        let updateData: UpdateData = {
          isCollected: isCollected,
        };
        let formList: Array<FormInfo> = await FormRdbHelper.getInstance(context).queryFormByName('PlayControlCard');
        formList.forEach((formInfo) => {
          this.updateForm(formInfo.formId, updateData);
        });
      }
    
    
      // ...
    }
    ```
    When the main process of the app performs the favoriting or unfavoriting operation, the widget also needs to be updated for the same favoriting status as the main process. You can bind the **onClick** event to the favorites icon on the playlist, and call the **updateCardCollectStatus()** method of FormUtils to update the favoriting status on the widget.
    ```
    @Reusable
    @Component
    export struct SongListItem {
      // ...
    
      async collected() {
        let context = this.getUIContext().getHostContext()!
        let songRdbHelper = SongRdbHelper.getInstance(context);
        if (this.item.isCollected) {
          await songRdbHelper.updateCollected(this.item.id, '0');
          FormUtils.updateCardCollectStatus(context, false);
          this.item.isCollected = false;
          context.eventHub.emit('collected', this.item.id, '0');
        } else {
          await songRdbHelper.updateCollected(this.item.id, '1');
          FormUtils.updateCardCollectStatus(context, true);
          this.item.isCollected = true;
          context.eventHub.emit('collected', this.item.id, '1');
        }
      }
    
      build() {
        Row() {
          // ...
            Image(this.item.isCollected ? $r('app.media.ic_item_collected') :
            $r('app.media.ic_item_uncollected'))// ...
              .onClick(() => {
                this.collected();
              })
          }
        }
        // ...
      }
    }
    ```
6. Implement the immersive widget effect.
  With the immersive effect that the entire widget color changes with the color of the song cover image, users can immerse in an ever-changing visual experience, avoiding aesthetic fatigue from the fixed UI color. You can use the intelligent color extraction [ColorPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-effectkit#colorpicker) of the [effectKit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-effectkit) image effect to extract the main color of the song cover image to achieve an immersive UI effect. When a song is switched, you can pick the color of the song cover image, and then update the **imageColorHex** of the cover to the widget.
  ```
  // src/main/ets/utils/FormUtils.ets
  class FormUtils {
    // ...
  
    public async updateMusicControlCards(context: Context, songItem: SongItem, isPlay: boolean) {
      let isCollected = await SongRdbHelper.getInstance(context).isCollected(songItem.id);
      let imageDealData = await ImageUtils.getImageDealData(context, songItem.label);
      let formList: Array<FormInfo> = await FormRdbHelper.getInstance(context).queryFormByName('PlayControlCard');
      let formData = new FormControlData();
      // ...
      formData.imageColorHex = imageDealData.imageColorHex;
  
      formList.forEach((formInfo) => {
        this.updateForm(formInfo.formId, formData);
      });
    }
  
  
  
    // ...
  }
  ```
  Call the **colorPicker.getMainColorSync()** method of the **effectKit** module to obtain the dominant color of the cover image and convert it into hexadecimal data.
  ```
  class ImageUtils {
    // ...
    public getImageDealData(context: Context, imgRes: Resource): Promise<ImageDealData> {
      return new Promise(async (resolve, reject) => {
        try {
          let value = context.resourceManager.getMediaContentSync(imgRes.id);
          let imageData = await this.getImageDealDataByArr(value.buffer as ArrayBuffer);
          resolve(imageData);
        } catch (err) {
          Logger.info(TAG, `getImageDealData err :${JSON.stringify(err)}`);
          reject(err);
        }
      });
    }
  
    // ...
    public getImageDealDataByArr(buffer: ArrayBuffer): Promise<ImageDealData> {
      return new Promise(async (resolve, reject) => {
        try {
          let pixelMap = image.createImageSource(buffer).createPixelMapSync();
          if (buffer.byteLength > 2048 * 1024) {
            pixelMap = await this.compressImage(pixelMap, 2048);
          }
          let imageData = new ImageDealData();
          let colorPicker = await effectKit.createColorPicker(pixelMap);
          let mainColor = colorPicker.getMainColorSync();
          let colorArr = this.dealColor(mainColor.red, mainColor.green, mainColor.blue);
          let imageColor = `rgba(${colorArr[0]}, ${colorArr[1]}, ${colorArr[2]}, 1)`;
          let imageColorHex = `${colorArr[0].toString(16)}${colorArr[1].toString(16)}${colorArr[2].toString(16)}`;
          // ...
          imageData.imageColorHex = imageColorHex;
          // ...
          resolve(imageData);
        } catch (err) {
          Logger.info(TAG, `getImageDealDataByArr err :${JSON.stringify(err)}`);
          reject(err);
        }
      });
    }
  }
  ```
  After the widget obtains the **imageColorHex** of the cover and the color format is RGB, you can use the **linearGradient** attribute to set the opacity for **imageColorHex** for gradient processing, so that the widget background color transitions smoothly and naturally.
  ```
  // src/main/ets/widget/pages/PlayControlCard2x4.ets
  let storageUpdateCall = new LocalStorage();
  
  @Entry(storageUpdateCall)
  @Component
  struct PlayControlCard2x4 {
    // ...
    @LocalStorageProp('imageColorHex') imageColorHex: string = '18191d';
  
    // ...
    build() {
      RelativeContainer() {
        // ...
      }
      .height('100%')
      .width('100%')
      .padding(12)
      .onClick(() => {
        ActionUtils.jumpPlayPage(this);
      })
      // ...
    }
  }
  ```
  Below is how the component looks with the spherical effect applied.
  **Figure 8** Immersive widget effect
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/XXxWpexXRaSBGp-a-P0EjQ/en-us_image_0000002800269652.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BC6B8AE62A33FA2940E9CA180E62F3C68BEF8A8A3FCDA5F6849429D1DF76C94)
  The ColorPicker currently supports picking the dominant color, average color, color with the highest saturation, and color with the top proportions from PixelMap images. In the immersive UI, pure white or black backgrounds should be avoided to prevent other components and content of the service widget from being affected.
7. Start the playback page from the playback control widget.
  When a user taps an area outside the widget playback control component (such as play or pause), you can use the router event to start the **EntryAbility** of the main app process.
  Bind the **onClick** event to RelativeContainer, send the router event through **postCardAction**, and set **type** to **RouterType.PLAYER** to indicate that the router event is used to start the playback page.
  ```
  // src/main/ets/widget/pages/PlayControlCard2x4.ets
  let storageUpdateCall = new LocalStorage();
  
  @Entry(storageUpdateCall)
  @Component
  struct PlayControlCard2x4 {
    // ...
    @LocalStorageProp('songId') songId: string = '';
    // ...
    build() {
      RelativeContainer() {
        // ...
      }
      .height('100%')
      .width('100%')
      .padding(12)
      .onClick(() => {
        ActionUtils.jumpPlayPage(this);
      })
      // ...
    }
  }
  ```
  ```
  // src/main/ets/widget/model/ActionUtils.ets
  jumpPlayPage(component: Object) {
    postCardAction(component, {
      action: FormCarAction.ROUTER,
      abilityName: ENTRY_ABILITY,
      params: {
        type: RouterType.PLAYER,
      },
    });
  }
  ```
  If the EntryAbility is not running in the background, the **onCreate** lifecycle callback is triggered when the UIAbility is started. If the EntryAbility is already running in the background, the **onNewWant()** lifecycle callback is triggered. You can obtain the router event parameter **type** passed by the widget in the **onCreate** and **onNewWant** methods of EntryAbility. When **type** is set to **RouterType.PLAYER**, you can set **isShowPlay** to **true** through **AppStorage** to start the playback page.
  ```
  // src/main/ets/entryability/EntryAbility.ets
  export default class EntryAbility extends UIAbility {
    // ...
    onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
      // ...
      this.handleParams(want);
      // ...
    }
  
  
    onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam): void {
      this.handleParams(want);
    }
  
  
    handleParams(want: Want) {
      Logger.info(TAG, 'handleParams');
      if (want?.parameters?.params) {
        let params: Record<string, Object> = JSON.parse(want.parameters.params as string);
        let type = params.type as string;
        // ...
        if (type === RouterType.PLAYLISTS) {
          AppStorage.setOrCreate('isToHotPlaylist', true);
        }
  
        if (type === RouterType.COLLECTED) {
          AppStorage.setOrCreate('mainTabIndex', 1);
          AppStorage.setOrCreate('isShowPlay', false);
        }
      }
    }
  
  
    // ...
  }
  ```
  The playback page is a dialog box bound using the **bindContentCover** method. The status variable **isShowPlay** is used to show and hide the dialog box, and is decorated with @StorageLink to receive the **isShowPlay** value in the EntryAbility. The sample code is as follows:
  ```
  // src/main/ets/components/PlayController.ets
  @Component
  export struct PlayController {
    // ...
    @StorageLink('isShowPlay') isShowPlay: boolean = false;
    // ...
  
    build() {
      Row() {
        Row() {
          // ...
        .onClick(() => {
          this.isShowPlay = true;
        })
        // ...
    }
  
    @Builder
    MusicPlayBuilder() {
      PlayerView({ isShowPlay: this.isShowPlay })
        .height('100%')
        .width('100%')
        // ...
    }
  }
  ```
  Below is how the component looks with the spherical effect applied.
  **Figure 9** Tapping the widget to navigate to the playback page
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/Ojp5IcrHRnCl4rmOFyphAA/en-us_image_0000002800109716.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FB8D813DEAA7B471DE75C7D7F666EF835713DFC29146E5949C9AF696367549C)

#### Scrolling Lyrics Widget

**Procedure**

The implementation procedure of the scrolling lyrics widget is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/4j4bpktlQsePErkT8a8fvA/en-us_image_0000002828549609.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1E11B93F171294D7E80F096BF41B117646A6CB927984D603F8D7BF98FF486DF)

The scrolling lyrics widget only supports the 2 x 4 layout, as shown below.

**Figure 10** Scrolling lyric widget effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/781yxpeXRqmVLKT82qDGKA/en-us_image_0000002828669537.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=C44C2E441A80E2AB98A16A874CE5EEFEC161C157DD3CEFB54AD35BC295AD97F7)

For details about the **playback control** of the scrolling lyric widget, see the detailed development process of [Playback Control Widget](#playback-control-widget).

To implement the lyrics switching feature:

1. Update the scrolling lyric widget by referring to [Widget Data Initialization](#playback-control-widget).
2. When updating the scrolling lyric widget, you need to process lyric-related data. Based on the widget data initialization of the music playback control widget, add the getSongLyricsArray() method to obtain the lyric array lrcArray of the current song, and call the updateForm() method of FormUtils to update the widget.
  ```
  // src/main/ets/utils/FormUtils.ets
  public async updateMusicControlSingle(context: Context, formId: string) {
    let isPlay = AppStorage.get('isPlay') as boolean;
    let songItem: SongItem = AppStorage.get('currentSong') as SongItem;
    // ...
    let dynamicLrcStr = getSongLyricsArray(context, songItem);
    let formData = new FormControlData();
    formData.isPlay = isPlay;
    formData.formId = formId;
    // ...
    formData.lrcArray = dynamicLrcStr;
    // ...
    this.updateForm(formData.formId, formData);
  }
  ```
3. The widget page uses the page-level UI state to store the data received by the [LocalStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage) from the onAddForm() API. For details, see [Initializing Widget Data](#playback-control-widget). Use the status variable decorated by @LocalStorageProp to receive detailed information about the data type. The **key** value in the @LocalStorageProp(key) decorator must correspond to the **key** value of the data type. The **lrcArray** field is used to display lyrics. After a user taps a song to play, the time-synced lyrics will be displayed.
  ```
  @Entry(storageUpdateCall1)
  @Component
  struct DynamicLyrics {
    @LocalStorageProp('lrcArray') lrcArray: Array<string> =
      ['This is lyrics sample', 'This is lyrics sample', 'This is lyrics sample', 'This is lyrics sample'];
    @LocalStorageProp('formId') formId: string = '';
    @LocalStorageProp('isPlay') isPlay: boolean = false;
    // ...
  }
  ```
4. To achieve smooth switching between the previous and next lyrics, use the ForEach component to add or delete components and use [Component Transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component) to bind the transition attribute to each lyric Text component to implement the transition effect between lyrics.
  ```
  Column() {
    ForEach(this.lrcArray.slice(0, 2), (item: string, index: number) => {
      Text(item)
        .fontSize(index <= this.currentLyricIndex ? 16 : 13)
        .fontWeight(700)
        .fontColor(index <= this.currentLyricIndex ? Color.White : '#99FFFFFF')
        .lineHeight(30)
        .margin({ top: index === 0 ? 0 : 12 })
        .displayPriority(this.lrcArray.length - index)
        .transition(TransitionEffect.OPACITY.animation({ duration: 200, curve: Curve.Smooth,tempo:2 }))
    }, (item: string, index: number) => (item + index))
  }
  ```
  The final effect is as follows.
  **Figure 11** Final effect of scrolling lyrics
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/NLXGrxk1RHu7i-AP4JzhhQ/en-us_image_0000002800269654.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=8400FF193D1D3696927AA64E58AB6066A71562343F67903B6A13464820A15CDC)

**Adding a widget to the home screen**

The flowchart below shows the procedure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/CvM3q_3rReifzOVUbsF19w/en-us_image_0000002800109718.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=7871BCEE6148763DE63CD23896FF8AEA25105AAEA6B7EFF79EE9F843026839A3)

1. Configure widget data (**cardRealName**: widget name; **cardDimension**: widget type; **displayName**: widget display name; **description**: widget description; **url**: preview image) to develop the layout for adding a widget.
  ```
  @Component
  export struct MenuComp {
    // ...
    @State card: CardInfo = new CardInfo();
    @State cardInfos: CardInfo[] = [{
      cardRealName: 'PlayControlCard2x2',
      cardDimension: 2,
      displayName: 'app.string.widget_display_name_control',
      description: 'app.string.widget_desc_control',
      url: 'app.media.PlayControlCard2x2'
    },
      // ...
    ]
    // ...
  }
  ```
2. To add a widget to the home screen, use the [FormMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-formmenu) component. First, import the [AddFormMenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-formmenu#addformmenuitem) module and configure related parameters in AddFormMenuItem. In the options callback, obtain the information about whether the addition is successful and notify the user for better user perception. The interaction menu will be properly displayed after users tap a specified button in the app.
  ```
  import { AddFormMenuItem } from '@kit.ArkUI';
  // ...
  
    @Builder
    MyMenu() {
      Menu() {
        AddFormMenuItem(
          {
            bundleName: 'com.huawei.music.card', // Package Name
            abilityName: 'PhoneFormAbility', // Module Capability Name
            parameters: {
              'ohos.extra.param.key.form_dimension': this.card.cardDimension, // Card size, 1 represents 1*2 card, 2 represents 2*2 card, 3 represents 2*4 card, 4 represents 4*4 card, 7 represents 6*4 card, 6 represents 1*1 card
              'ohos.extra.param.key.form_name': this.card.cardRealName, // Card Name
              'ohos.extra.param.key.module_name': 'entry' // Module name to which the card belongs
            },
          },
          this.compId,
          {
            formBindingData: formBindingData.createFormBindingData({}),
            callback: (error, formId) => {
              hilog.info(0x3900, tag, `callback info: error = ${JSON.stringify(error)}, formId = ${formId}`);
              if (error?.code === 0) {
                this.getUIContext().getPromptAction().showToast({
                  message: $r('app.string.successfully_added_to_desktop'),
                  duration: 1000
                });
                this.isShow = false
              } else {
                this.getUIContext().getPromptAction().showToast({
                  message: $r('app.string.error_added_to_desktop'),
                  duration: 1000
                });
              }
            },
            style: {}
          }
        )
      }
    }
  ```
3. On the **Mine** tab page, users can tap **+** in the upper right corner to trigger the drop-down menu, and select **Add Desktop Widget**.
  ```
  build() {
    Column() {
      Text('+')
        .height(40)
        .fontSize(30)
        .textAlign(TextAlign.Center)
        .lineHeight(40)
        .fontWeight(300)
        .bindSheet($$this.isShow, this.SheetModal(), {
          detents: [600, SheetSize.MEDIUM, SheetSize.LARGE],
          backgroundColor: '#ededeb',
          dragBar: true,
          title: { title: $r('app.string.add_desktop_widget'), subtitle: "" },
          onDisappear: () => {
            this.isShow = false
          }
        })
    }
  ```
4. Configure the sheet.
  In the [sheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition), use the [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu) and [FormMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-formmenu) components to generate a list of available widget types. Obtain all widget preview images based on the information configured in the prerequisites. Use the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) mode to provide different widget preview images for users. Bind the [bindContextMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindcontextmenu8) attribute to each preview image. The preview image can be added to the home screen after being touched and held.
  They can also tap **Add to home screen** at the bottom of the sheet to implement the same effect.
  ```
  @Builder
  SheetModal() {
    Column() {
      // ...
  
      Button($r('app.string.long_pressc_btn'))
        .fontSize(16)
        .width(328)
        .height(40)
        .bindContextMenu(this.MyMenu(), ResponseType.LongPress, {
          placement: Placement.TopLeft
        })
    }
    .alignItems(HorizontalAlign.Center)
    .width('100%')
    .height('100%')
  }
  ```
  The effect is shown below.
  **Figure 12** Adding a widget to the home screen
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/Cv4KDxQ4SFyqYlDHHiwK-w/en-us_image_0000002828549611.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B232808CC1D29976575ED49CF1BB1FB384C0E7F059725E9E1326BCF225B4369)

#### Interactive Widget

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/hkWTkONNSnetpHEDSpB1rQ/en-us_image_0000002828669539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CD9AAB2C2A120A9D5B5CBA25C2D627ACACB567F9E19257BB8B68D02B3E19935)/

How to Implement

1. When a common widget is tapped to play, the overflow API in **onFormEvent()** of **FormExtensionAbility** will be triggered.
  ```
  onFormEvent(formId: string, message: string) {
    // Called when a specified message event defined by the form provider is triggered.
    let shortMessage: string = JSON.parse(message)['message'];
    hilog.info(0x0000, TAG, 'onFormEvent');
    if (shortMessage === 'requestOverFlow') {
      this.trigger3DLiveRequest(formId);
    }
  }
  ```
  The overflow API is requested as follows:
  ```
  private trigger3DLiveRequest(formId: string) {
    formProvider.getFormRect(formId).then((data: formInfo.Rect) => {
      let cardWidth = data.width * CommonConstants.LIVE_CARD_RATIO;
      let cardHeight = data.height * CommonConstants.LIVE_CARD_RATIO;
      let leftOffset = (data.width - cardWidth) / 2;
      let topOffset = (data.height - cardHeight) / 2;
      formProvider.requestOverflow(formId, {
        area: {
          left: leftOffset,
          top: topOffset,
          width: cardWidth,
          height: cardHeight
        },
        duration: 3500
      }).then(() => {
        hilog.info(0x0000, TAG, 'requestOverflow result succeed');
      }).catch((error: BusinessError) => {
        hilog.error(0x0000, TAG, `requestOverflow catch error, code: ${error.code}, message: ${error.message}`)
      })
    }).catch((error: BusinessError) => {
      hilog.error(0x0000, TAG, `getFormRect catch error, code: ${error.code}, message: ${error.message}`)
    })
    return;
  }
  ```
2. Configure the UI file for the activated widget and set the background image in **LiveFormExtensionAbility**.
  ```
  export default class UIExtensionAbility extends LiveFormExtensionAbility {
    async onLiveFormCreate(liveFormInfo: LiveFormInfo, session: UIExtensionContentSession) {
      hilog.info(0x0000, TAG, `onLiveFormCreate, liveformInfo: ${JSON.stringify(liveFormInfo)}`);
  
      let storage: LocalStorage = new LocalStorage();
      storage.setOrCreate('context', this.context);
  
      let formId: string = liveFormInfo.formId;
      AppStorage.setOrCreate('formId', formId);
      storage.setOrCreate('formId', formId);
  
      let formRect: formInfo.Rect = liveFormInfo.rect;
      storage.setOrCreate('formRect', formRect);
  
      let borderRadius: number = liveFormInfo.borderRadius;
      storage.setOrCreate('radius', borderRadius);
  
      try {
        session.loadContent('uiextensionability/pages/Index', storage);
      } catch (error) {
        hilog.error(0x0000, TAG, `loadContent catch error, code: ${error.code}, message: ${error.message}`)
      }
  
      let songRdbHelper = SongRdbHelper.getInstance(this.context);
      let initSongs: Array<SongItem> = await songRdbHelper.queryAllSongs();
      if (initSongs.length <= 0) {
        initSongs = getSongListData(this.context);
        songRdbHelper.insertSongs(initSongs);
      }
      AppStorage.setOrCreate('songList', initSongs);
      let currentSong = await PreferencesUtil.getInstance().getCurrentSong(this.context);
      if (!currentSong) {
        currentSong = initSongs[0];
        PreferencesUtil.getInstance().putCurrentSong(this.context, currentSong);
      }
      AppStorage.setOrCreate('currentSong', currentSong);
    }
  
    onLiveFormDestroy(liveFormInfo: LiveFormInfo): void {
      hilog.info(0x0000, TAG, `onLiveFormDestroy, liveFormInfo: ${JSON.stringify(liveFormInfo)}`);
    }
  }
  ```
  The background image is used to cover the layout of the common widget and redraw the activated widget.
3. Draw the same UI layout as that of the common widget for the activated widget, and render the overflow animation.
  ```
  build() {
    Stack({ alignContent: Alignment.BottomStart }) {
      RelativeContainer() {
        // ...
      }
      .height(this.formHeight)
      .width(this.formWidth)
      .borderRadius(this.formRadius)
      .padding(12)
      .linearGradient({
        direction: GradientDirection.Bottom,
        repeating: false,
        colors: [[`#ff${this.imageColorHex}`, 0.0], [`#ff${this.imageColorHex}`, 0.5],
          [`#ff${this.imageColorHex}`, 1.0]]
      })
      .margin({
        left: this.formLeft,
        bottom: this.formBottom
      })
  
      Stack({ alignContent: Alignment.Center }) {
        Image($r('app.media.blackVinyl'))
          .height(88)
          .width(88)
  
        Button()
          .backgroundImage(this.currentSong.label)
          .backgroundImageSize(ImageSize.Cover)
          .height(58)
          .width(58)
          .backgroundColor($r('sys.color.titlebar_icon_background_color'))
      }
      .alignRules(CoverAlignRules)
      .margin({
        left: CommonConstants.ANIMATE_COMPONENT_LEFT,
        bottom: CommonConstants.ANIMATE_COMPONENT_BOTTOM
      })
      .scale({
        x: this.columnScale,
        y: this.columnScale
      })
      .translate({
        x: this.columnTranslate,
        y: this.rowTranslate
      })
      .rotate({
        x: 0,
        y: 0,
        z: 1,
        angle: this.rotateAngle
      })
      .onAppear(() => {
        this.runEnlargeAnimation();
      })
    }
    .width('100%')
    .height('100%')
  }
  ```

#### Recommendation Widget

The recommendation widget has two types of layout: 1 x 2 and 2 x 4, as shown in the following figure.

**Figure 13** Playlist recommendation widget effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/Ie8SQSYXQRudZ1IcXB4twg/en-us_image_0000002800269656.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=31D5162D612CAB97E69390EB3500B47E22C92916585FB6293B539A6EE1134DBF)

How to Implement

1. Update the widget image.
  The recommendation cover image is an online image. To load this online image, you must declare the ohos.permission.INTERNET permission. During widget preview, network images are downloaded and updated to the widget. For details, see [Updating Local and Online Images in the Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-image-update).
  1. In the **onAddForm()** method of **EntryFormAbility**, call the **updateRecommendedCard()** method of FormUtils to update the widget. The sample code is as follows:
    ```
    export default class EntryFormAbility extends FormExtensionAbility {
      onAddForm(want: Want) {
        hilog.info(0x0000, TAG, 'onAddForm');
        if (want.parameters) {
          let formId = want.parameters['ohos.extra.param.key.form_identity'] as string;
          let formName = want.parameters['ohos.extra.param.key.form_name'] as string;
          // ...
    
          if (formName === 'RecommendedMusic1x2' || formName === 'RecommendedMusic2x4') {
            FormUtils.updateRecommendedCard(this.context, formInfo.formId, IMAGE_URL1);
          }
        }
        return formBindingData.createFormBindingData('');
      }
    
      // ...
    }
    ```
  2. Download an online image using the **updateRecommendedCard()** method, add the image to the cache, and call the **updateForm()** method to update the widget.
    ```
    // src/main/ets/utils/FormUtils.ets
    class FormUtils {
      // ...
      public async updateRecommendedCard(context: Context, formId: string, imageUrl: string) {
        try {
          let tempDir = context.getApplicationContext().tempDir;
          let fileName = 'file' + Date.now();
          let tmpFile = tempDir + '/' + fileName + '.jpg';
          let httpRequest = http.createHttp();
          let data = await httpRequest.request(imageUrl);
          let imgMap: Record<string, number> = {};
    
          class FormDataClass {
            imgBg: string = fileName;
            formImages: Record<string, number> = imgMap;
            isLoaded: boolean = true;
            imageColorHex: string = '';
          }
    
          if (data.responseCode === http.ResponseCode.OK) {
            let imgFile = fileIo.openSync(tmpFile, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
            imgMap[fileName] = imgFile.fd;
            try {
              let imageBuffer: ArrayBuffer = data.result as ArrayBuffer;
              let writeLen: number = fileIo.writeSync(imgFile.fd, imageBuffer);
              let imageDealData = await ImageUtils.getImageDealDataByArr(imageBuffer);
              Logger.info(TAG, `write data to file succeed and size is: ${writeLen}`);
              Logger.info(TAG, `ArkTSCard download complete: ${tmpFile}`);
              let formData = new FormDataClass();
              formData.imageColorHex = imageDealData.imageColorHex;
              this.updateForm(formId, formData);
            } catch (err) {
              Logger.error(TAG, `write data to file failed with error: ${JSON.stringify(err)}`);
            } finally {
              fileIo.closeSync(imgFile);
              httpRequest.destroy();
            }
          } else {
            Logger.error(TAG, `ArkTSCard download task failed`);
          }
        } catch (err) {
          let error = err as BusinessError;
          Logger.error(TAG, `updateRecommendedCard err, code: ${error.code}, mesage: ${error.message}`);
        }
      }
    
    
      // ...
    }
    ```
  3. The **Image** component loads the cached image through the input parameter **memory://fileName**.
    ```
    // src/main/ets/widget/pages/RecommendedMusic2x4.ets
    @Entry(storageUpdateCall2)
    @Component
    struct RecommendedMusic2x4 {
      readonly ABILITY_NAME: string = 'EntryAbility';
      readonly ACTION_TYPE: string = 'router';
      @LocalStorageProp('imgBg') imgBg: ResourceStr = '';
      @LocalStorageProp('isLoaded') isLoaded: boolean = false;
      // ...
    
      build() {
        FormLink({
          action: this.ACTION_TYPE,
          abilityName: this.ABILITY_NAME,
        }) {
          Row() {
            Image(this.isLoaded ? `memory://${this.imgBg}` : $r('app.media.ic_avatar16'))
              .height('100%')
              .borderRadius(10)
              .layoutWeight(1)
              .margin({ right: 6 })
            // ...
          }
          // ...
        }
      }
    }
    ```
  If the image loaded by the widget is too large, the white screen may occur. It is recommended that the size of the image loaded by the widget be less than or equal to 2 MB. Before loading the image, you need to check whether the image is too large. If the image is too large, you can compress the image. For details about how to compress images, see the FAQ: [How do I compress an image to a size lower than a specified limit?](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-image-16).
2. Implement widget redirection.
  The following uses a 2 x 4 widget as an example. The recommendation widget is designed as a static widget and uses the [FormLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-formlink) component for redirection. There are three redirection scenarios:
  - Tapping My Favorites to go to the favorites page
  - Tapping Hot Playlists to go to the hot playlist page
  - Tapping other areas on the widget to start the app
  1. Use the **FormLink** component to bind the router event for the widget.
    ```
    // src/main/ets/widget/pages/RecommendedMusic2x4.ets
    @Entry(storageUpdateCall2)
    @Component
    struct RecommendedMusic2x4 {
      readonly ABILITY_NAME: string = 'EntryAbility';
      readonly ACTION_TYPE: string = 'router';
      // ...
    
      build() {
        FormLink({
          action: this.ACTION_TYPE,
          abilityName: this.ABILITY_NAME,
        }) {
          Row() {
            Image(this.isLoaded ? `memory://${this.imgBg}` : $r('app.media.ic_avatar16'))
              // ...
            Column() {
              FormLink({
                action: this.ACTION_TYPE,
                abilityName: this.ABILITY_NAME,
                params: {
                  type: RouterType.COLLECTED
                }
              }) {
                Column() {
                  Text($r('app.string.my_collect'))
                    // ...
                  Text('Favorite songs')
                    // ...
                }
                // ...
              }
    
              FormLink({
                action: this.ACTION_TYPE,
                abilityName: this.ABILITY_NAME,
                params: {
                  type: RouterType.PLAYLISTS
                }
              }) {
                Column() {
                  Text($r('app.string.hot_playlists'))
                    // ...
                  Text('Hot playlists')
                    // ...
                }
                // ...
              }
            }
            .layoutWeight(1)
            .margin({ left: 6 })
          }
          // ...
        }
      }
    }
    ```
  2. Process the redirection event in the EntryAbility lifecycle.
    After you use the router event to start the app, the **onCreate** and **onNewWant** methods of EntryAbility on the app side will receive the preceding three redirection scenario events and their parameters. The **type** parameter is added to distinguish between events, enabling apps to process services based on the event type. The outermost **FormLink** is only used to start the app and no further action is required. The favorites page redirection and hot playlist redirection will be described later. The sample code is as follows:
    ```
    // src/main/ets/entryability/EntryAbility.ets
    export default class EntryAbility extends UIAbility {
      // ...
      onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
        // ...
        this.handleParams(want);
        // ...
      }
    
    
      onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam): void {
        this.handleParams(want);
      }
    
    
      handleParams(want: Want) {
        Logger.info(TAG, 'handleParams');
        if (want?.parameters?.params) {
          let params: Record<string, Object> = JSON.parse(want.parameters.params as string);
          let type = params.type as string;
          // ...
          if (type === RouterType.PLAYLISTS) {
            AppStorage.setOrCreate('isToHotPlaylist', true);
          }
    
          if (type === RouterType.COLLECTED) {
            AppStorage.setOrCreate('mainTabIndex', 1);
            AppStorage.setOrCreate('isShowPlay', false);
          }
        }
      }
    
    
      // ...
    }
    ```
  3. In MainPage, navigate to the favorites page and hot playlist page based on the parameters.
    In a music app, **My Favorites** is a tab on the home page. You can switch pages by updating the value of **mainTabIndex** in **AppStorage**, where **1** indicates the **My Favorites** tab. On the home page, @StorageLink is used to listen for the change of **mainTabIndex** to implement page switching.
    ```
    // src/main/ets/pages/MainPage.ets
    @Entry
    @Component
    struct MainPage {
      @StorageLink('mainTabIndex') currentIndex: number = 0;
      @Provide('pageStack') pageStack: NavPathStack = new NavPathStack();
      // ...
      build() {
        Navigation(this.pageStack) {
          Column() {
            Tabs({ index: this.currentIndex, barPosition: BarPosition.End }) {
              TabContent() {
                RecommendedMusic()
              }
    
              TabContent() {
                CollectedMusic()
              }
            }
            // ...
            .onChange((index) => {
              this.currentIndex = index;
            })
    
            // ...
          }
          .padding({
            top: AppStorage.get<number>('statusBarHeight') ?? 0,
            bottom: AppStorage.get<number>('naviIndicatorHeight') ?? 0
          })
          .backgroundColor('#F1F3F5')
    
        }
        .hideTitleBar(true)
        .navDestination(this.PageMap)
        .mode(NavigationMode.Stack)
      }
    }
    ```
    After a user taps **Hot Playlists** on the widget, the app will be started and redirected from the home page to the hot playlist page. In this process, if the **isToPlaylists** parameter of the **onPageShow** callback function in MainPage is set to **true**, the **pageStack.pushPathByName()** method will be used for hot playlist page redirection. The sample code is as follows:
    ```
    // src/main/ets/pages/MainPage.ets
    @Entry
    @Component
    struct MainPage {
      @StorageLink('mainTabIndex') currentIndex: number = 0;
      @Provide('pageStack') pageStack: NavPathStack = new NavPathStack();
      @StorageLink('isToHotPlaylist') isToHotPlaylist: boolean = false;
      // ...
    
      @Builder
      PageMap(name: string) {
        if (name === 'Playlists') {
          HotPlaylist()
        }
      }
    
      onPageShow(): void {
        if (this.isToHotPlaylist) {
          this.isToHotPlaylist = false;
          // ...
          if (stackIndexArray.length > 0 && stackIndexArray[stackIndexArray.length-1] === 'Playlists') {
            this.pageStack.replacePathByName('Playlists', this.playlistsTitle);
          } else {
            this.pageStack.pushPathByName('Playlists', this.playlistsTitle);
          }
        }
      }
    
      build() {
        Navigation(this.pageStack) {
          // ...
        }
        .hideTitleBar(true)
        .navDestination(this.PageMap)
        .mode(NavigationMode.Stack)
      }
    }
    ```
  When the app is started multiple times through the widget for page routing, the same page in the page stack may appear multiple times, requiring multiple return operations. To avoid this problem, you need to optimize the page redirection logic. For details, see [the corresponding troubleshooting method](#after-a-service-widget-is-tapped-repeatedly-to-start-a-specific-app-page-multiple-pages-exist-in-the-route-stack-resulting-in-multiple-returns-to-go-back-to-the-previous-page).
  The following figure shows the redirection effect.
  **Figure 14** Redirection effect after clicking the widget
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/zT7jmTSsS-mTQYcLHdKK6A/en-us_image_0000002800109720.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC4991937AAD675630FD3BB59AA2A4B687B4A0DF4CCCF9CDCB9AC93CD5911F9A)

#### Heartbeat Lyrics Widget

This section describes two core functionalities of the heartbeat lyrics widget: lyrics widget data update and immersive widget design. You can perform interval-based update for the lyrics widget data, and set the background color and image to enhance visual experience for the immersive widget design.

How to Implement

1. Update the lyrics widget data.
  In this example, the lyrics widget is updated in a scheduled manner. In the **form_config** file, if the **updateEnabled** parameter is set to **true**, periodical update is supported (including both interval-based update and time-specific update). If the **updateDuration** parameter is set to **1**, the widget is updated every 30 minutes. The parameter configuration is as follows:
  ```
  // src/main/resources/base/profile/form_config.json
  {
    "forms": [
      // ...
      {
        "name": "LyricsCard",
        // ...
        "updateDuration": 1,
        "defaultDimension": "2*4",
        "supportDimensions": [
          "2*4",
          "4*4"
        ]
      }
    ]
  }
  ```
  Then, update the widget data in the **onUpdateForm** callback method of **EntryFormAbility**. The **onUpdateForm()** method contains only the **formId** parameter, and three types of widgets (playback control, recommendation, and lyrics) are involved, therefore, you need to query the database based on **formId** to obtain the detailed widget information. If the **formName** of the widget is "LyricsCard", update the widget data. The sample code is as follows:
  ```
  export default class EntryFormAbility extends FormExtensionAbility {
    // ...
  
    onUpdateForm(formId: string) {
      // ...
      FormRdbHelper.getInstance(this.context)
        .queryFormById(formId)
        .then((formInfo) => {
          // ...
          if (formInfo.formName === 'LyricsCard') {
            FormUtils.updateLyricsCard(this.context, formInfo.formId);
          }
          // ...
        });
    }
    // ...
  }
  ```
  ```
  // src/main/ets/utils/FormUtils.ets
  class FormUtils {
    // ...
    public async updateLyricsCard(context: Context, formId: string) {
      let songData = getRandomLyrics(context);
      let songItem: SongItem = songData.songItem as SongItem;
      let imageDealData = await ImageUtils.getImageDealData(context, songItem.label);
  
      class CardUpdateData {
        lrcArray: Array<string> = songData.randomLrcStr as Array<string>;
        formId: string = formId;
        singer: string = songItem.singer;
        title: string = songItem.title;
        songId: string = songItem.id;
        musicCover: Resource = songItem.label;
        imageColor = imageDealData.imageColor;
      }
  
      this.updateForm(formId, new CardUpdateData());
    }
    // ...
  }
  ```
2. Implement an immersive widget.
  Use the **Stack** component to implement stack layout, use the song cover as the background image, and set the image size to '200%', opacity to 0.5, and blur to 100, which can be adjusted as required. In addition, use the image color of the song cover as the background color of the widget. For details about how to obtain the image color, see [Playback Control Widget](#playback-control-widget). The sample code is as follows:
  ```
  // src/main/ets/widget/pages/LyricsCard.ets
  @Entry(storageUpdateCall1)
  @Component
  struct LyricsCard {
    @LocalStorageProp('musicCover') musicCover: Resource = $r('app.media.ic_dream');
    @LocalStorageProp('imageColor') imageColor: string = 'rgba(76, 72, 68, 1)';
    // ...
    build() {
      FormLink({
        action: FormCarAction.ROUTER,
        abilityName: ENTRY_ABILITY,
        params: {
          songId: this.songId,
          type: RouterType.LYRICS
        }
      }) {
        Stack() {
          Image(this.musicCover)
            .height('200%')
            .width('200%')
            .objectFit(ImageFit.Cover)
            .opacity(0.5)
            .blur(100)
  
          Column() {
            // ...
          }
          // ...
        }
        .backgroundColor(this.imageColor)
      }
    }
  }
  ```
  Below is how the component looks with the spherical effect applied.
  **Figure 15** Heartbeat lyric widget effect
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/a3UOI1y3Ree0mhKG8o8ugQ/en-us_image_0000002828549613.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE9DBCD9E5065431CDB071CA8E39C4EE2EF28C9FFE53ED8B88BBA4DAA739161D)

#### Common Issues

#### After a service widget is tapped repeatedly to start a specific app page, multiple pages exist in the route stack, resulting in multiple returns to go back to the previous page.

After an app receives the corresponding router redirection event, you need to check whether the target page is at the top of the stack. If it is, replace it with the current page, otherwise, push the current page to the stack. The following uses the Navigation route page as an example:

```
let stackIndexArray = this.pageStack.getAllPathName();
if (stackIndexArray.length > 0 && stackIndexArray[stackIndexArray.length-1] === 'Playlists') {
  this.pageStack.replacePathByName('Playlists', this.playlistsTitle);
} else {
  this.pageStack.pushPathByName('Playlists', this.playlistsTitle);
}
```

#### After the phone is restarted or unlocked, the widget image disappears and a white screen occurs.

This problem may be caused by the large size of the image loaded in the service widget. Before loading the image, you need to check whether the image size is too large. If the image size is too large, you can compress the image. For details about how to compress images, see FAQ: [How do I compress an image to a size lower than a specified limit?](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-image-16). For details about the restrictions on the specifications for loading widget images, see [Updating Local and Online Images in the Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-image-update).

#### After the phone is restarted, the widget data reverts to the default content.

The widget framework is restarted using the return value of the **onAddForm()** method. If the data updated using **updateForm()** before the app is restarted is different from that using **onAddForm()**, data inconsistency may occur, therefore, you should store the widget data persistently. For example, use the RDB to store the latest widget data, obtain it in the **onAddForm()** lifecycle callback of **FormExtensionAbility**, and update the widget via the **updateForm()** method.

#### The temp directories obtained in the widget lifecycle and UIAbility lifecycle are different, which need to be obtained separately and cannot be stored for both ends to use.

When a widget is updated, the image is stored in the **temp** path obtained from the context of the UIAbility, which differs from the **temp** path of **FormExtensionAbility** initiated during widget creation. If you directly obtain the data from the database to update the widget, the image cannot be loaded. Therefore, after obtaining the latest widget data from the database in **FormExtensionAbility**, you need to go to the **temp** path of **FormExtensionAbility** to open the local or online image, acquire the corresponding file descriptor, and then bind and update the data.

#### How do I locate widget rendering issues?

You can view logs in DevEco Studio, and select **com.ohos.formrenderservice** to check the error message in the error log.

#### Sample Code

- Implementing Music Widget Using Form Kit

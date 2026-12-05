---
title: "Video and Music Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples1-0000001957369849
fileName: responsive-design-examples1-0000001957369849
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2025-11-04 01:57:16"
---
# Video and Music Applications

Applications or service scenarios such as long videos, short videos, live streaming, and music are common. These applications or scenarios center around an immersive video playback and interaction experience, and feature the following:

- A vast content library (one-stop shop for diverse video content)
- Immersive video playback experience (continuous stickiness)
- Simple information architecture and flat hierarchy (applicable to special design optimization)
- Quick gesture interaction, easy to learn, and immersive experience (operation flow)
- Creator-viewer engagement (social factors)
- Service expansion: multi-party live streaming and video product promotion (business opportunities)

#### Long Video

#### Immersive Ad

It is common for video applications to place ad content at the top of the home page. In audio and video scenarios, immersive ad images can be used to achieve better immersive experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095703.86144131311905236377638947140247:50001231000000:2800:AA4AB7FC6FE1CD6B252C7E6A9206EA79AF252168AACA5B5D40601B26ED6AD912.png)

#### Adaptive Ad Card

Using card-style ad images with an extended layout on wide-screen devices is recommended. The cards should transform according to the physical dimensions of the device, with the image content automatically cropped to adapt to the layout. Ensure that the card-style ad image is displayed properly on multiple devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095704.08839361151889236814610350566543:50001231000000:2800:9CFC4AF5925EE0840290D600C484AD7947F48E6479E26F83A7D2B40C819A552A.png)

In addition to adaptive transformation of the ad card, the card layout can be innovated based on the physical size of the device.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095704.14168422617786167694887366258055:50001231000000:2800:E013591A265C13E8B59DC332B810A60E9E76E762D7D341CED06ACC91B9FAA3BC.png)

For details about the development guide of this scenario, see [Home Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#section109591922155720).

#### Scalable Grid Card

Generally, there are grid cards on the home page of a video application. Three columns of cards are recommended for foldable devices and tablets in portrait mode, and five columns of cards are recommended for tablets in landscape mode. To meet the requirements of different user groups for the card size and browsing efficiency, it is recommended that the grid or waterflow layout support the adjustment of the number of card columns by using pinch-to-zoom gestures.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095705.61775076484314206712537118515090:50001231000000:2800:041D289C7C40A3536FC680D441A87361A71A4B57E2ED94FF9E42CA7033BE0652.png)

For details about the development guide of this scenario, see [Home Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#section109591922155720).

#### Press and Hold to Preview

After touching and holding a video card, users can preview the video content and the shortcut menus is provided based on the video content. The menu content can be customized after touching and holding based on application service requirements.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095705.61452848617446651344378677284511:50001231000000:2800:FDD296F224F570DDEC9D0F354F14E80C33F4E83D46748C0BB8C0CE6E9FB9875C.png)

For details about the development guide of this scenario, see [Home Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#section109591922155720).

#### Shallow Search

During in-application search, it is recommended that the content on the original page and the level of the search page be not switched. The search box changes accordingly to provide a lighter search experience. In addition, the search recommendation page and search result page are displayed in a large area on a wide-screen device, improving search efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095705.05057331339706714076868066901956:50001231000000:2800:4757F7A36123021DA655CCA7038D6818E70193B9F65E365351B5A660C00951FE.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095705.26453833369725313746903850972777:50001231000000:2800:61BE2BC3035B7345BC6D14B6248746A8E373C769AFCDFD6446CAA5E6841E484F.png)

For details about the development guide of this scenario, see [Search Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#section1932711221013).

#### Review While Watching

When watching a video, users often need to view comments at the same time. On foldable devices, users can vertically drag the comment section's divider to expand its height, maximizing the display area for comments. On tablets in landscape mode, the comment panel defaults to the right side, where dragging leftwards adjusts its width to allocate more space to comment sections. PCs enable free window resizing, with the video player and comment sections dynamically repositioning through adaptive layout as window size changes.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095705.73808976785652318310690970158550:50001231000000:2800:922E9F6483F940542A8A1AADED2EDEA90637977168C3B9958FB7893CBA811A5C.png)

For details about the development guide of this scenario, see [Video Details Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#section9259381113).

#### Immersive Full-screen Playback

When a video is played in full-screen mode, if there are black borders on the top and bottom of the video, the on-screen comments are displayed only in the black border area on the top. If there are no black borders on the top and bottom of the video, avoid displaying too many on-screen comments. It is recommended that the immersive window style be used when videos are played on PCs.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095706.09084567559019190605235069445162:50001231000000:2800:ED34BA6CB801BBEFF7B0286DFE55679E01CF2338B19CCF369BDC830F536F192B.png)

When a video is played in full-screen mode, temporary operation content is displayed on the side or bottom panel when users tap an episode or zoom in.

On a smartphone in landscape mode, a folded-state foldable device in landscape mode, a tablet, or a device with a larger screen, the side panel is triggered from the right side of the screen. When the foldable device is unfolded, the bottom panel is triggered from the bottom of the screen. The experience in the unfolded state is consistent with that in the semi-folded state.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095706.32869106339087304062220413547138:50001231000000:2800:E237B1E66EB9A542255EAEE1910B9550BC9A27456389CA5902C208119C50E4BA.png)

On a device with a square-sized screen such as a foldable device in unfolded state, the video image does not rotate when the full-screen playback button is clicked.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095706.66931542983189309932301495828118:50001231000000:2800:34DB6D72F8E1DE47052F70341DD0F46AED3B35399C312752DC3AEC55CA4B8699.png)

#### Video Playback on Foldable Devices in Semi-Folded State

On a foldable device in the unfolded state, if a user folds the device when playing a video in full-screen mode or on the video details page, the device automatically switches to the semi-folded state for immersive video playback.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095707.35852373440611267166070371963898:50001231000000:2800:678C6760A463FD9FB8F64CCE051B8839C4C020C3A92E2A627FC3D09936CF5613.png)

For details about the development guide of this scenario, see [Full-Screen Playback Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#section2899145416113).

#### Short Video

#### Review While Watching Using the Side Panel

Browsing short videos while reading comments is a common operation. On wide-screen devices, a side panel can provide a better review-while-watching experience for users.

Display short videos in full screen by default on smartphones and foldable devices. After users tap the comment button, the comment panel is displayed at the bottom or side. Display short video comments directly on tablets and PCs to take advantage of the wide screens.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095707.86594474339626521981845367071540:50001231000000:2800:9EB2A272A1EA79098B4812D2DB880E2EA78A6D7600427324E4EE6D4424D93B81.png)

On a smartphone or foldable device, tap the comment button to expand the comment panel.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095707.77875638962162748904682983889188:50001231000000:2800:3E3F3398DE758D306B0404ED7DEED1E25287C64B033186F1C7ED3347D0615321.png)

When viewing a short video in landscape mode, tap to view comments.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095708.39679343727971758506427687176461:50001231000000:2800:79AF0E50748798C7B7D4E135A5E08C4C0D312FE56D1230D534576400A8DDE243.png)

When both short videos and comments are displayed, it is recommended that swiping up to switch between short videos be supported.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095709.64179235224289088896379325418935:50001231000000:2800:5150043DCD65CD896A8B1B4618183EEF0DBCEABBCFC9E65FC69AD90CDF156C12.png)

For details about the development guide of this scenario, see [Comment Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-short-video-app#section093743919159).

#### Personal Details on the Side Panel

The personal details page can also be displayed on the side panel, providing quick video switching experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095709.14990933212618661374508264004085:50001231000000:2800:5B93524E5D6194E55917E3313FA6E806BBDF109B2432AC1B8B85238BFC176ADB.png)

Multi-device personal details page:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095709.77412544926477032647127690497194:50001231000000:2800:284081848D0354A05F187E0BF53DBC264B62952DBFFE20532C681DE337880DF6.png)

For details about the development guide of this scenario, see [Personal Works Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-short-video-app#section1911216483325).

#### Shortcut Gestures on the Side Panel

On the video playback page that is displayed by tapping the grid waterflow page, a global swiping gesture may be provided to help the user implement a shallower browsing and filtering experience.

- Swipe right on the screen to display the left side panel. The previous grid waterflow is displayed and the user can switch to another video.
- Swipe left on the screen to display the right side panel. The personal details page of the next level is displayed and the user can select other videos of the blogger to play.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095710.46941381028016600951767456073325:50001231000000:2800:9F3EC172819E9B0E2C9A181B8230DEE2445B8242C5B46CBCDD0262621A4F39AD.png)

Note that when dividing the shortcut gesture hotspot for an application, the back gesture hotspot of the global system should be avoided.

The hotspot width of the system back gesture on both sides of the screen is 16 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095710.70032426565492135402946971488693:50001231000000:2800:B0555A74E7E81A286653754DE0C860B260BF5415B603FAFF49FBD6455FEAE0AF.png)

Multi-device grid waterflow page:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095710.13210522950331255172323599624224:50001231000000:2800:317F968C0D48BB55A4211917709EE3AE0923FBE24275C7E530E2251684D99099.png)

#### PiP Experience

It is recommended that the PiP capability be supported so that users can continue to watch videos in the floating window while browsing other content.

- Method 1: Touch the PiP button on the video playback page to enable the floating window.
- Method 2: Touch the back button or use the global back gesture to return to the previous page and enable the floating window.
- When using PiP for the first time, you are advised to directly invoke the authorization pop-up window to guide the user to enable the PiP permission.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095711.91785320267441576013579490984051:50001231000000:2800:535FFFD88795C96F14A31727484736473D8EC53DACEF07405D67D945DD3EB2AE.png)

#### Semi-Modal Window Sharing

When performing shortcut operations such as sharing in an application, you can use the semi-modal components of the system to implement lighter sharing experience and avoid multiple page redirections, and also can directly call the sharing capability provided by the system.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095711.51443029933095444847052253682623:50001231000000:2800:7061DCBCCEEF14597B4D0A8702CA57FD61BEA1E3AF7FE5E2BB2E9F125F44FF26.png)

#### Short Video Playback on Foldable Devices in Semi-Folded State

In short video scenarios, the application needs to adapt to the semi-folded state of foldable devices. The short video content and related text information are displayed on the upper half screen, and the operation functions are displayed on the lower half screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095712.86494621917158191638692351018893:50001231000000:2800:A46CE1B894D30B2028BF03662030FEDC17002B82622C9FFA62C090B801177757.png)

#### Music/Audiobook

#### Immersive Ad

For music and audiobook applications (such as concert hall pages), the top immersive ad experience should be preserved on smartphones and foldable devices, while adapting to an innovative card-based layout optimized for tablets and wider-screen devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095712.99763721507892274941988681066603:50001231000000:2800:85E158C76C0072CF5FB25DC4ADD64737C3F8D6B9A9EDA11E94190638F5862585.png)

#### Shallow Search

The search page, a key UI in music and audiobook applications, should display in full-screen mode on bar phones and foldable devices. On tablets, present the recommended content in full-screen while implementing a shallow-level window beneath the search bar.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095713.26615273326720493019769805190515:50001231000000:2800:E4385BDC814D81D15135210BD7C88CE3E11E96D7D766FF5DBCD4531CF3C805C3.png)

The search results are listed in a single column on bar phones, and in two columns on foldable devices, tablets, and wider-screen devices. This way allows for the display of more information, enhancing users' efficiency in obtaining information.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095713.76361050103990099130558761782801:50001231000000:2800:86D3730720DC00973CF4180DA406365C9EAF24F5945E8EF0D4FEC4616103EFBF.png)

#### Left-Right Layout for Playback Pages

On foldable devices, tablets, and devices with wider screens, the playback pages are implemented using the left-right layout, with the album cover and playback button on the left and the lyrics (or audio content) on the right. This layout improves screen space efficiency, avoiding excessively large images or excessive whitespace.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095714.59795662531567001674457987032435:50001231000000:2800:CDB4BF2BB7F1AA7C556B96EECBA4B897C538A74325BDADBC0AB29DAB053EEBBB.png)

#### Shallow Window List

In the scenario of switching songs on the playback page, a semi-modal list can be used on bar phones while a semi-modal window can be invoked on foldable devices, tablets, and other wider-screen devices, delivering a more lightweight song-switching experience and avoiding large-scale page redirection.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095714.71581084555714190989528085743692:50001231000000:2800:B04882A3F3661965F140C0CD675C892609C5B807E091EB345C47176F89AE4153.png)

#### Leaderboard Page

The leaderboard can be displayed in a single column on bar phones and in two columns using the repetition layout on foldable phones, tablets, and devices with wider screens. This way allows for the display of more information on wider screens, enhancing users' efficiency in obtaining information.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095715.25137313553969580151777346534318:50001231000000:2800:4F99B373CA9953CCAB9DB1C07DED341D599B43D780150159604A814228BB827B.png)

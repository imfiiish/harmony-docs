---
title: "Basic Playback Controls"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control
fileName: basic-playback-control
lang: en
section: "Guides and API references > Guides > Media > AVSession Kit > Accessing Playback Control Self-Check > Checklist for Accessing Playback Control"
updated: "2026-12-02 11:47:53"
---
# Basic Playback Controls

#### Media Cover

**Self-check focus**: During playback, check whether the media cover is displayed in the media controller and whether the cover image is of high clarity.

An application provides a cover image ([AVMetadata.mediaImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avmetadata10)) for media content, such as a music album cover or video poster. If the aspect ratio or resolution of the media cover provided does not meet the requirements, it will be resized or cropped to fit, potentially leading to a loss of detail or blurriness, which in turn negatively affects user experience. For optimal performance, use the PixelMap to set **mediaImage**.

For music-related media, a square cover image with a 1:1 aspect ratio must be provided, with a recommended resolution of 800 px × 800 px (any larger images will be scaled down to this size for display), and the minimum resolution is 300 px × 300 px.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/aXtFcrU2R7yapeEbuyWwgA/en-us_image_0000002828669849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0941C011F9049855689CEDA15EB1AC4BFC3B739D990E96D510D75AB071AFBDA)

For video and other types of media, in addition to the square cover template with the recommended resolutions, both vertical and horizontal rectangular cover templates are supported.

For the vertical rectangular cover template, the aspect ratio should be 13:18, and any content with a smaller ratio will be scaled and cropped to fit this proportion.

For the horizontal rectangular cover template, the aspect ratio should be 16:9, and any content with a larger ratio will be scaled and cropped to fit this proportion.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/_0Ejqo4tT06ouT43d0JI5A/en-us_image_0000002800269964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=15D8564309B531B7911A4937C8FFB7160CD3F9A0F3321AD78F0D78C6627CA9DB)

#### Main Title

**Self-check focus**: During playback, check whether the main title is correctly displayed in the media controller.

The main title ([AVMetadata.title](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avmetadata10)) is used to display content names such as a song name and movie name. A live streaming application can also set a live streaming room name to display the media content that is being played to users. It is recommended that a short character string be used as the main title. If the title exceeds the display length, it will display by scrolling from the right to the left.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/KaFkD4luSDS_JpyasgPbgw/en-us_image_0000002800110028.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=37A98DA88AE438F4EEEC72FABD2DC3FAA271F00A8C81292CB0F49C813AD13E04)

#### Progress and Time

**Self-check focus**: During playback, check whether the progress bar is properly displayed in the media controller, is draggable, responds accurately to drag actions, and avoids issues like rebounding or trembling.

**Progress Display**

The media controller can display progress bars in three forms. To enhance user experience, applications should support the first type of progress bar whenever possible.

1. The first type includes a draggable progress bar. It is suitable for applications that support progress adjustment, provide the playback duration ([AVMetadata.duration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avmetadata10)) of the media content that is being played, and register for progress control ([seek](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onseek10)). Media Control displays the first type of progress bar, which is draggable.
2. The second type includes a non-draggable progress bar that advances automatically with time. It is suitable for applications that do not support progress adjustment, have not registered for progress control, but still provide the media playback duration. Media Control displays the second type of progress bar, which is not draggable but advances automatically with time.
3. The third type represents a non-functional progress bar. It is suitable for applications that do not support progress adjustment, cannot provide the playback duration (since they cannot obtain the media playback duration, for example, live streams), or have not registered for progress control. Media Control displays the third type of progress bar, indicating that the progress bar is not operational.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/NrtR33utSpelCAI-jRUhaw/en-us_image_0000002828549923.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=9420FAA5AD529A5D2ECD6A0FA4CFF8402FC46CFF6FF39A15EEFD11FB5B11DFF1)

**Progress Control**

The first type of progress bar allows users to adjust media playback progress via the media controller. To deliver consistent experience of progress adjustment, follow the following development guidelines:

1. Applications do not need to set the progress in real time through [AVPlaybackState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avplaybackstate10), and the media controller will automatically calculate the playback progress based on the information set by the applications. Applications only need to update **AVPlaybackState** when there are changes in playback status, progress, or speed.
  Examples:
  (1) An application sets the play or pause state and the current progress when it plays or pauses.
  (2) An application notifies the media controller of the final state and progress after users adjust the progress bar in the media controller (in this case, the application receives a callback) or within the application.
  (3) An application sets the start progress when the actual playback starts. If the playback has a buffering state, the playback state can be reported as [PLAYBACK_STATE_BUFFERING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#playbackstate10) to instruct Media Control to display the playback state but not progress advancement.
2. VIP/Ad progress processing
  - Trial listening or viewing supported
    a. An application sets the trial duration, not the full song length. If only the trial duration is set, when users trigger progress control in the media controller, the application receives the relative timestamp within the trial duration, rather than the absolute timestamp within the total duration. The application should calculate the absolute timestamp from the song's start for actual response processing.
    b. If an application sets the total song length but requires the system to support the trial segment, the application should report the start position of the progress when the playback starts, and report the end position when the seek command exceeds the trial segment. In the latter case, the playback control progress of the system rebounds.
  - Trial listening or viewing not supported
    This scenario is treated the same as non-functional progress bars, following the third type of progress display.
  - Ads supported
    - Set the ad duration separately.
    - Set a new duration for the main content, to distinguish it from the ad.

#### Subtitle

**Self-check focus**: During playback, check whether the subtitle is correctly displayed in the media controller.

The subtitle provides auxiliary information of media content, for example, the artist's name for a song, the producer's details for a movie, or the episode selection information for a TV series or variety show. You can use [AVMetadata.subtitle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avmetadata10) or [AVMetadata.artist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avmetadata10) to set a subtitle.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/gQk2pKNkTLWLGEAEi5mstw/en-us_image_0000002828669851.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CF7749E6A519DF1F5D8B04A9D8F4F70437874FF66AFD7664362FB42D9098D3B)

#### Lyrics

**Self-check focus**: During playback, check whether lyrics are correctly displayed and accurately updated in the media controller in sync with the playback progress.

For song media content with lyrics, applications can choose to display the lyrics in the subtitle area. The lyric of the full track of the song that is being played is combined into a string based on the standard lyric format, for example, [00:25.44]xxx\r\n[00:26.44]xxx\r\n, and is set for the media controller through [AVMetadata.lyric](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avmetadata10). The media controller automatically refreshes the content in the subtitle area based on the progress. No extra operation is required for applications.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/VFG1KVcpS4a_09Q-rnEo8A/en-us_image_0000002800269966.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=A23B19F013CCCE7097123FD3A98F5EA7A1B25719AB427B6E9457CABC9DACABDE)

#### Special Media Source ID

**Self-check focus**: During playback, check whether tags like **AudioVivid** are displayed in the media controller.

Applications can provide resource tag information ([AVMetadata.displayTags](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avmetadata10)) of the media content that is being played to highlight the unique attributes of the media content. An example tag is **AudioVivid**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/-HUxVAnbQ-64fc-RqRbfuQ/en-us_image_0000002800110030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=761DB45F619E4AC0244A7E4992E7C3C40658B176FA1638DD7322799E1100919E)

#### Play/Pause

**Self-check focus**: During playback, touch the play/pause button in the media controller, and check whether the button takes effect and whether their status matches that in the application.

Applications must integrate the play/pause feature in the media controller. When an application receives a play/pause callback or users touch the play/pause button within the application, it must report the new playback status and progress.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/d4gm96s6TZCaOL-JIhDjSA/en-us_image_0000002828549925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFB0E20029A9F9D5BDDB204B4F772B995AE6C07EB121DE93C230343B8B948251)

#### Previous/Next

**Self-check focus**: During playback, touch the previous and next buttons in the media controller, and check whether the buttons take effect and whether the played content matches that in the application.

Applications can choose to integrate the previous/next feature in the media controller. When an application receives a previous/next callback or users touch the previous/next button within the application, it must report the new media information, playback status, and progress.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/nmcLecOBR2uQrC7TgWPt0A/en-us_image_0000002828669853.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6471C1D491ABCE0FC449390C3FA571E65BF5AAD013D64AA1E14380A18E0B144)

#### Disabled Button State

**Self-check focus**: During playback, check whether function buttons that are not supported by the application are disabled in the media controller. Follow the self-check table to integrate necessary control commands by application category to maintain a consistent user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/5hIvNSPmSxWQao7FKTw4aA/en-us_image_0000002800269968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=9765194EF9C9AB252DD24CD8AF75D4C2D28EC23DC42BA52E9BB6755B261BC309)

Applications can choose to register the supported playback control commands as required. For unregistered playback control commands, the corresponding buttons are disabled in the media controller, indicating that they are not supported by the application. For details, see [Handling Unsupported Control Commands](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-access-scene#handling-unsupported-control-commands).

#### Redirection

**Self-check focus**: During playback, touch the cover image in the media controller, and check whether it redirects to the current playback page of the application.

When users touch a playback control widget, they are redirected to a specific service page of the application, for example, a music/audiobook/video playback details page, a live room page, a news reading page, or a specific browser tab page. For details, see step 3 in [AVSession Provider - How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avsession-developer#how-to-develop).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/jGVciFRQSW-YFHoPot8xog/en-us_image_0000002800110032.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=06C609099A7D5BF4C69CFB5DE0A8571F5B5BF2CBF1D77332C86A93E1BC5E0AE8)

#### Favorites

**Self-check focus**: During playback, touch the favorite button in the media controller, and check whether the button takes effect and whether the status matches that in the application.

Music or audiobook applications that support the favorites/like feature can integrate with the favorite feature of the media controller, allowing users to favorite/unfavorite during playback through the media controller. After the integration, when the application receives a favorite/unfavorite callback from the media controller or users touch the favorite/unfavorite button within the application, the application should report the favorite/unfavorite status of the content being played, ensuring consistency between the application and the media controller. For details, see [Favoriting Media Assets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-access-scene#favoriting-media-assets).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/b7D2jJODTW-l62KowwJTnQ/en-us_image_0000002828549927.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB2EA39363A5A75F503C56F6165D856A6893A8CB1FB98E4BBCFD4E7FD330BE5D)

#### Loop Mode

**Self-check focus**: During playback, change the loop mode in the media controller, and check whether the operation takes effect.

Music and audiobook applications that support switching of the playback mode can integrate with the loop mode switching feature of the media controller.

Supported playback modes include sequential play, playlist loop, single loop, and shuffle play.

After the integration, when the application receives a callback for loop mode changes from the media controller or users change the loop mode within the application, it should report the new loop mode in the sequence defined in the application.

For example, if the current loop mode is playlist loop and the next mode set in the application is shuffle, the application should switch to shuffle mode and update the value of **LoopMode** in **AVPlaybackState** accordingly.

If the application supports a loop mode that is not included in the system's standard four modes, it should select one of the four standard modes for reporting.

For example, if the current mode is playlist loop and the next mode in the application is a special "heart" mode, the application could report this as shuffle play.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/Vyfvtao3T9WNQQvgS-AkaA/en-us_image_0000002828669855.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1647E86BB60A264DB9DEB83EA1B0F8C92ACCE59964D60EE331313BC6577148B)

#### Fast forward/Rewind

**Self-check focus**: During playback, touch the fast-forward and rewind buttons in the media controller, and check whether the playback is properly responded and whether the progress is accurately displayed in the media controller.

For media content that benefits from frequent progress adjustment, such as long podcasts, audiobooks, or long videos, the applications can implement fast-forward and rewind features with selectable intervals.

The fast-forward and rewind duration can be set to [10s, 15s, or 30s](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#skipintervals11), as shown in the following figure. The application must inform the playback control of any adjustments made to the playback progress, whether initiated from the media controller or within the application itself.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/kNpi_bUuR_Si9GDek2_Wvw/en-us_image_0000002800269970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E19A6325A39FC7612EC99D5F53D25021891AB6FAB03406AA095337BAE8D5C02)

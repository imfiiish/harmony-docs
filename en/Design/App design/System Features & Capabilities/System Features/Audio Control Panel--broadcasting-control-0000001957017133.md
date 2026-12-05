---
title: "Audio Control Panel"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/broadcasting-control-0000001957017133
fileName: broadcasting-control-0000001957017133
lang: en
section: "Design > App design > System Features & Capabilities > System Features"
updated: "2026-01-27 09:43:11"
---
# Audio Control Panel

#### Media Playback Control

Media playback control is used to display media information of the audio and video that is being played on the current device, helping users efficiently and quickly manage media content playback.

Media playback control can be used in various scenarios, such as music and video playback, live broadcast, audiobook listening, and web streaming media playback. Different functions and unified UI experience are provided in different scenarios.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174310.49625400841372160880003858754637:50001231000000:2800:803D70DBA5686C135A04AD54009D9F4EAC96C07B8AFAE6B137AA11DBD0B0DADA.png)

#### Design Principles

- Provides media content preview and playback control functions for users.
- Displays the media content complying with the specifications to ensure consistent experience in various scenarios and on different devices.

#### Composition of the Playback Control Template

A playback control widget template consists of media information and playback control functions.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174310.80129571406341690381470801040175:50001231000000:2800:2062BAF16D9E4F5FF8671F47DC024E2CBEB7703FD8F818756F96F03208B500A4.png)

**Media information**

The media information is attribute information of the media content, and does not change according to a playback behavior of a user.

The media information includes:

1. Title (main title and subtitle)

2. Lyrics

3. Cover image

4. Resource tag

5. Playlist

**Playback control functions**

Playback control functions are provided by the system and used to control and manage media playback. The functions vary according to the media content type or application service.

The playback control functions include:

6. Play/Pause

7. Previous/Next

8. Fast-forward/Rewind

9. Favorite

10. Playback mode switch

11. Playback progress

12. Volume

13. Projection

#### Title

Titles are classified into main titles and subtitles, which are displayed in all playback control scenarios.

The main title is used to display content names such as the song name and movie name. It is recommended that the main title be a short string. If a string is too long, it scrolls from right to left.

The subtitle is used to display auxiliary information of media content, for example, a singer name of a song, publisher information of a movie, and episode selection information of a TV series or variety show.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174310.54803119616307139696834496247927:50001231000000:2800:B5A5E9D55FBBBE23C87F4C498AC6C6004C387F7A8A372A1F39B4061FC760D52D.png)

Under certain conditions, the subtitle area can display lyrics in real time. For details, see the next section "Lyrics."

#### Lyrics

If a song media content contains lyrics, the lyrics must be displayed in the subtitle area.

Before the lyrics are displayed, ensure that the auxiliary information in the subtitle area is displayed for at least 1 second.

Lyrics are displayed by sentence. If the length of a single lyric is too long, the lyrics can be scrolled from right to left in the subtitle area.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174310.56440344959458570579530963305213:50001231000000:2800:85FCE0148202061993732695F229023E6713AC7C091C27A26EF891491BC63CD5.png)

After a song is paused, the lyrics stop at the currently displayed position.

When a user drags the progress bar, the lyrics are refreshed at the original speed instead of being refreshed in real time with the change of the progress bar.

#### Cover Image

The application provides cover images of media content, such as album covers and video posters.

For music media content, a square cover image with a ratio of 1:1 must be provided. The recommended resolution is 800 px × 800 px (if the resolution of the image provided by the application is higher, the image will be compressed to 800 px × 800 px for display). The minimum resolution is 300 px × 300 px.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174310.85081113716452046274198763340871:50001231000000:2800:FCCBE6A762A0F2DF6BA0AB03598843EF88F2F34D166700A59F0F631EB6D8B75F.png)

**Rules for processing irregular covers**

If the aspect ratio or resolution of the media cover provided by the application does not meet the requirements, the media cover will be automatically scaled or cropped to a proper size. This may result in a loss of information within the cover image.

In addition to the square templates with the preceding recommended resolutions, vertical and horizontal rectangular cover templates are also supported for videos and other types of media content.

The aspect ratio of the vertical rectangle template is 13:18. If the aspect ratio is smaller than 13:18, the image will be automatically scaled and cropped to this ratio.

The aspect ratio of the horizontal rectangle template is 16:9. If the aspect ratio is greater than 16:9, the image will be automatically scaled and cropped to this ratio.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174310.92073310026162313175116223135125:50001231000000:2800:A1512E78048488EB661BA65F78413728A857CC5AA1917D96F429F9A5AEF31DE4.png)

If the application cannot provide a cover image, the default placeholder image will be displayed.

#### Resource Tag

The application provides resource tags of the media content that is being played.

According to the attribute of the media resource, the application can use tags to reflect particularity of the media content, for example, AUDIOVivid, Hi-Res, 192 kHz, and VIP.

Applications are allowed to provide custom tags, which can contain a maximum of 10 characters.

Except for the AUDIOVivid resource tag, which is displayed as a preset icon, other common tags and custom tags are displayed in text format.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174311.45495506873409446789145771190284:50001231000000:2800:01747AD947905304B957D39F85AD390E543CD48FFBDDC082BAFEDC1A69292C77.png)

**Display priority of resource tags**

The priority hierarchy is as follows: AUDIOVivid > Hi-Res > other custom tags.

Among custom tags, tags that affect the integrity of media content (such as VIP and paid tags) have a higher priority than other tags.

#### Playlist

During audio playback, the playback control can display the playlist information provided by the application.

**Display rules**

Playlists can be displayed for audio content such as music, audiobooks, and podcasts. Video media content and live media content do not support playlists.

The application provides the playback control with the corresponding playlist information based on the entry the user selects to play the current audio media. Playlist information includes only the playlist cover (the image display rules are the same as those of the song cover) and playlist title (subtitles are not displayed).

**Interaction rules**

Playlists are classified into "Recently played" playlists and "Recommend to you" playlists, which are generated based on user playback behavior records and application recommendations, respectively.

If a user does not enable the playback control recommendation service, only recently played playlists are displayed. The playback control records the playlist information of the audio content that has been played by the user. If multiple audio contents belong to the same playlist, only one playlist is recorded. A maximum of four recently played playlists can be displayed.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174311.27187801734062045486275655025806:50001231000000:2800:C46454D0673F24E510FAB37820762BECF1E6C020F7A3704B4F4B9010439AE367.png)

If a user has enabled the playback control recommendation service, the "Recommend for you" playlists are displayed. Up to eight algorithmically recommended playlists can be displayed.

When a user taps the cover of a playlist, the playback control module immediately switches to the corresponding playlist and plays the audio media in the playlist.

If a playlist is invalid or a user does not have sufficient permissions, the application sends a request to the playback control module to destroy the playlist.

#### Fast-Forward or Rewind

The fast-forward and rewind functions should be provided for media content (such as long audio media including podcasts and audiobooks, or long video media) whose playback progress needs to be frequently adjusted.

A user can choose to fast forward or rewind the media playback by 10s, 15s, or 30s.

Fast-forward and rewind can be set with different durations.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174311.51111305008224335837704151461934:50001231000000:2800:0600CACA81D34E9922C0710F2C23325B80E8A7B705101B419F4CA3544058E33F.png)

#### Playback Mode Switch

The application provides a function of switching a playback mode.

The playback control supports sequential playback, repeating a playlist, repeating a song, and shuffle playback.

If *n* (*n* ≤ 2) playback modes are not supported by the application, the unavailable modes are skipped during switch.

If an application does not support three or four preceding playback modes, the button will be dimmed by the playback control and cannot be tapped.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174311.10933320571732013485400792365318:50001231000000:2800:35905F8919FD5D3E9F176A9FB8EB0C56E0AC9C80994D5F146C0E106B6E957BED.png)

#### Playback Progress

The application provides (time) progress information and function interaction of the currently played media content.

The following time information needs to be displayed for the playback progress: total duration (a maximum of 999 minutes and 59 seconds) and current playback duration (a maximum of 999 minutes and 59 seconds).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174311.49988307531279002492790230585169:50001231000000:2800:BD3B121D373D3DEE15C95A54B12163ABCB48475839F042A49F29B365C23ECD8E.png)

**Interaction rules**

The progress bar is interactive, allowing users to press and drag the progress bar left or right to quickly position and play at different time points.

The progress bar is dimmed by default for live media content because no progress information needs to be provided.

#### Basic Function Template

If functions such as fast-forward and rewind, favorites, or playback mode switch are not supported, only the **Play/Pause**, **Previous**, and **Next** buttons are displayed.

If the three basic playback control functions are not supported (for example, the live TV program cannot be paused, and there is no previous or next song for some programs), the unavailable basic playback control functions are dimmed.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174311.25156576576420780148097852869443:50001231000000:2800:98F390FB9DAE4E752FF9DCB6C34CF5B95C90B636C1B273114A3DF91668009821.png)

#### Playback Control Scenarios and Template Specifications

The playback control template is displayed to users in different modes in different scenarios. The number of content items displayed in the playback control template may be reduced based on the application scenario and display area.

| Scenario | Playback Control Template | Display Content | Remarks |
| --- | --- | --- | --- |
| **Control panel (level-1 page)** | 2 × 2 widget | Media title; cover image; Play/Pause; Previous/Next; Fast-forward/Rewind; and projection | Entry to the level-2 page |
| **Control panel (level-2 page)** | Large widget | Media title; cover image; resource tag; playlist; Play/Pause; Previous/Next; Fast-forward/Rewind; playback mode switch; progress bar; volume bar; and projection | Most complete content specifications |
| **Control panel (level-2 page)** | Medium-sized widget | Same as above, but the cover image is displayed as a small image. | This layout is displayed only when the projection device list is displayed. |
| **Notification center and lock screen** | Notification widget | Media title; cover image; resource tag; Play/Pause; Previous/Next; Fast-forward/Rewind; playback mode switch; progress bar; and projection |  |
| **Lock screen (immersive mode)** | Large widget | Same as the large widget, but no volume bar is displayed. |  |

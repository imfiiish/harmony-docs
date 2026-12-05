---
title: "Audio Focus Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-focus-management
fileName: bpta-audio-focus-management
lang: en
section: "Best practices > Feature development > Media > Audio and Video"
updated: "2026-11-23 13:48:59"
---
# Audio Focus Management

#### Overview

Even though an audio app on the background has correctly listened for and processed audio focus events, a foreground app still seizes audio focus from it, degrading user experience. For example:

1. Background music is interrupted by the mute playback of a foreground app.
2. Background music is interrupted by a short video in an official account post of the foreground app. After the short video playback ends, the background music does not resume.
3. Video playback in the foreground is interrupted by a background alarm, resulting in the video playing silently.

To solve the conflicts between multiple audio streams in these scenarios, the system uses the audio focus mechanism. That is, only the audio stream that obtains the audio focus can be played properly, while that loses the audio focus cannot be played. To meet various playback experience requirements, this mechanism uses different interruption strategies based on the audio stream type.

This topic outlines the principles of audio focus management and solutions to typical playback issues on smartphones. The management mechanism is similar across other device types, with the main difference being the default system strategy.

- Understand the process of preempting audio focus (for details, see Process of Preempting Audio Focus) and the system audio focus management mechanism to efficiently locate and solve focus problems.
- Correctly configure the audio stream type to obtain a proper default focus strategy. In addition, unexpected faults can be avoided during volume management, sound effect management, and input and output device selection.
- Customize focus strategies using AudioSession to provide expected playback experience.
- Correctly handle focus interruption events to ensure playback resumption or avoid incorrect playback UI states.
- Handle multi-audio stream focus (for details see Handling Multi-Audio Stream Focus in an Application) in the app to implement independent management and control, and customize the multi-audio stream playback experience for different scenarios.
- Analyze FAQs to obtain solutions and improve development efficiency.

The default audio focus strategies on mobile devices are different from those on PCs. On mobile devices, the default strategy interrupts or lower the volume of the previous app when a new app is played to avoid simultaneous loud playback. For example, when a user opens a short video app while listening to music, the music will automatically pause or the volume will be significantly lowered to ensure that the short video is clearly heard. On PCs, the default strategy allows the audio of multiple apps to be output simultaneously and mixed. For example, a user can listen to music while watching a game streaming by adjusting the volume of different windows.

You can set different audio focus strategies for different apps to adapt to various experience scenarios and improve user experience. In an app, you can adjust the audio interruption mode to adapt to different experience scenarios, ensuring high-quality multi-audio playback experience. The sample code provided in this topic covers all the preceding scenarios. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/Ugiplup1SrWKVKnYyjZSOA/en-us_image_0000002824005271.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6D4CF340265E14B48B7C9FD97F9A0DCDB3868A5992BF2962749A8C91539D0D6)

#### How to Implement

To provide users with better audio playback experience in diversified service scenarios, the system audio focus management mechanism provides the following audio interruption strategies:

- Stop: The audio played first stops and loses the focus permanently. It does not resume after the audio played later ends.
- Pause: The audio played first pauses and loses the focus temporarily. It resumes after the audio played later ends.
- Duck: The audio played first plays at a lower volume concurrently with the audio played later. Its volume is restored after the audio played later ends.
- Mix: The audio played later plays concurrently with the audio played first.

To ensure that services comply with the interruption strategies of users, the system introduces the audio focus management mechanism that automatically determines and executes interruption strategies based on the audio stream type. If the default interruption strategies fail to meet audio playback experience requirements, the system also provides **AudioSession** for you to achieve refined management and customize interruption strategies.

#### Process of Preempting Audio Focus

The process for multiple audio streams to preempt the focus is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/ngoOcCpAQKG5GQdYnsDWLw/en-us_image_0000002795565232.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=235B80B9D4C85231CCE0B203F60872C2170D16EC68CC72F627C26AA09CB2D465)

You need to pay attention to the following when developing audio features:

1. Correctly configure the audio stream. The system controls the creation, release, and interruption strategies of the audio focus.
2. To further enhance audio playback experience, use AudioSession to customize the interruption mode.
3. Listen for the interruption events from the system and carry out service processing based on the interruption event information.

#### Correctly Configuring the Audio Stream Type

[Audio stream](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-kit-intro#introduction-to-audio-streams) types are crucial for determining the mode of audio playback and recording.

- Playback scenario
  - Audio playback information is defined by StreamUsage.
  - StreamUsage specifies the usage type of an audio stream, including for media, voice communication, voice assistant, notification, and ringtone.
- Recording scenario
  - Audio stream recording information is defined by SourceType.
  - SourceType specifies the recording source type of an audio stream, including the mic source, voice recognition source, and voice communication source.

In the system audio management mechanism, audio stream types affect audio focus strategy adjustment, audio volume control, audio input/output device selection, and audio effect management.

As mentioned above, to ensure proper audio playback, you need to configure a correct type for the new audio stream. The system executes the interruption strategy based on the audio stream type by default, and an incorrectly-configured type may degrade user experience.

For example, during navigation, the background music volume is ideally ducked for navigation voice prompts, then auto-restored when the prompts finish. If the audio stream type of the navigation app is incorrectly set to **STREAM_USAGE_MUSIC**, the background music playback stops and releases the focus when the navigation voice is played. Moreover, the music playback does not resume after the navigation voice ends.

**Impact of Audio Stream Types on Audio Focus Strategies**

The system queries the default strategies based on audio stream types. Different strategies correspond to different focus processing modes, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/qF9na2-TQjyDj9eKEh2X7w/en-us_image_0000002823965281.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=D420245F1ECC64E7F8974E5E37FED85C131738CA90AFE8FC57407DDC2010D7E7)

**Setting the Audio Stream Type**

An app can implement the audio playback or recording feature in multiple ways, such as using **AudioRenderer**, **OHAudio**, **AVPlayer** and **SoundPool**. Therefore, the methods of setting the audio stream type are different. For example, when [using AudioRenderer for audio playback (ArkTs)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiorenderer-for-playback), you can use [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) to set the audio stream type while calling [createAudioRenderer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-f#audiocreateaudiorenderer8). For details, see [Complete Sample Code](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiorenderer-for-playback#complete-sample-code) in [Using AudioRenderer for Audio Playback (ArkTs)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiorenderer-for-playback). For more methods and details about how to set the audio stream type, see [Setting the StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-right-streamusage-for-playback#setting-the-streamusage). For other methods, see [(Recommended) Using OHAudio for Audio Playback (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ohaudio-for-playback), [Using AVPlayer to Play Audio (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avplayer-for-playback) and [Using SoundPool to Play Short Sounds (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-soundpool-for-playback)

**Mapping Between Audio Stream Types and Typical Service Scenarios**

To help you select the correct audio stream type, the following table lists the mapping between common audio streams and service scenarios.

|  |  |
| --- | --- |
| **Audio Stream Type** | **Typical Service Scenarios** |
| STREAM_USAGE_MUSIC | Music playback and game sound effects. |
| STREAM_USAGE_MOVIE | TV series, movies, short videos, ads, live streaming, and web pages (such as product details videos). |
| STREAM_USAGE_AUDIOBOOK | Audiobooks (such as crosstalks and storytelling), news reporting, and podcasts. |
| STREAM_USAGE_GAME | In-game background scores and character dubbing, ensuring uninterrupted background music. It is recommended that you use **STREAM_USAGE_VOICE_COMMUNICATION** for in-game voice. |
| STREAM_USAGE_NAVIGATION | Navigation voice. |
| STREAM_USAGE_VOICE_MESSAGE | Voice messages (in instant messaging apps and forums). |
| STREAM_USAGE_VOICE_ASSISTANT | Voice broadcast, such as Didi Chuxing. |
| STREAM_USAGE_ACCESSIBILITY | Accessibility (such as hearing aids). |
| STREAM_USAGE_VOICE_COMMUNICATION | VoIP voice calls, such as in-game voice calls and WeChat voice calls. |
| STREAM_USAGE_VIDEO_COMMUNICATION | VoIP video calls, such as WeChat video calls. |
| STREAM_USAGE_ALARM | Alarm. |
| STREAM_USAGE_RINGTONE | VoIP ringtones, such as WeChat ringtones. |
| STREAM_USAGE_NOTIFICATION | App notification/prompt sound. |

#### Customizing the Focus Strategy

The system provides a unified audio focus management mechanism to solve conflicts among multiple concurrent audio streams. However, the default strategies may not apply to all service scenarios.

For example, when the audio stream type of a short video embedded in news or official account posts is set to [STREAM_USAGE_MOVIE](#table1513115566277) and the short video is displayed, the background music playback stops by default and does not resume after the short video playback ends. For a better audio experience, the background music should resume automatically after the video finishes, requiring refined management of the audio focus strategy.

In this case, the system provides **AudioSession** for you to customize focus strategies. For example, you can adjust the strategy from stopping audio B by audio A to pausing audio B by audio A.

**AudioSession** provides the following session strategies (custom focus strategies):

1. CONCURRENCY_DEFAULT: default audio focus strategy of the system.
2. CONCURRENCY_MIX_WITH_OTHERS: concurrent playback with other audio streams.
3. CONCURRENCY_DUCK_OTHERS: concurrent playback with other audio streams while reducing their volumes.
4. CONCURRENCY_PAUSE_OTHERS: pausing other audio streams and instructing them to resume after the focus is released.

**Principles of Custom Strategies**

Based on the default strategies, **AudioSession** lowers the priority of audio streams to achieve strategy customization. For example, if audio A stops audio B, it indicates that the priority of audio A is higher than that of audio B. In this case, you can lower the priority of audio A by using the **CONCURRENCY_MIX_WITH_OTHERS** strategy, so that audio A and audio B can be played concurrently. The following figure shows the principles.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/NJUbAGxORj-0fS3vdVFwLQ/en-us_image_0000002795405294.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CD884145488D77E47F45AF71AE32A0019270645049442A83880B913F5A90008)

For example, the audio stream types of the embedded short video and background music are **STREAM_USAGE_MOVIE** and **STREAM_USAGE_MUSIC**, respectively. The default strategy is **Stop**, while the expected strategy is **Pause**.

1. Check whether the focus strategy of the background music is Mix. If yes, the system uses the Mix strategy.
2. Query the default strategy based on the audio stream types of the embedded short video and background music. The default strategy is that the embedded short video stops background music. The priority of the embedded short video is higher than that of the background music.
3. Check that the audio session strategy of the embedded short video is Pause, which has a lower priority than the default Stop strategy. This meets the AudioSession adjustment principle.
4. The system uses the Pause strategy, that is, the embedded short video pauses the background music.

Below are the principles of customizing focus strategies using **AudioSession**:

1. If either the audio played first or the audio played later uses the Mix strategy, they are played concurrently.
2. The strategy cannot be adjusted by improving the focus priority.

When an app uses the preceding modes through **AudioSession**, the system executes the mapping focus strategy, but may not meet expectations in all scenarios. For example, in **CONCURRENCY_PAUSE_OTHERS** mode, if an audio stream with type of **STREAM_USAGE_MOVIE** requests the audio focus while an audio stream with type of **STREAM_USAGE_MUSIC** is playing, the audio stream with type of **STREAM_USAGE_MUSIC** will be paused. However, if an audio stream with type of **STREAM_USAGE_VOICE_COMMUNICATION** is playing, it will not be paused.

For details about how to use **AudioSession**, see [Audio Session Management (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-session-management).

#### Correctly Handling Focus Interruption Events

To provide expected playback experience, you also need to listen for and correctly process focus interruption events. For example:

- For audio and video apps, the UI state needs to be updated to reflect playback interruptions. This includes switching the play button to the paused state and displaying the relevant prompt message.
- To resume an audio stream, such as a paused background music app, the app needs to listen for the interruption event sent by the system and resume the playback at a proper time.

However, handling focus interruption events is not mandatory. For example, for instant key tones and prompt tones, you only need to configure the correct audio stream type.

According to the system strategies for handling audio stream playback conflicts, the audio stream playback scenarios are as follows: pausing and then resuming the playback, lowering and then restoring the volume, stopping without resuming playback, and concurrently mixing audio playback.

**Pausing and Then Resuming the Playback**

- Scenario
  - When the audio played later is an alarm, a phone call, or a ringtone, the audio played first is paused and then resumed after the audio played later ends.
- Solution
  - To start the app that plays the audio at a later time, the system forcibly pauses the audio played first. The app that plays the audio first detects a forcible interruption (InterruptForceType.INTERRUPT_FORCE) and a pause event (InterruptHint.INTERRUPT_HINT_PAUSE) and updates its playback status. Note that if playback is performed via AVPlayer, its playback state will not switch to paused automatically. The app that initiates playback must proactively call the pause() API of AVPlayer to ensure the playback state is paused.
  - After the audio played later ends, the app that plays the audio first detects a share interruption (InterruptForceType.INTERRUPT_SHARE) and a resume event (InterruptHint.INTERRUPT_HINT_RESUME). The system does not automatically resume audio playback. The app that plays the audio first must proactively call the play() API of AVPlayer in the event to resume audio playback.

**Lowering and Then Restoring the Volume**

- Scenario
  - When the audio played later is a voice from the navigation, TextReader, or voice assistant, the volume of the audio played first is lowered and restored until the audio played later ends.

- Solution
  - During the playback of the audio played later, the system forcibly lowers the volume of the audio played first. The app that plays the audio first detects a forcible interruption (InterruptForceType.INTERRUPT_FORCE) and a duck event (InterruptHint.INTERRUPT_HINT_DUCK). No processing is required for the app. It can achieve other service logic in the corresponding event.
  - When the audio played later ends, the app that plays the audio first detects a forcible interruption (InterruptForceType.INTERRUPT_FORCE) and an unduck event (InterruptHint.INTERRUPT_HINT_UNDUCK). The system automatically restores the audio volume. No processing is required for the app. It can achieve other service logic in the corresponding event.

**Stopping Without Resuming Playback**

- Scenario
  - When the audio played later is a piece of music, a video, or a VoIP call, the audio played first stops and does not resume after the audio played later ends.

- Solution
  - During the playback of the audio played later, the system forcibly stops the audio played first. The app that plays the audio first detects a forcible interruption (InterruptForceType.INTERRUPT_FORCE) and a stop event (InterruptHint.INTERRUPT_HINT_STOP) and updates its playback status. Note that if AVPlayer is used to play an audio first, AVPlayer does not automatically refresh its playback state to paused. It needs to call its pause() API to ensure that the playback state is paused.

**Concurrently Mixing Audio Playback**

- Scenario
  - During the playback of the audio played first, if the audio played later is a game or system sound effect (such as lock screen or keystroke sound), the audio played first is played concurrently with the audio played later.

- Solution
  - This is the default system behavior. No special adaptation is required for the app.

The interruption event processing API varies depending on the audio development mode. For details, see [Handling Audio Focus Changes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-playback-concurrency#handling-audio-focus-changes).

#### Handling Multi-Audio Stream Focus in an Application

[InterruptMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interruptmode9) determines whether multiple audio streams from the same app are managed by the system or controlled internally by the app.

The system provides the following predefined focus modes:

- SHARE_MODE: Multiple audio streams from the same app share a single audio focus. The concurrency rules between these audio streams are determined by the app, without the use of the audio focus strategy. However, if another app needs to play audio while one of these audio streams is being played, the audio focus strategy is triggered.
- INDEPENDENT_MODE: Each audio stream from the app has its own audio focus, and the audio focus strategy is triggered when multiple audio streams are played concurrently.

Apps can select the appropriate focus mode based on their needs. When an audio stream is created, the system uses **SHARE_MODE** by default and multiple audio streams can be played concurrently. If **INDEPENDENT_MODE** is set, the default system focus strategy is used. The app can proactively set the required focus mode based on the scenario requirements. The following example shows the playback differences of audio streams A and B in different focus modes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/FIBF_T_qTs2KFf3HEOMDAA/en-us_image_0000002795405300.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBD2E8E83BE69BA7D06F5BF46ABC7886A86C47187185C41D8CC498D1046A6C3B)

You can set the audio interruption mode in one of the following ways:

- If you use the AVPlayer to develop audio playback (ArkTS), set the InterruptMode property of AVPlayer.
- If you use the AVPlayer to develop audio playback (C/C++), call the OH_AVPlayer_SetAudioInterruptMode function.
- If you use the AudioRenderer to develop audio playback (ArkTs), call the setInterruptMode function.
- If you use the OHAudio to develop audio playback (C/C++), call the OH_AudioStreamBuilder_SetRendererInterruptMode function.

#### Handling Audio Focus Conflicts Between Different Apps

#### When to Use

According to the default focus strategy, when two apps compete for the audio stream focus, for example, a short video played later interrupts the background music played earlier, the background music playback stops and does not resume after the short video pauses or ends. However, to provide a better experience, the background music playback should resume after the short video pauses or ends.

#### How to Implement

You can customize the focus strategy for the short video played later to achieve a better experience in [When to Use](#section938014296464). The specific development steps are as follows:

1. Before playing a video, use AudioSession (ArkTS) to set the audio focus strategy of the audio stream to CONCURRENCY_PAUSE_OTHERS.
2. After the video playback pauses or ends, release the audio focus.

#### How to Develop

1. Set the audio focus strategy of the audio stream to **CONCURRENCY_PAUSE_OTHERS** during video playback.

```
async mediaPlay() {
  // ...
  await this.activateAudioSession();
  await this.avPlayer.play().catch((error: BusinessError) => {
    Logger.error(TAG,
      `play failed, code is ${error.code}, message is ${error.message}`);
  });
  // ...
}
```

```
async activateAudioSession() {
  try {
    this.audioSessionManager.setAudioSessionScene(audio.AudioSessionScene.AUDIO_SESSION_SCENE_MEDIA)
    let concurrencyMode: audio.AudioConcurrencyMode = this.isMuted ?
      audio.AudioConcurrencyMode.CONCURRENCY_MIX_WITH_OTHERS :
      AppStorage.get(CommonConstants.KEY_AUDIO_CONCURRENCY_MODE) as audio.AudioConcurrencyMode;
    // The default concurrency mode (system default focus policy) would interrupt the
    // currently playing background audio, so it is mapped to mix with others to allow
    // simultaneous playback.
    if (concurrencyMode === audio.AudioConcurrencyMode.CONCURRENCY_DEFAULT) {
      concurrencyMode = audio.AudioConcurrencyMode.CONCURRENCY_MIX_WITH_OTHERS;
    }
    let strategy: audio.AudioSessionStrategy = {
      concurrencyMode: concurrencyMode
    };
    await this.audioSessionManager.activateAudioSession(strategy);
    Logger.info(TAG, 'activateAudioSession SUCCESS');
  } catch (error) {
    Logger.error(TAG, `activateAudioSession failed,code is ${error.code},message is ${error.message}`);
  }
}
```

2. After the playback pauses or ends, call [deactivateAudioSession()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiosessionmanager#deactivateaudiosession12) to release the audio focus.

```
async mediaPause() {
  if (this.avPlayer && this.avPlayer.state !== 'paused') {
    try {
      await this.avPlayer.pause().catch((error: BusinessError) => {
        Logger.error(TAG,
          `pause failed, code is ${error.code}, message is ${error.message}`);
      });
      // ...
      let isScrolling: boolean | undefined = AppStorage.get(CommonConstants.KEY_IS_SCROLLING)
      if (!isScrolling) {
        this.deactivateAudioSession();
        Logger.info(TAG, 'mediaPause success and deactivateAudioSession')
      }
      Logger.info(TAG, 'mediaPause');
    } catch (error) {
      if (error.code !== null && error.message !== null) {
        Logger.error(TAG, `mediaPause failed, code is ${error.code}, message is ${error.message}`);
      }
    }
  }
}
```

#### Handling Audio Focus Conflicts Between Multiple Audio Streams in the Same App

#### When to Use

Audio focus conflicts arise between multiple audio streams in the same app, for example, when a VoIP voice call overlaps or interrupts the game sound effect.

#### How to Implement

You can set [InterruptMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interruptmode9) to implement the concurrent or interruption effect between different audio streams in the same app. For details, see [Handling Multi-Audio Stream Focus in an Application](#section168291861114).

The specific development steps are as follows:

1. Define the playback instance class. During the initialization of each instance class, create an independent AudioRender instance to play the input audio stream.
2. Initialize different playback instance classes and pass different audio streams to each instance class to ensure that one AudioRender instance controls and renders one audio stream.
3. Call the setInterruptMode function to set the interruption mode.

#### How to Develop

1. Define the playback instance class. During the initialization of each instance class, create an independent **AudioRender** instance to play the input audio stream.

```
export class AudioItem {
  // ...
  public audioRenderController: AudioRenderController | undefined = undefined;

  constructor(img: Resource, audioUrl: string, isPlaying: boolean, tag: string,
    avSessionController: AVSessionController) {
    // ...
    this.audioRenderController = new AudioRenderController(this.tag);
    // ...
  }

  // ...
}
```

2. Initialize different playback instance classes and pass different audio streams to each instance class to ensure that one **AudioRender** instance controls and renders one audio stream.

```
@Component
struct MultiAudioStreamPlayScene {
  private avSessionController: AVSessionController = new AVSessionController();
  // Instantiate three audio streams,
  // with each AudioRender instance independently controlling the rendering of one audio stream.
  @State audioItems: AudioItem[] =
    [new AudioItem($r('app.media.ic_avatar12'), AudioNameTag.FIRST_SONG_NAME + CommonConstants.AUDIO_TYPE, false,
      AudioNameTag.FIRST_SONG_NAME, this.avSessionController),
      new AudioItem($r('app.media.ic_avatar13'), AudioNameTag.SECOND_SONG_NAME + CommonConstants.AUDIO_TYPE, false,
        AudioNameTag.SECOND_SONG_NAME, this.avSessionController),
      new AudioItem($r('app.media.ic_avatar14'), AudioNameTag.THIRD_SONG_NAME + CommonConstants.AUDIO_TYPE, false,
        AudioNameTag.THIRD_SONG_NAME, this.avSessionController)]
  // ...
}
```

3. Call the [setInterruptMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setinterruptmode9) function to set the interruption mode.

```
setInterruptMode(mode: audio.InterruptMode) {
  if (!this.audioRenderer) {
    Logger.info(TAG, 'set interrupt callback failed, audioRenderer is null.');
    return;
  }
  this.audioRenderer.setInterruptMode(mode).then(() => {
    Logger.info(TAG, 'setInterruptMode Success!');
  }).catch((err: BusinessError) => {
    Logger.info(TAG, `setInterruptMode Fail: ${err}`);
  });
}
```

#### FAQs

#### What should I do if live streaming or ad playback is not resumed after being interrupted?

**Symptom**

The live streaming or ad playback is interrupted by subsequent audios. After the subsequent audio playback ends, the live streaming playback or ad stops or resumes without sound.

**Analysis**

The audio stream type of live streaming or ads is generally **STREAM_USAGE_MOVIE**. Its default focus strategies are as follows:

- If the audio played later is an alarm, carrier call, VoIP call, ringtone, or voice message, the live streaming or ad playback is paused. After the subsequent audio playback ends, the live streaming or ad playback resumes.
- If the audio played later is a navigation broadcast, voice broadcast, or notification, the volume of the live streaming or ad playback is reduced. After the subsequent audio playback ends, the live streaming or ad restores volume and resumes playback.
- If the audio played later is a piece of music, video, or ebook, the live streaming or ad playback stops and permanently loses the focus.
- If the audio played later is a game or system sound (screen lock or keystroke sound), it is played concurrently with the live streaming or ad playback.

According to the system's default focus strategy, when the type of the audio played in the background is **STREAM_USAGE_MOVIE**, the live streaming or ad playback loses the focus permanently. The live streaming or ad video page lacks buttons for interactions, preventing users from resuming the video playback. As a result, the audio fails to obtain the focus again or resume playback.

**Solution**

The solutions to the preceding issues are as follows:

- If the app that plays the audio first switches to the foreground, you need to call the playback API in the lifecycle method onPageShow() to resume playback. For details, see How do I enable the AVPlayer to continue playing the previous video when the app is switched from the background to the foreground?
- If the app that plays the audio first is stopped in the foreground, the app needs to adapt the interactive behavior to allow users to resume playback.

```
XComponent({
  id: 'VideoPlayer',
  type: XComponentType.SURFACE,
  controller: this.xComponentController
})
  .onLoad(() => {
    this.initAVResource();
  })
  .width('100%')
  .height('100%')
```

#### What should I do if a VoIP call is not resumed after being interrupted?

**Symptom**

When a VoIP call is interrupted by a subsequent audio clip, the VoIP audio cannot be automatically resumed after the subsequent audio ends, resulting in no audio output.

**Analysis**

In the VoIP call scenario, the audio stream type for playing the remote party's voice should be set to **STREAM_USAGE_VOICE_COMMUNICATION**. Its default focus strategies are as follows:

- If the audio played later is a carrier or VoIP call, the ongoing VoIP call is paused. After the subsequent audio playback ends, the VoIP call resumes.
- If the audio played later is a voice broadcast, it fails to obtain the focus and cannot be played.
- If the audio played later is a cellular ringtone, VoIP ringtone, navigation broadcast, notification, or carrier dial tone, it is concurrently played with the VoIP call.
- If the audio played later is a voice message, lock screen sound, audio, video, game sound effect, ebook broadcast, or alarm, its volume is reduced without interrupting the VoIP call.

According to the system's default focus strategies, the failure to resume the VoIP call may be caused by the following reasons:

1. The audio stream type is incorrectly set, resulting in an incorrect default strategy. For example:
  - When the audio played first is a VoIP call, followed by a carrier call:
  - If the type of the audio played first is STREAM_USAGE_VOICE_COMMUNICATION, the default strategy is pause inprocessing, that is, the audio played first is paused, and it resumes only after the audio played later ends.
  - If the type of the audio played first is STREAM_USAGE_VOICE_MESSAGE, the default strategy is stop inprocessing, that is, the audio played first stops and permanently loses the focus. It does not resume after the audio played later ends.
2. The app does not correctly process the interruption event, preventing the interrupted audio from being resumed.
  - The type of the interruption event to be resumed is InterruptForceType.INTERRUPT_SHARE (share interruption). This event is not forcibly executed, and the system does not automatically resume the playback of the audio played first. When the app responsible for the audio played first receives the interruption message InterruptHint.INTERRUPT_HINT_RESUME (audio resumption), it needs to call the playback API in the corresponding event to resume the playback.

**Solution**

The solutions to the preceding issues are as follows:

1. Solution to the audio stream type setting
  - Learn the association between the audio stream type and the default system strategy.
  - Use the correct audio stream type by referring to Correctly Configuring the Audio Stream Type.
  - Set the stream type correctly based on the audio development mode.
  ```
  initAVResource() {
    // Create an instance of AudioRenderer and set the audio stream type to STREAM_USAGE_VOICE_COMMUNICATION
    this.audioRenderController.createAndInitAudioRender(this.avSessionController, this.renderFileName,
      audio.StreamUsage.STREAM_USAGE_VOICE_COMMUNICATION);
    // Create an AudioRCapturer instance and set the audio stream type to SOURCE_TYPE_VOICE_COMMUNICATION
    this.audioCapturerController.createAndInitAudioCapturer(this.avSessionController, this.captureFileName,
      audio.SourceType.SOURCE_TYPE_VOICE_COMMUNICATION);
    Logger.info('initAVResource SUCCESS');
  }
  ```
  ```
  async createAndInitAudioRender(
    avSessionController: AVSessionController, audioUrl: string, mediaUsage: audio.StreamUsage) {
    // Set up AVSession
    this.avSessionController = avSessionController;
    // Set the audio encoding information
    let audioStreamInfo: audio.AudioStreamInfo = {
      samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000,
      channels: audio.AudioChannel.CHANNEL_2,
      sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,
      encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW
    };
    // Set the audio stream type
    let audioRendererInfo: audio.AudioRendererInfo = {
      usage: mediaUsage,
      rendererFlags: 0
    };
    let audioRendererOptions: audio.AudioRendererOptions = {
      streamInfo: audioStreamInfo,
      rendererInfo: audioRendererInfo
    };
    // Create an AudioRender instance
    this.audioRenderer = await audio.createAudioRenderer(audioRendererOptions);
    await this.setAudioFdSrcByName(audioUrl);
    this.setWriteDataCallback();
    this.setAudioStateChangeCallBack();
    this.setAudioInterruptCallBack();
    let playbackState: avSession.AVPlaybackState = {
      state: avSession.PlaybackState.PLAYBACK_STATE_PAUSE,
      loopMode: avSession.LoopMode.LOOP_MODE_SINGLE
    };
    try {
      await this.avSessionController?.session?.setAVPlaybackState(playbackState);
    } catch (error) {
      Logger.error(TAG, `setAVPlaybackState fail. code is ${error.code}, error message is ${error.message}`);
    }
  }
  ```
  ```
  async createAndInitAudioCapturer(
    avSessionController: AVSessionController, audioName: string, sourceType: audio.SourceType) {
    // Set up AVSession
    this.avSessionController = avSessionController;
    // Set the audio encoding information
    let audioStreamInfo: audio.AudioStreamInfo = {
      samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000,
      channels: audio.AudioChannel.CHANNEL_2,
      sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,
      encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW
    };
    // Set the audio stream type
    let audioCapturerInfo: audio.AudioCapturerInfo = {
      source: sourceType,
      capturerFlags: 0
    };
    let audioCapturerOptions: audio.AudioCapturerOptions = {
      streamInfo: audioStreamInfo,
      capturerInfo: audioCapturerInfo
    };
    // Create an AudioCapturer instance
    this.audioCapturer = await audio.createAudioCapturer(audioCapturerOptions);
    this.setAudioFdSrcByName(audioName);
    this.setReadDataCallback();
    this.setAudioStateChangeCallBack();
    this.setAudioInterruptCallBack();
    let playbackState: avSession.AVPlaybackState = {
      state: avSession.PlaybackState.PLAYBACK_STATE_PAUSE,
      loopMode: avSession.LoopMode.LOOP_MODE_SINGLE
    };
    try {
      await this.avSessionController?.session?.setAVPlaybackState(playbackState);
    } catch (error) {
      Logger.error(TAG, `setAVPlaybackState failed, code is ${error.code}, message is ${error.message}`);
    }
  }
  ```
2. Solution to the focus interruption event
  - The audio resumption event is not forcibly executed. Therefore, the system does not automatically resume the playback of the audio played first. When the app responsible for the audio played first receives the interruption message InterruptHint.INTERRUPT_HINT_RESUME (audio resumption), it needs to call the playback API in the corresponding event to resume the playback. For details, see Handling Audio Focus Changes.
  ```
  setAudioInterruptCallBack() {
    if (!this.audioRenderer) {
      Logger.info(TAG, 'set interrupt callback failed, audioRenderer is null.');
      return;
    }
    Logger.info(TAG, 'setAudioInterruptCallBack.');
    try {
      this.audioRenderer.on('audioInterrupt', async (interruptInfo: audio.InterruptEvent) => {
        let playbackState: avSession.AVPlaybackState = {
          state: avSession.PlaybackState.PLAYBACK_STATE_PLAY,
          loopMode: avSession.LoopMode.LOOP_MODE_SINGLE
        };
        if (interruptInfo.forceType === audio.InterruptForceType.INTERRUPT_SHARE &&
          interruptInfo.hintType === audio.InterruptHint.INTERRUPT_HINT_RESUME) {
          Logger.info('audio resume play.');
          this.mediaPlay()
        } else if (interruptInfo.forceType === audio.InterruptForceType.INTERRUPT_FORCE &&
          (interruptInfo.hintType === audio.InterruptHint.INTERRUPT_HINT_PAUSE ||
            interruptInfo.hintType === audio.InterruptHint.INTERRUPT_HINT_STOP)) {
          playbackState.state = avSession.PlaybackState.PLAYBACK_STATE_PAUSE;
          this.mediaPause()
          Logger.info(TAG,
            `tag--->${this.tag},interruptInfo.forceType--->${interruptInfo.forceType},interruptInfo.hintType--->${interruptInfo.hintType}`)
        }
        await this.avSessionController?.session?.setAVPlaybackState(playbackState);
      })
    } catch (error) {
      Logger.error(TAG, `setAudioInterruptCallBack fail. code is ${error.code}, error message is ${error.message}`);
    }
  }
  ```

#### What should I do if the audio played first is not resumed after being interrupted by an embedded short video in an information flow?

**Symptom**

Embedded short videos in information flows refer to short videos in news and official account posts. If the audio played later is an embedded short video in the information flow, the audio played first is not resumed after being interrupted.

**Analysis**

The audio stream type of the embedded short video in the information flow is generally **STREAM_USAGE_MOVIE**. Its default focus strategies are as follows:

- If the audio played first is a short video and the audio played later is an alarm, carrier call, VoIP call, or ringtone, the short video pauses and resumes playback after the audio played later ends.
- If the audio played first is a short video and the audio played later is a navigation broadcast, voice broadcast, or notification, the volume of the short video will be reduced. After the audio played later ends, the volume of the short video will be restored and the short video will continue playing seamlessly.
- If the audio played first is a short video and the audio played later is a piece of music, video, or ebook, the short video stops playing and loses audio focus permanently.
- If the audio played first is a short video and the audio played later is a game or system sound effect (lock screen or keystroke sound), both audio sources will play concurrently.
- If the audio played later is a short video, it will interrupt the audio played first with type of STREAM_USAGE_MUSIC, STREAM_USAGE_MOVIE, or STREAM_USAGE_AUDIOBOOK and will not trigger the interrupted audio to resume playing.

According to the default focus strategies of the system, after the audio played first is interrupted, it will not resume after the audio played later ends. In this case, the default strategy does not meet the playback expectation. For example, the audio played first is a piece of music with its audio stream type set to **STREAM_USAGE_MUSIC** and the audio played later is a short video embedded in news with its audio stream type set to **STREAM_USAGE_MOVIE**.

- The default strategy is stop inprocessing, that is, the audio played first is stopped and permanently loses the focus, and does not resume after the audio played later ends.
- The expected strategy is pause inprocessing, that is, the audio played first is stopped and resumes after the audio played later ends.

**Solution**

The audio stream type of the short video should be **STREAM_USAGE_MOVIE**. [Set a correct stream type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-right-streamusage-for-playback#setting-the-streamusage) based on the audio development mode.

- If AVPlayer is used to develop short video apps, you can set the audio stream type by setting the audioRenderInfo property of AVPlayer.
- If this property is not set, AVPlayer uses the STREAM_USAGE_MUSIC type by default. However, if the media source contains a video, the default value is STREAM_USAGE_MOVIE.

When the audio played later is a short video embedded in news or official account posts, and the type of the audio played first is **STREAM_USAGE_MUSIC**, **STREAM_USAGE_MOVIE**, or **STREAM_USAGE_AUDIOBOOK**, users expect it to resume after the short video playback ends. The system's default audio focus strategy fails to meet this expectation. You need to use **AudioSession** to customize the focus strategy.

- Select an appropriate audio session strategy based on service requirements to meet playback expectations. In this case, use the pause mode (CONCURRENCY_PAUSE_OTHERS).
- For details about how to implement the service, see Audio Session Management (ArkTS).

```
async mediaPlay() {
  // ...
  await this.activateAudioSession();
  await this.avPlayer.play().catch((error: BusinessError) => {
    Logger.error(TAG,
      `play failed, code is ${error.code}, message is ${error.message}`);
  });
  // ...
}
```

```
async activateAudioSession() {
  try {
    this.audioSessionManager.setAudioSessionScene(audio.AudioSessionScene.AUDIO_SESSION_SCENE_MEDIA)
    let concurrencyMode: audio.AudioConcurrencyMode = this.isMuted ?
      audio.AudioConcurrencyMode.CONCURRENCY_MIX_WITH_OTHERS :
      AppStorage.get(CommonConstants.KEY_AUDIO_CONCURRENCY_MODE) as audio.AudioConcurrencyMode;
    // The default concurrency mode (system default focus policy) would interrupt the
    // currently playing background audio, so it is mapped to mix with others to allow
    // simultaneous playback.
    if (concurrencyMode === audio.AudioConcurrencyMode.CONCURRENCY_DEFAULT) {
      concurrencyMode = audio.AudioConcurrencyMode.CONCURRENCY_MIX_WITH_OTHERS;
    }
    let strategy: audio.AudioSessionStrategy = {
      concurrencyMode: concurrencyMode
    };
    await this.audioSessionManager.activateAudioSession(strategy);
    Logger.info(TAG, 'activateAudioSession SUCCESS');
  } catch (error) {
    Logger.error(TAG, `activateAudioSession failed,code is ${error.code},message is ${error.message}`);
  }
}
```

#### Focus Conflict Between In-App Short Videos and VoIP Calls

**Symptom**

When a short video is being played, the user receives an incoming call from a friend in the app. A focus conflict occurs between the VoIP call and the audio stream of the short video.

**Analysis**

Based on user experience in some scenarios, the recommended focus strategies are as follows:

| Scenario | Full-Screen Mode | Small-Window Mode | User Experience |
| --- | --- | --- | --- |
| Full-screen call | Pause the short video playback. | Reduce the short video volume. | Focus on calls in full screen while watching short videos in small windows. |
| Full-screen pause + Small-window audio mixing | Pause the short video playback. | Mix audio playback. | Pause in full-screen mode and resume playback in the small window. |
| Full-screen volume reduction + Small-window audio mixing | Reduce the short video volume. | Mix audio playback. | Reduce the volume in full-screen mode and play normally in the small window. |
| Full-screen stop + Small-window pause | Stop the short video playback. | Pause the short video playback. | Manually play the video in full screen and automatically play the video in small window. |

**Solution**

This scenario mainly involves handling audio focus conflicts between VoIP calls and short videos. Different audio focus strategies are used based on the VoIP call window mode. The following uses the full-screen VoIP call scenario as an example. For details about the audio focus strategy settings in other scenarios, see [Customizing the Focus Strategy](#section048671914296)

| Call Mode | Short Video Behavior | Audio Focus Strategy |
| --- | --- | --- |
| Full-screen VoIP call | Pause playback. | CONCURRENCY_PAUSE_OTHERS |
| Small-window VoIP call | Continue playback and lower the short video volume. | CONCURRENCY_DUCK_OTHERS |

Implementation of the full-screen VoIP call scenario:

1. Activate the VoIP incoming call message through voipCall.reportIncomingCall().
  ```
  // Activate VoIP incoming message.
  async startVoIPCall() {
    this.callId = 'short_video_call_' + Date.now();
  
    let voipCallAttribute: voipCall.VoipCallAttribute = {
      callId: this.callId,
      voipCallType: voipCall.VoipCallType.VOIP_CALL_VOICE,
      userName: 'Short Video User',
      userProfile: image.createPixelMapSync(new ArrayBuffer(100), { size: { width: 90, height: 90 } }),
      abilityName: 'VoIPCallAbility',
      voipCallState: voipCall.VoipCallState.VOIP_CALL_STATE_RINGING
    };
  
    try {
      // Initiate a call request.
      await voipCall.reportIncomingCall(voipCallAttribute);
      this.voipCallState = voipCall.VoipCallState.VOIP_CALL_STATE_RINGING;
      AppStorage.setOrCreate(CommonConstants.KEY_VOIP_CALL_STATE, voipCall.VoipCallState.VOIP_CALL_STATE_RINGING);
      AppStorage.setOrCreate(CommonConstants.KEY_VOIP_CALL_ID, this.callId);
      Logger.info(TAG, 'VoIP call reportIncomingCall SUCCESS');
    } catch (error) {
      Logger.error(TAG, `reportIncomingCall failed, code is ${error.code}, message is ${error.message}`);
    }
  }
  ```
2. Use the corresponding focus strategy based on the VoIP call status and call window mode.
  - VoIP activated: During a full-screen call, set the audio concurrency mode to CONCURRENCY_PAUSE_OTHERS and use the custom mediaPause() method to pause the short video playback. During a small-window call, set the audio concurrency mode to CONCURRENCY_DUCK_OTHERS to lower the short video volume.
  - VoIP call disconnected: Use the avPlayerController.mediaPlay() method to resume the short video playback.
  ```
  // VoIP call status change event.
  async handleCallStateChange() {
    if (this.voipCallState === voipCall.VoipCallState.VOIP_CALL_STATE_ACTIVE) {
      // ...
      let concurrencyMode: audio.AudioConcurrencyMode = audio.AudioConcurrencyMode.CONCURRENCY_DEFAULT;
  
      if (this.isVoIPFullScreen) {
        // Short video pause.
        concurrencyMode = audio.AudioConcurrencyMode.CONCURRENCY_PAUSE_OTHERS;
        this.avPlayerController.mediaPause();
      } else {
        // Reduce the volume of short videos.
        concurrencyMode = audio.AudioConcurrencyMode.CONCURRENCY_DUCK_OTHERS;
      }
  
      let strategy: audio.AudioSessionStrategy = {
        concurrencyMode: concurrencyMode // Audio concurrent mode.
      };
      try {
        // Activate audio session.
        await this.audioSessionManager.activateAudioSession(strategy);
      } catch (error) {
        Logger.error(TAG, `VoIP audio session activate fail. error message is ${error.message}`);
      }
      // ...
    } else if (this.voipCallState === voipCall.VoipCallState.VOIP_CALL_STATE_DISCONNECTED) {
      // ...
      // Stop VoIP call Ability.
      setTimeout(() => {
        this.voipCallState = voipCall.VoipCallState.VOIP_CALL_STATE_IDLE;
        AppStorage.setOrCreate(CommonConstants.KEY_VOIP_CALL_STATE, voipCall.VoipCallState.VOIP_CALL_STATE_IDLE);
        AppStorage.get<common.UIAbilityContext>(CommonConstants.KEY_VOIP_CALL_ABILITY_CONTEXT)?.terminateSelf()
          .catch(() => {
            Logger.error(TAG, 'AppStorage get VoIPCallAbilityContext failed');
          })
      }, 1000);
  
      // After a VoIP call hangs up, play a short video.
      this.avPlayerController.mediaPlay();
    }
  }
  ```

#### What should I do if audio leakage occurs when short videos are scrolled up or down?

**Symptom**

Audio leakage occurs in either of the following scenarios when short videos are scrolled up or down:

1. When the audio played later is a short video, pausing the scroll operation midway and fixing the page may cause an audio leakage, where the audio played first continues to play.
2. When the audio played later is a short video, audio leakage occurs during the interval of scrolling up and down, meaning the unwanted playback of the audio played first occurs.

**Analysis**

This problem occurs because the focuses of the two short videos are not continuous. As a result, the background audio obtains the focus again and resumes playback during the scrolling. In addition to customizing the focus strategy, the **AudioSession** mechanism also supports delayed focus release. The following figure shows the process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/YxWe351-TmCXLO-0842zqA/en-us_image_0000002795405298.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAAA6AEC1BEC9347B5DE70D387C6C79DEB40ED73CF855C62EA477AAB6B405127)

1. If AudioSession is activated and all audio streams of the app are stopped, the audio focus is not released immediately. The system keeps the audio focus in the silent waiting state until AudioSession is disabled or the app applies for a new audio stream.
2. If the app has a running audio stream, the audio focus is not released immediately after AudioSession is disabled. The system keeps the audio focus until all audio streams of the app are stopped.

The possible causes are as follows:

1. The AudioSession mechanism is not used to manage the focus. As a result, the focus cannot be released in a delayed manner, enabling the background audio to obtain the focus again and resume playback.
2. The AudioSession mechanism is used at an improper time. To avoid this, an AudioSession instance should be created at the page level instead of the video level. If AudioSession is created at the video level, the two adjacent videos (upper and lower) will each have an independent AudioSession instance; after the previous video is scrolled past, its corresponding AudioSession instance is deactivated, which causes the short video app to lose the audio focus.

**Solution**

1. Use the **AudioSession** mechanism to delay the release of the focus.

- Select an appropriate audio session strategy based on service requirements to meet playback expectations. In this case, use the pause mode (CONCURRENCY_PAUSE_OTHERS) and listen for the scrolling status of the short videos. If the video is paused during scrolling, the focus will not be released until the scrolling is complete.
  ```
  Swiper(this.swiperController) {
    LazyForEach(this.source, (item: VideoData, index: number) => {
      VideoPlayer({
        curSource: item,
        curIndex: this.curIndex,
        index: index,
        avSessionController: this.avSessionController,
        avPlayerController: this.avPlayerController
      })
    })
  }
  // ...
  .onScrollStateChanged((state: ScrollState) => {
    AppStorage.setOrCreate(CommonConstants.KEY_IS_SCROLLING, true);
    if (state === ScrollState.Idle) {
      AppStorage.setOrCreate(CommonConstants.KEY_IS_SCROLLING, false);
    }
    Logger.info(TAG, `scroll state is ${state}`)
  })
  ```
  ```
  async mediaPause() {
    if (this.avPlayer && this.avPlayer.state !== 'paused') {
      try {
        await this.avPlayer.pause().catch((error: BusinessError) => {
          Logger.error(TAG,
            `pause failed, code is ${error.code}, message is ${error.message}`);
        });
        // ...
        let isScrolling: boolean | undefined = AppStorage.get(CommonConstants.KEY_IS_SCROLLING)
        if (!isScrolling) {
          this.deactivateAudioSession();
          Logger.info(TAG, 'mediaPause success and deactivateAudioSession')
        }
        Logger.info(TAG, 'mediaPause');
      } catch (error) {
        if (error.code !== null && error.message !== null) {
          Logger.error(TAG, `mediaPause failed, code is ${error.code}, message is ${error.message}`);
        }
      }
    }
  }
  ```

2. Implement the page-level **AudioSession** service by referring to [Audio Session Management (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-session-management).

- When entering a page, activate the audio session (for details, see step 1 in How to Develop) in the corresponding lifecycle (for example, the onDidBuild lifecycle of a custom component or the onWillAppear lifecycle of NavDestination). In this case, use the pause mode (CONCURRENCY_PAUSE_OTHERS).
- When leaving a page, deactivate the audio session (for details, see step 4 in How to Develop) in the corresponding lifecycle (for example, the aboutToDisappear lifecycle of a custom component or the onWillDisappear lifecycle of NavDestination).

#### What should I do if the audio played first is not resumed after being interrupted by a short audio clip?

**Symptom**

The type of the audio played first is **STREAM_USAGE_MUSIC** and the one played later is a short audio clip. When the audio played later preempts the focus, the audio played first stops and does not resume playing after the audio played later ends.

**Analysis**

Short audio clips include alarm tones, voice messages, and notifications. The audio stream type varies according to the short audio type. You are advised to set **STREAM_USAGE_ALARM** for alarm tones, **STREAM_USAGE_VOICE_MESSAGE** for voice messages, **STREAM_USAGE_NAVIGATION** for notifications, and **STREAM_USAGE_MUSIC** for animations.

If the type of the audio played first is **STREAM_USAGE_MUSIC**, **STREAM_USAGE_MOVIE**, **STREAM_USAGE_GAME**, or **STREAM_USAGE_AUDIOBOOK**, the system uses different focus strategies by default based on the type of the audio played later.

- If the type of the audio played later is an alarm or a voice message, the audio played first is paused. After the short audio ends, the audio played first receives an InterruptHint.INTERRUPT_HINT_RESUME event and resumes playing.
- If the short audio clip is a notification sound, the volume of the audio played first is temporarily reduced. It is restored after the notification sound ends.
- If the short audio clip is an animation sound and the type of the audio played first is STREAM_USAGE_MUSIC, STREAM_USAGE_MOVIE, or STREAM_USAGE_AUDIOBOOK, the audio played first is stopped and permanently loses the focus. After the short audio ends, the audio played first does not resume playing. If the type of the audio played first is STREAM_USAGE_GAME, the two audio streams are mixed and played concurrently.

According to the system's default strategy, the priority of the short audio is lower than that of the audio played first. Generally, the audio played later uses the **Stop** strategy only if the audio played first is also a short audio.

Below are the causes for the failure to resume the audio played first interrupted by a short audio clip:

1. The audio stream type is incorrect, resulting in an inappropriate system's default strategy. For example, the audio played first is a piece of music, and its audio stream type is set to STREAM_USAGE_MUSIC. The audio played later is an alarm.
  - If the type of the audio played later is STREAM_USAGE_ALARM, the default strategy is pause inprocessing, that is, the audio played first is paused, and it resumes only after the audio played later ends.
  - If the type of the audio played later is STREAM_USAGE_MUSIC, the default strategy is stop inprocessing, that is, the audio played first stops and permanently loses the focus. It does not resume after the audio played later ends.
2. The default system strategy does not meet user expectations. For example, the audio played first is a piece of music, and its audio stream type is set to STREAM_USAGE_MUSIC. The audio played later is an animation sound, and its audio stream type is set to STREAM_USAGE_MUSIC.
  - The default strategy is stop inprocessing, that is, the audio played first is stopped and permanently loses the focus. It does not resume after the audio played later ends.
  - The expected strategy is pause inprocessing, that is, the audio played first is stopped and resumes after the audio played later ends.

**Solution**

1. Solution to the audio stream type setting
  - Learn the association between the audio stream type and the default system strategy.
  - Use the correct audio stream type by referring to Correctly Configuring the Audio Stream Type.
  - Set the stream type correctly based on the audio development mode.
2. Solution to the unexpected default focus strategy
  - Use AudioSession to customize the focus strategy. Select an appropriate audio session strategy based on service requirements to meet user playback expectations.
  - If a short audio is played using SoundPool and StreamUsage is set to STREAM_USAGE_MUSIC, STREAM_USAGE_MOVIE, or STREAM_USAGE_AUDIOBOOK, the default mode is CONCURRENCY_MIX_WITH_OTHERS (concurrent playback) when the focus is requested. Other audio streams are not affected.

#### What should I do if the audio is interrupted by mute playback?

**Symptom**

Mute audio playback interrupts the playback of non-mute audio streams.

**Analysis**

Mute audio playback must meet the following requirements:

1. When the first audio is played in mute mode, the focus request and normal playback of its subsequent audio are not affected.
2. When the subsequent audio is played in mute mode, the first audio is not interrupted.

The possible causes for this issue are as follows:

1. The system mute API is used improperly. As a result, the mute audio does not use the concurrency strategy.
2. If the system mute API is not used, the audio focus strategy is incorrect and the volume is not properly controlled. As a result, the mute audio does not use the concurrency strategy.

**Solution**

According to the preceding causes, the following solutions are provided:

1. When the system mute concurrency API is used for development, it enables an app to start playing audio clips or videos in mute mode, which does not affect other audio playbacks. When the mute is canceled, the app applies for the audio focus in normal mode. Below lists the mute APIs for various audio development modes:
  - For audio playback using AVPlayer (ArkTS), call the setMediaMuted function.
  - For audio playback using AudioRenderer (ArkTs), call the setSilentModeAndMixWithOthers function.
  - For (recommended) audio playback using OHAudio (C/C++), call the OH_AudioRenderer_SetSilentModeAndMixWithOthers function.
2. If the system mute APIs are not used for development, customize the focus strategy to CONCURRENCY_MIX_WITH_OTHERS (concurrency mode) using AudioSession and set the volume of the app to 0. For details about how to implement the service, see Audio Session Management (ArkTS).

#### What should I do if the game sound effect conflicts with other audio clips?

**Symptom**

The game audio scenario meets with the following issues:

- The game music, dubbing, and sound effects interrupt the background music, while concurrent playback is expected.
- The background music is interrupted by the game voice and does not resume.
- In a game app, the VoIP call audio and game sound effects interrupt each other, while concurrent playback is expected.

**Analysis**

The audio stream type in the game scenario needs to be selected based on the specific sound effect type. For example, you are advised to set **STREAM_USAGE_GAME** for game music and dubbing, **STREAM_USAGE_MUSIC** for shooting sound effects, and **STREAM_USAGE_VOICE_COMMUNICATION** for game voices. In this scenario, the background music type is **STREAM_USAGE_MUSIC**. The default focus strategies are as follows:

- If the game audio stream type is STREAM_USAGE_GAME, audios are mixed and played concurrently.
- If the game audio stream type is STREAM_USAGE_MUSIC, the background music is stopped and permanently loses the focus. It does not resume after the game sound effect ends.
- If the game audio stream type is STREAM_USAGE_VOICE_COMMUNICATION, the background music is interrupted temporarily and resumes after the game voice ends.

Therefore, according to the default focus strategies, the possible causes are as follows:

- The game music and dubbing interrupt the background music, while concurrent playback is expected. For details, see what should I do if the audio played first is not resumed after being interrupted by a short audio clip.
  - The audio stream type is incorrectly set, resulting in an incorrect default strategy.
  - The default strategy does not meet playback expectations.
- The background music is interrupted by the game voice and is not resumed. For details, see what should I do if a VoIP call is not resumed after being interrupted.
  - The audio stream type is incorrectly set, resulting in an incorrect default strategy.
  - The app does not correctly process the interruption event, preventing the audio interruption from being resumed.
- In a game app, the VoIP call audio and game sound effects interrupt each other, while concurrent playback is expected. For details, see Handling Multi-Audio Stream Focus in an Application.
  - The interruption mode of different audio streams in the app is incorrectly set, causing interruption.

**Solution**

The solutions are as follows:

1. Solution to the audio stream type setting
  - Learn the association between the audio stream type and the default system strategy.
  - Use the correct audio stream type by referring to Correctly Configuring the Audio Stream Type.
  - Set the stream type correctly based on the audio development mode.
2. Solution for adjusting the focus strategy when STREAM_USAGE_MUSIC is set for game sound effects
  - Use AudioSession to customize the focus strategy. Select an appropriate audio session strategy based on service requirements to meet user playback expectations.
  - If a short audio is played using SoundPool and StreamUsage is set to STREAM_USAGE_MUSIC, STREAM_USAGE_MOVIE, or STREAM_USAGE_AUDIOBOOK, the default mode is CONCURRENCY_MIX_WITH_OTHERS (concurrent playback) when the focus is requested. Other audio streams are not affected.
3. Solution to the focus interruption event
  - The audio resumption event is not forcibly executed. Therefore, the system does not automatically resume the playback of the audio played first. When the app responsible for the audio played first receives the interruption message InterruptHint.INTERRUPT_HINT_RESUME (audio resumption), it needs to call the playback API in the corresponding event to resume the playback. For details, see Handling Audio Focus Changes.
4. Solution to setting the focus mode
  - You can set InterruptMode to implement the concurrent or interruption effect between different audio streams in the same app. For details, see Handling Multi-Audio Stream Focus in an Application.

#### What should I do to solve the problems of background continuous tasks and audio focus management?

**Symptom**

1. Audio playback in the background stops automatically, and the app occasionally crashes.

2. The user manually pauses audio playback in the background, no continuous tasks are released, and the app process is suspended.

**Analysis**

Requesting or cancelling background continuous tasks is restricted. Non-compliant apps may be muted, frozen, or suspended by the system. For details about the use cases and running constraints of continuous tasks, see [Use Cases](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task#use-cases) and [Constraints](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task#constraints).

**Solution**

Based on the application scenarios and running restrictions of background continuous tasks, it is recommended that you consider the following solutions during development:

1. If the service type carried out by an app is different from the requested type, the system imposes restrictions on the app. The app will be suspended when it returns to the background. For example, if the system detects that an app requests a continuous task of the AUDIO_PLAYBACK type, but the app is playing audio (corresponding to the AUDIO_PLAYBACK type) and recording (corresponding to the AUDIO_RECORDING type), the system enforces management measures.
2. If an app requests a continuous task but does not carry out the relevant service, the system imposes restrictions on the app. For example, if the system detects that an app has requested a continuous task of the AUDIO_PLAYBACK type but does not play audio, the app will be suspended when it returns to the background.
3. If a media playback app (corresponding to the STREAM_USAGE_MUSIC, STREAM_USAGE_MOVIE, or STREAM_USAGE_AUDIOBOOK types) or game app (corresponding to the STREAM_USAGE_GAME type) applies for continuous tasks in the background, it must connect to the AVSession service, and the continuous task type must be AUDIO_PLAYBACK. Otherwise, the app will be muted and suspended by the system when switched to the background. It resumes playback only when it returns to the foreground.
4. For example, when a user taps the UI to pause music playback, the app must cancel the continuous task in a timely manner. When the user taps the UI again to resume playback, the app needs to request a new continuous task.
5. If an app playing audio in the background is interrupted, the system automatically detects and stops the continuous task. The app must request a new continuous task to restart the playback.
6. When an app playing audio in the background stops a continuous task, it must suspend or stop the audio stream. Otherwise, the app will be forcibly terminated by the system.
7. If an app is switched to the background and audio playback needs to be paused, you are advised not to request a continuous task.

#### What should I do if background music playback does not resume when videos are frequently switched to the background?

**Symptom**

When the **STREAM_USAGE_MUSIC** audio played first is played in the background and the video played later gains the focus, the audio stops. However, the audio does not resume when the video is switched to the background.

**Analysis**

To resume the audio playback after the video is paused in the background, the following conditions must be met:

1. Use AudioSession to set the focus strategy to CONCURRENCY_PAUSE_OTHERS for background video playback.
2. When the playback ends or is paused, deactivate the audio session to release the audio focus.

For apps integrating audio playback via [AudioRenderer (ArkTs)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiorenderer-for-playback) or [AVPlayer (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback), the system automatically releases the audio focus for the corresponding audio stream when the playback is paused or ends.

If the app has requested the focus by activating the [AudioSession](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-session-management), the **AudioSession** should be ended to release the focus when the playback is paused or ends.

According to the default system focus strategy, when the audio played first is interrupted by the video played later, the audio is not resumed even if the video is paused. To resume the audio playback, you need to set the focus strategy of the video to **CONCURRENCY_PAUSE_OTHERS** and release the audio focus when the video is paused.

**Solution**

1. Use the activateAudioSession API of AudioSession to activate the audio session and set the audio session strategy to CONCURRENCY_PAUSE_OTHERS.
2. If the app that plays the audio later switches to the background, you need to call deactivateAudioSession of AudioSession in the lifecycle method onPageShow() or the lifecycle method onHidden() of the NavDestination page to deactivate the audio session and release the focus in time.

#### Sample Code

- Audio Focus Management

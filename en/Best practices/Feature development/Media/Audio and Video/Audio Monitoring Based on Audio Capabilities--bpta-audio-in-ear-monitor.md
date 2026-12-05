---
title: "Audio Monitoring Based on Audio Capabilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-in-ear-monitor
fileName: bpta-audio-in-ear-monitor
lang: en
section: "Best practices > Feature development > Media > Audio and Video"
updated: "2026-11-23 13:49:00"
---
# Audio Monitoring Based on Audio Capabilities

#### Overview

Audio monitoring refers to the real-time transmission of audio to the earphones through the earphone system so that users can hear their voices, accompaniments, or other required information. For example, in karaoke apps, the recorded human voice and background music are sent to the earphone in real time, allowing users to adjust instantly based on the feedback and achieve a better experience.

Currently, the system supports the following two audio monitoring solutions:

|  |  |  |  |
| --- | --- | --- | --- |
|  | Solution | Advantage | Disadvantage |
| Hardware audio monitoring | Audio monitoring based on [AudioLoopback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback) | Physical audio monitoring with low latency.In API 21, sound effects such as reverberation and equalization are provided. | Currently, only wired earphones are supported. Bluetooth earphones are not supported.In the audio monitoring scenario, only the recording microphone is supported. |
| Software audio monitoring | Audio monitoring based on [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio) | Both wired earphones and Bluetooth earphones are supported.The audio monitoring (user's own voice or other required information) and background music can be recorded and written into a file simultaneously. | Currently, there is no API for hardware audio monitoring. The latency of software audio monitoring is higher than that of hardware audio monitoring.There are no audio effect-related APIs, the audio effect algorithm needs to be implemented by yourself. |

This document describes the following two audio headset monitoring solutions:

- Audio Monitoring Based on AudioLoopback
- Audio Monitoring Based on OHAudio

#### Audio Monitoring Based on AudioLoopback

#### When to Use

Tap **AudioLoopback**, connect to wired earphones, and tap the recording button to enable audio monitoring. After enabling audio monitoring, developers can hear their own voice or surrounding sounds in the earphones through the microphone, record audio in the earphones, and adjust the volume using the slider. After the recording is complete, the playback page is displayed, and the recorded audio resource is played. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/lq_B8HKqQgqa3XAMG2yvQw/en-us_image_0000002795404058.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F616459B6825E161D3F3EFB8D95B52E005262B6C35EEA61BE8C1E1609565413)

#### How to Implement

**AudioLoopback** is an audio listening API provided by HarmonyOS. It is used to implement low-latency audio monitoring and supports the automatic creation of low-latency renderers and capturers. The captured audio can be directly routed back to the renderer through an internal path and transmitted to the earphones in real time.

The state changes of **AudioLoopback** are shown in the figure below. After creating an **AudioLoopback** instance, you can call the corresponding methods to enter the specified state and implement the corresponding behavior. If an inappropriate method is executed in a specific state, an error may occur in **AudioLoopback**. You are advised to check the status before calling the state conversion method to avoid unexpected results. For details, see [Implementing Low-Latency Audio Monitoring](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-ear-monitor-loopback).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/bxGFsObZRauvQiJ6JtXeFw/en-us_image_0000002823964049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=4736C442A48AF180E2D364FE21B9CC78AA8B28DBDAF5DC58D9EA501988EB6E15)

#### How to Develop

**AudioLoopback** is used to control the enabling and disabling of audio monitoring. Combined with AVRecorder (for details,see [Interface (AVRecorder)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder)), it implements audio recording, and the recorded audio is saved in the app sandbox directory. The recorded audio file is then opened via [@ohos.file.fs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs), and AVPlayer (for details,see [Interface (AVPlayer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer)) is used to control the playback of the recorded audio. The detailed process is shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/zW_6JgobQ5eZnzcaLNwv6Q/en-us_image_0000002823964045.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=F45B8EE4F702C0A06AE136BD0B46CE8957E7F6A05E31C391EA6CB6CC93BD341B)

The development procedure is as follows:

1. Create an AudioLoopback.
  - Call isAudioLoopbackSupported() to check whether the current system supports the audio monitoring mode. If yes, call audio.createAudioLoopback() to create an audio monitor.
    ```
    private audioLoopback: audio.AudioLoopback | undefined = undefined;
    // ...
    
    // Query capability, create AudioLoopback instance.
    public initAudioLoopback(): void {
      try {
        // Check whether the current system supports hardware in-ear monitor cancellation mode.
        let isSupported = audio.getAudioManager().getStreamManager().isAudioLoopbackSupported(this.mode);
        if (isSupported) {
          audio.createAudioLoopback(this.mode)
            .then((loopback) => {
              this.audioLoopback = loopback;
            })
            .catch((err: BusinessError) => {
              logger.error(`Invoke createAudioLoopback failed, code is ${err.code}, message is ${err.message}.`);
            });
        }
      } catch (error) {
        let err = error as BusinessError;
        logger.error(`Failed to use isAudioLoopbackSupported, code=${err.code}, message=${err.message}`);
      }
    }
    ```
  - Obtain the audio monitoring state via the getStatus() method of AudioLoopback. When the monitoring state is AVAILABLE_IDLE, it indicates that audio monitoring is available. At this point, you can call the enable() method with the parameter true passed in to enable audio monitoring.
    ```
    // Set up a listening event and enable audio feedback.
    public async enable(): Promise<void> {
      // ...
    
      try {
        let status = await this.audioLoopback.getStatus();
        if (status === audio.AudioLoopbackStatus.AVAILABLE_IDLE) {
          // Enable in-ear monitor.
          await this.audioLoopback.enable(true)
            .then((isSuccess: boolean) => {
              if (isSuccess) {
                this.setAudioReverbPreset(audio.AudioLoopbackReverbPreset.ORIGINAL);
                this.setEqualizerPreset(audio.AudioLoopbackEqualizerPreset.FULL);
              }
            })
            .catch((err: BusinessError) => {
              logger.error(`Audio loopback enable failed. code=${err.code}, message=${err.message}`);
            })
        } else {
          this.statusChangeCallback(status);
        }
      } catch (err) {
        logger.error(`code is ${err.code}, message is ${err.message}.`);
      }
    }
    ```
  - When the monitoring state is AVAILABLE_RUNNING, it indicates that audio monitoring is currently active. To disable audio monitoring, call the enable() method and pass false as the parameter.
    ```
    // Disable audio playback, close monitoring event.
    public async disable(): Promise<void> {
      // ...
      try {
        let status = await this.audioLoopback.getStatus();
        if (status === audio.AudioLoopbackStatus.AVAILABLE_RUNNING) {
          // Disable in-ear monitor.
          await this.audioLoopback.enable(false)
            .then((isSuccess: boolean) => {
              if (isSuccess) {
                // Close monitoring.
                this.audioLoopback?.off('statusChange', this.statusChangeCallback);
              }
            })
            .catch((err: BusinessError) => {
              logger.error(`Audio loopback enable failed. code=${err.code}, message=${err.message}`);
            })
        } else {
          this.statusChangeCallback(status);
        }
      } catch (err) {
        logger.error(`Invoke disable failed, code is ${err.code}, message is ${err.message}.`);
      }
    }
    ```
  - Call the setVolume() method to adjust the audio monitoring volume.
    ```
    // Set audio playback volume.
    public async setVolume(volume: number): Promise<void> {
      // ...
      try {
        await this.audioLoopback.setVolume(volume);
        logger.info(`Invoke setVolume ${volume} succeeded.`);
      } catch (err) {
        logger.error(`Invoke setVolume failed, code is ${err.code}, message is ${err.message}.`);
      }
    }
    ```
2. Create an AVRecorder.
  - Call the media.createAVRecorder() method to create an AVRecorder instance.
    ```
    private avRecorder: media.AVRecorder | undefined = undefined;
    
    // Create an avRecorder instance.
    public async initAVRecorder() {
      try {
        this.avRecorder = await media.createAVRecorder();
      } catch (err) {
        let error: BusinessError = err as BusinessError;
        logger.error(`Failed to create avRecorder, error code: ${error.code}, message: ${error.message}`);
      }
    }
    ```
  - Call the prepare() method to set the audio encoding bit rate, number of audio channels, encoding format, sampling rate, and container format.
    ```
    // Configure audio recording parameters.
    public prepareAVRecorder(uiContext: Context) {
      // Audio recording configuration file.
      let avProfile: media.AVRecorderProfile = {
        audioBitrate: 112000, // Audio Bit Rate.
        audioChannels: 2, // Number of audio channels.
        audioCodec: media.CodecMimeType.AUDIO_AAC, // Audio encoding format.
        audioSampleRate: 48000, // Audio sampling rate.
        fileFormat: media.ContainerFormatType.CFT_MPEG_4A // Container format.
      };
    
      const context: Context = uiContext;
      let filePath: string = context.filesDir + '/example.mp3';
      try {
        let audioFile: fileIo.File = fileIo.openSync(filePath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
        let fileFd: number = audioFile?.fd as number;
        // Parameter settings for audio recording.
        let avConfig: media.AVRecorderConfig = {
          audioSourceType: media.AudioSourceType.AUDIO_SOURCE_TYPE_MIC, // Audio input source, set as microphone here
          profile: avProfile,
          url: 'fd://' + fileFd
        };
        AppStorage.setOrCreate('fdSrc', fileFd);
        if(!this.avRecorder) {
          return;
        }
        if (this.avRecorder.state === 'idle' || this.avRecorder.state === 'stopped') {
          this.avRecorder.prepare(avConfig, (err: BusinessError) => {
            if (!err) {
              this.startRecorder();
            }
          });
        }
      } catch (error) {
        let err = error as BusinessError;
        logger.error(`Failed to open file, error code: ${err.code}, message: ${err.message}`);
      }
    }
    ```
  - Call the start() method to start audio recording.
    ```
    // Start recording.
    public startRecorder() {
      // ...
      this.avRecorder.start((err: BusinessError) => {
        if (!err) {
          logger.info('Succeeded in start avRecorder');
        }
      });
    }
    ```
  - Call the pause() method to pause audio recording.
    ```
    // Pause recording.
    public pauseRecorder() {
      // ...
      this.avRecorder.pause((err: BusinessError) => {
        if (!err) {
          logger.info('Succeeded in pause avRecorder');
        }
      });
    }
    ```
  - Call the resume() method to resume audio recording.
    ```
    // Resume recording.
    public resumeRecorder() {
      // ...
      this.avRecorder.resume((err: BusinessError) => {
        if (!err) {
          logger.info('Succeeded in resume avRecorder');
        }
      });
    }
    ```
  - Call the stop() method to stop audio recording.
    ```
    // Stop recording.
    public stopRecorder() {
      // ...
      this.avRecorder.stop((err: BusinessError) => {
        if (!err) {
          logger.info('Succeeded in stop avRecorder');
        }
      });
    }
    ```
  - Call the release() method to release audio recording resources.
    ```
    // Release audio recording resources.
    public releaseRecorder() {
      // ...
      this.avRecorder.release((err: BusinessError) => {
        if (!err) {
          logger.info('Succeeded in release avRecorder');
        }
      });
    }
    ```
3. Create an AVPlayer.
  - Call the media.createAVPlayer() method to create an AVPlayer instance.
    ```
    private avPlayer: media.AVPlayer | undefined = undefined;
    
    // Initialize and create an AVPlayer instance.
    async initAVPlayer(fd: number, isPlay: boolean): Promise<void> {
      try {
        this.avPlayer = await media.createAVPlayer();
        await this.setAVPlayerCallback(isPlay);
        this.avPlayer.fdSrc = { fd: fd };
      } catch (error) {
        let err = error as BusinessError;
        logger.error(`AVPlayer init fail. code=${err.code}, message=${err.message}`);
      }
    }
    ```
  - Call the play() method to play the recorded audio.
    ```
    // Play audio.
    play(): void {
      // ...
      this.avPlayer.play()
        .catch(() => {
          logger.error('AVPlayerController play error!');
        })
    }
    ```
  - Call the pause() method to pause the playback audio.
    ```
    // Pause playback.
    pause(): void {
      // ...
      this.avPlayer.pause()
        .catch(() => {
          logger.error('AVPlayerController pause error!');
        })
    }
    ```
  - Call the release() method to release the playback resources.
    ```
    // Destruction of playback resources.
    release(): void {
      // ...
      this.avPlayer.release()
        .catch(() => {
          logger.error('AVPlayerController release error!');
        });
    }
    ```
4. After the recording button is touched on the page, the user is requested to authorize the microphone permission. AudioLoopback is then used to enable audio monitoring, and AVRecorder is simultaneously used to record the audio.
  - Enable audio monitoring and record audio.
    The
    @ohos.abilityAccessCtrl
    API provides permission verification and management capabilities for apps. Use the
    requestPermissionsFromUser()
    API to display a dialog box to request the user to authorize the microphone permission.
    ```
    // Pull up the pop-up box and request user authorization.
    atManager.requestPermissionsFromUser(this.getUIContext().getHostContext(), ['ohos.permission.MICROPHONE'])
      .then((data) => {
        if (data.authResults[0] !== 0) {
          return;
        }
        this.capturesStart();
      })
      .catch((err: BusinessError) => {
        logger.error(`requestPermissionsFromUser fail. err.code=${err.code}, err.message=${err.message}`);
      });
    ```
    Call the custom **capturesStart()** method, call the **enable()** method of **AudioLoopback** to enable audio monitoring, and call **prepareAVRecorder()** method to record the audio in the earphones.
    ```
    // Start collecting audio.
    capturesStart() {
      try {
        // Enable in-ear monitor.
        if (this.isArkTS) {
          this.audioLoopbackController.enable();
        } else {
          // ...
        }
        this.recorderController.prepareAVRecorder(this.getUIContext().getHostContext()!); // Start recording.
        this.recordSec = 0; // Initialize recording duration.
        this.showTime = '00:00:00'; // Initialize audio capture time.
        this.recordState = CommonConstants.PLAY_STARTED; // Start recording status.
        clearInterval(this.interval); // Clear timer.
        this.interval = setInterval(async () => {
          // ...
          this.recordSec++;
          this.showTime = FormatTimeTools.getTimesBySecond(this.recordSec); // Audio acquisition time conversion
        }, 1000)
      } catch (error) {
        let err = error as BusinessError;
        logger.error(`AudioRecording:audioCapturer start err.code = ${err.code}, err.message=${err.message}`);
      }
    }
    ```
  - Pause recording.
    Define the **capturesPause()** method, in which **pauseRecorder()** is called to pause audio recording and **disable()** is called to disable audio monitoring.
    ```
    // Pause audio capture.
    capturesPause() {
      try {
        clearInterval(this.interval);
        this.recordState = CommonConstants.PLAY_PAUSED;
        this.recorderController.pauseRecorder(); // Pause recording.
        // Disable in-ear monitor.
        if (this.isArkTS) {
          this.audioLoopbackController.disable();
        } else {
          // ...
        }
      } catch (error) {
        let err = error as BusinessError;
        logger.error(`AudioRecording:audioCapturer stop. err.code=${err.code}, err.message=${err.message}`);
      }
    }
    ```
  - Continue recording.
    Define the
    capturesContinue()
    method, call
    enable()
    to restart audio monitoring, and call
    resumeRecorder()
    to resume recording.
    ```
    // Continue to collect.
    capturesContinue() {
      try {
        // ...
        this.recordState = CommonConstants.PLAY_CONTINUED;
        // Enable in-ear monitor.
        if (this.isArkTS) {
          this.audioLoopbackController.enable();
        } else {
          // ...
        }
        this.recorderController.resumeRecorder(); // Resume recording
        this.interval = setInterval(async () => {
          // ...
          this.recordSec++;
          this.showTime = FormatTimeTools.getTimesBySecond(this.recordSec);
        }, 1000);
      } catch (err) {
        logger.error(`AudioRecording:audioCapturer start err = ${JSON.stringify(err)}`);
      }
    }
    ```
  - Adjust the audio monitoring volume.
    In the
    onChange()
    event of the
    Slider
    component, call the
    setVolume()
    method of
    audioLoopbackController
    and pass the value to adjust the audio monitoring volume.
    ```
    Slider({
      min: 0,
      max: 1,
      step: 0.1,
      value: this.volumeValue,
    })
      .width('75%')
      .onChange((value: number) => {
        this.volumeValue = value;
        if (this.isArkTS) {
          this.audioLoopbackController.setVolume(value);
        } else {
          // ...
        }
      })
    ```
  - Stop recording.
    Define the
    capturesStop()
    method, call the
    stopRecorder()
    method to stop recording, and call the
    disable()
    method to disable audio monitoring.
    ```
    // Stop audio collection
    capturesStop() {
      clearInterval(this.interval);
      this.recorderController.stopRecorder(); // Stop recording.
      // Disable in-ear monitor.
      if (this.isArkTS) {
        this.audioLoopbackController.disable();
      } else {
        // ...
      }
    }
    ```
5. Play the audio.
  - Initialize the AVPlayer instance and pass the audio resource handle.
    ```
    private avPlayerController: AVPlayerController = new AVPlayerController();
    private fdSrc: number | undefined = 0;
    
    aboutToAppear(): void {
      this.fdSrc = AppStorage.get('fdSrc') as number;
      this.avPlayerController.initAVPlayer(this.fdSrc, false);
    }
    ```
  - In the click event, call the play() or pause() method of avPlayerController to play or pause the audio resource.
    ```
    Column() {
      // ...
    }
    // ...
    .onClick(() => {
      this.isPlay = !this.isPlay;
      if (this.fdSrc) {
        this.isPlay ? this.avPlayerController.play() : this.avPlayerController.pause();
      }
    })
    ```

#### Audio Monitoring Based on OHAudio

#### When to Use

Tap **OHAudio**, connect to wired or Bluetooth earphones, and tap the recording button to enable audio monitoring. After enabling audio monitoring, developers can hear their own voice or surrounding sounds in the earphones through the microphone, record audio in the earphones, and adjust the audio monitoring volume using the slider. After the recording is complete, the playback page is displayed, and the recorded audio resource is played. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/jzArRnGaT-ycHMBwoetlUg/en-us_image_0000002795564000.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=667B19B5FE24629AA9366D276E4CB1EABE16764A2E7867BF943A06F421BFB9AB)

#### How to Implement

Implementing audio monitoring on the C/C++ side relies on the low-latency mode provided by **OHAudio** for recording and playback.

1. Use native_audiocapturer to collect microphone data and write the data to the data transit area between audio recording and playback, that is, the public buffer of audio.
2. Read the public buffer of audio and play the audio via native_audiorenderer to implement audio monitoring.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/nHyoJFO8QnWEfw9bX1IHgA/en-us_image_0000002795404056.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=9230F122196F397C530C112820EE1F83CE6E7998F39369DC0435516920336FE0)

#### How to Develop

1. Record audio data.
  - Call OH_AudioStreamBuilder_Create() and specify the audio stream type of OH_AudioStream_Type as AUDIOSTREAM_TYPE_CAPTURER to create an audio stream builder instance of the input type. Then set the attributes of the input audio stream, including sample rate, channel count, low-latency mode, sample format, encoding type, and working scenario.
    ```
    static napi_value AudioCapturerInit(napi_env env, napi_callback_info info) {
        if (audioCapturer) {
            OH_AudioCapturer_Release(audioCapturer);
            OH_AudioStreamBuilder_Destroy(builder);
            audioCapturer = nullptr;
            builder = nullptr;
        }
        codecUserData = new CodecUserData();
    
        // Create builder.
        OH_AudioStream_Type type = AUDIOSTREAM_TYPE_CAPTURER;
        // Create an audio stream constructor of input type.
        OH_AudioStreamBuilder_Create(&builder, type);
        // Set the sampling rate of the audio stream.
        OH_AudioStreamBuilder_SetSamplingRate(builder, g_samplingRate);
        // Set the number of channels for the audio stream.
        OH_AudioStreamBuilder_SetChannelCount(builder, g_channelCount);
        // Set up low-latency audio streaming.
        OH_AudioStreamBuilder_SetLatencyMode(builder, AUDIOSTREAM_LATENCY_MODE_FAST);
        // Set the sampling format of the audio stream.
        OH_AudioStreamBuilder_SetSampleFormat(builder, AUDIOSTREAM_SAMPLE_S16LE);
        // Set the encoding type of the audio stream.
        OH_AudioStreamBuilder_SetEncodingType(builder, AUDIOSTREAM_ENCODING_TYPE_RAW);
        // Set a working scenario for inputting audio streams.
        OH_AudioStreamBuilder_SetCapturerInfo(builder, AUDIOSTREAM_SOURCE_TYPE_MIC);
        // ...
        
        // Create OH_AudioCapturer.
        OH_AudioStreamBuilder_GenerateCapturer(builder, &audioCapturer);
        return nullptr;
    }
    ```
  - Call OH_AudioCapturer_Start() to start the audio capturer to obtain audio data.
    ```
    static napi_value AudioCapturerStart(napi_env env, napi_callback_info info) {
        // start
        OH_AudioCapturer_Start(audioCapturer);
        return nullptr;
    }
    ```
  - Call OH_AudioCapturer_Pause() to pause the audio stream input.
    ```
    static napi_value AudioCapturerPause(napi_env env, napi_callback_info info) {
        OH_AudioCapturer_Pause(audioCapturer);
        return nullptr;
    }
    ```
  - Call OH_AudioCapturer_Stop() to stop the audio capturer and the audio stream input.
    ```
    static napi_value AudioCapturerStop(napi_env env, napi_callback_info info) {
        OH_AudioCapturer_Stop(audioCapturer);
        return nullptr;
    }
    ```
  - Call OH_AudioCapturer_Release() to release the input audio stream and OH_AudioStreamBuilder_Destroy() to destroy the input audio stream builder.
    ```
    static napi_value AudioCapturerRelease(napi_env env, napi_callback_info info) {
        if (audioCapturer) {
            OH_AudioCapturer_Release(audioCapturer);
            if (builder) {
                OH_AudioStreamBuilder_Destroy(builder);
            }
            audioCapturer = nullptr;
            builder = nullptr;
        }
        // ...
        return nullptr;
    }
    ```
2. Play the audio data.
  - Call OH_AudioStreamBuilder_Create() and set OH_AudioStream_Type to AUDIOSTREAM_TYPE_RENDERER to create an audio stream builder instance of the output type. Set the sampling rate, number of audio channels, low latency mode, audio playback callback frame length, sampling format, encoding type, and working scenario of the output audio stream.
    ```
    static napi_value AudioRendererInit(napi_env env, napi_callback_info info) {
        if (audioRenderer) {
            OH_AudioRenderer_Release(audioRenderer);
            OH_AudioStreamBuilder_Destroy(rendererBuilder);
    
            audioRenderer = nullptr;
            rendererBuilder = nullptr;
        }
    
        // Create an audio stream builder of output type.
        OH_AudioStream_Type type = AUDIOSTREAM_TYPE_RENDERER;
        OH_AudioStreamBuilder_Create(&rendererBuilder, type);
    
        // Set the sampling rate of the audio stream.
        OH_AudioStreamBuilder_SetSamplingRate(rendererBuilder, g_samplingRate);
        // Set the number of channels for the audio stream.
        OH_AudioStreamBuilder_SetChannelCount(rendererBuilder, g_channelCount);
        // Set up low-latency audio streaming.
        OH_AudioStreamBuilder_SetLatencyMode(rendererBuilder, AUDIOSTREAM_LATENCY_MODE_FAST);
        OH_AudioStreamBuilder_SetFrameSizeInCallback(rendererBuilder, 2500);
        // Set the sampling format of the audio stream.
        OH_AudioStreamBuilder_SetSampleFormat(rendererBuilder, AUDIOSTREAM_SAMPLE_S16LE);
        // Set the working scenario for outputting audio streams.
        OH_AudioStreamBuilder_SetRendererInfo(rendererBuilder, AUDIOSTREAM_USAGE_MUSIC);
        OH_AudioStreamBuilder_SetRendererWriteDataCallback(rendererBuilder, AudioRendererOnWriteData, codecUserData);
    
        // Create an instance of output audio stream.
        OH_AudioStreamBuilder_GenerateRenderer(rendererBuilder, &audioRenderer);
        g_readEnd = false;
        g_rendererLowLatency = false;
        return nullptr;
    }
    ```
  - Call OH_AudioRenderer_Start() to output audio data.
    ```
    static napi_value AudioRendererStart(napi_env env, napi_callback_info info) {
        g_readEnd = false;
        // start
        OH_AudioRenderer_Start(audioRenderer);
        return nullptr;
    }
    ```
  - Call OH_AudioRenderer_Pause() to pause the output of audio data.
    ```
    static napi_value AudioRendererPause(napi_env env, napi_callback_info info) {
        g_readEnd = false;
        OH_AudioRenderer_Pause(audioRenderer);
        return nullptr;
    }
    ```
  - Call OH_AudioRenderer_SetVolume() to set the volume of the audio stream.
    ```
    static napi_value AudioRendererSetVolume(napi_env env, napi_callback_info info) {
        size_t argc = 1;
        napi_value args[1] = {nullptr};
        napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
        double volume = 1;
        napi_get_value_double(env, args[0], &volume);
        OH_AudioRenderer_SetVolume(audioRenderer, volume);
        return nullptr;
    }
    ```
  - Call OH_AudioRenderer_Stop() to stop the output of audio streams.
    ```
    static napi_value AudioRendererStop(napi_env env, napi_callback_info info) {
        g_readEnd = false;
        OH_AudioRenderer_Stop(audioRenderer);
        return nullptr;
    }
    ```
  - Call OH_AudioRenderer_Release() to release the output audio stream resources, and call OH_AudioStreamBuilder_Destroy() to destroy the output audio stream builder.
    ```
    static napi_value AudioRendererRelease(napi_env env, napi_callback_info info) {
        if (audioRenderer) {
            OH_AudioRenderer_Release(audioRenderer);
            OH_AudioStreamBuilder_Destroy(rendererBuilder);
            audioRenderer = nullptr;
            rendererBuilder = nullptr;
        }
        return nullptr;
    }
    ```
3. Tap the recording button on the screen, use the method defined on the C/C++ side to enable or disable audio monitoring, and use the AVRecorder to record audio.
  - Enable audio monitoring and record audio.
    Call the
    audioCapturesStart()
    method to obtain audio data, call the
    audioRendererStart()
    method to output the audio data through earphones for listening, and call the
    prepareAVRecorder()
    method to record the monitoring audio.
    ```
    // Start collecting audio.
    capturesStart() {
      try {
        // Enable in-ear monitor.
        if (this.isArkTS) {
          // ...
        } else {
          nativeRecord.audioCapturesStart();
          nativeRecord.audioRendererStart();
        }
        this.recorderController.prepareAVRecorder(this.getUIContext().getHostContext()!); // Start recording.
        this.recordSec = 0; // Initialize recording duration.
        this.showTime = '00:00:00'; // Initialize audio capture time.
        this.recordState = CommonConstants.PLAY_STARTED; // Start recording status.
        clearInterval(this.interval); // Clear timer.
        this.interval = setInterval(async () => {
          // ...
          this.recordSec++;
          this.showTime = FormatTimeTools.getTimesBySecond(this.recordSec); // Audio acquisition time conversion
        }, 1000)
      } catch (error) {
        let err = error as BusinessError;
        logger.error(`AudioRecording:audioCapturer start err.code = ${err.code}, err.message=${err.message}`);
      }
    }
    ```
  - Pause recording.
    Call
    pauseRecorder()
    to pause audio recording, call
    audioCapturesPause()
    and
    audioRendererPause()
    to pause audio input and output, and disable audio monitoring.
    ```
    // Pause audio capture.
    capturesPause() {
      try {
        clearInterval(this.interval);
        this.recordState = CommonConstants.PLAY_PAUSED;
        this.recorderController.pauseRecorder(); // Pause recording.
        // Disable in-ear monitor.
        if (this.isArkTS) {
          // ...
        } else {
          nativeRecord.audioCapturesPause();
          nativeRecord.audioRendererPause();
        }
      } catch (error) {
        let err = error as BusinessError;
        logger.error(`AudioRecording:audioCapturer stop. err.code=${err.code}, err.message=${err.message}`);
      }
    }
    ```
  - Continue recording.
    Call
    audioCapturesStart()
    and
    audioRendererStart()
    to obtain and output audio data, enable audio monitoring, and call
    resumeRecorder()
    to resume recording.
    ```
    // Continue to collect.
    capturesContinue() {
      try {
        // ...
        this.recordState = CommonConstants.PLAY_CONTINUED;
        // Enable in-ear monitor.
        if (this.isArkTS) {
          // ...
        } else {
          nativeRecord.audioCapturesStart();
          nativeRecord.audioRendererStart();
        }
        this.recorderController.resumeRecorder(); // Resume recording
        this.interval = setInterval(async () => {
          // ...
          this.recordSec++;
          this.showTime = FormatTimeTools.getTimesBySecond(this.recordSec);
        }, 1000);
      } catch (err) {
        logger.error(`AudioRecording:audioCapturer start err = ${JSON.stringify(err)}`);
      }
    }
    ```
  - Adjust the monitoring audio volume.
    In the
    onChange()
    event of the
    Slider
    component, call the
    audioRendererSetVolume()
    method and pass the value to set the monitoring audio volume.
    ```
    Slider({
      min: 0,
      max: 1,
      step: 0.1,
      value: this.volumeValue,
    })
      .width('75%')
      .onChange((value: number) => {
        this.volumeValue = value;
        if (this.isArkTS) {
          // ...
        } else {
          nativeRecord.audioRendererSetVolume(value);
        }
      })
    ```
  - Stop recording.
    Call the
    stopRecorder()
    method to stop recording, and call the
    audioCapturesStop()
    and
    audioRendererStop()
    methods to stop inputting and outputting audio stream data, respectively, and disable audio monitoring.
    ```
    // Stop audio collection
    capturesStop() {
      clearInterval(this.interval);
      this.recorderController.stopRecorder(); // Stop recording.
      // Disable in-ear monitor.
      if (this.isArkTS) {
        // ...
      } else {
        nativeRecord.audioCapturesStop();
        nativeRecord.audioRendererStop();
      }
    }
    ```
4. For details about audio playback, see Play the audio in "Audio Monitoring Based on AudioLoopback".

#### Sample Code

- Audio Monitoring

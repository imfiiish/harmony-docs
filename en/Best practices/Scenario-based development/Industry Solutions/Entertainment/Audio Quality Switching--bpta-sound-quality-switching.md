---
title: "Audio Quality Switching"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-sound-quality-switching
fileName: bpta-sound-quality-switching
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:43"
---
# Audio Quality Switching

#### Overview

In music playback apps, switching the same song across different audio quality is a common feature. The compression mode of audio files is one of the key factors that affect the audio quality. The following table compares the audio quality of different compression modes.

| Type | Representative Format | Playback Capability | Description |
| --- | --- | --- | --- |
| Uncompressed | PCM/WAV | PCM: AudioRenderer WAV: AVPlayer | High-fidelity, large file size. |
| Lossless compression | FLAC/APE | AVPlayer | Raw data can be restored. |
| Lossy compression | MP3/AAC | AVPlayer | Small file size, audio quality loss. |

The audio quality can be switched between uncompressed, lossless, and lossy compression. According to the supported playback capabilities, the essence of audio quality switching is the playback switching between [AudioRenderer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) and [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer), and the playback switching between **AVPlayer** and **AVPlayer** (that is, switching between different audio formats using **AVPlayer**).

This topic describes how to implement the following audio quality switching scenarios:

- Switching Between AudioRenderer and AVPlayer
- Switching Between AVPlayer and AVPlayer

#### Switching Between AudioRenderer and AVPlayer

#### When to Use

This section describes how to switch between the PCM format and MP3 format of an audio file. After the switching, the audio playback progress remains the same, that is, the audio file is seamlessly played.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/8MDoi8U_Rdi12dgXQOnE4w/en-us_image_0000002823964723.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FB336732E5F4A66707B526CC5396EFD7CDC9A26F7E05144B990CCD32B874BB3)

#### How to Implement

1. To play PCM files using AudioRenderer, specifically during a transition from standard MP3 to lossless PCM, a new offset position is calculated according to the jumped timestamp. When audio data is read next time, the reading operation will start from this offset position, and AudioRenderer can then realize playback jumping to the specified position.
2. To play PCM files using AVPlayer, specifically during a transition from lossless PCM to standard MP3, the seek() API of AVPlayer can be used to directly jump to the corresponding timestamp position for playback.

#### How to Develop

1. Define the following methods in the MediaTools class:
  - msToCountdownTime(): converts the current millisecond number to the minute format.
  - getMsFromByteLength(): converts the byte length to the playback time length.
  - getOffsetFromTime(): converts the playback time length to the byte length.
  ```
  export class MediaTools {
    // ...
  
    static msToCountdownTime(ms: number): string {
      if (!ms) {
        return '00:00';
      }
      const days = Math.floor(ms / (1000 * 60 * 60 * 24));
      const hours = Math.floor((ms % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
      const minutes = Math.floor((ms % (1000 * 60 * 60)) / (1000 * 60));
      const seconds = Math.floor((ms % (1000 * 60)) / 1000);
      return `${(days ? MediaTools.fill(days) + ':' : '')}${(hours ? MediaTools.fill(hours) + ':' : '')}
        ${MediaTools.fill(minutes)}:${MediaTools.fill(seconds)} `.trim();
    }
  
    static getMsFromByteLength(byteLength: number): number {
      return 1000 * (byteLength / SECOND_BUFFER_WALK);
    }
  
    static getOffsetFromTime(curMs: number) {
      return (curMs / 1000) * SECOND_BUFFER_WALK;
    }
  }
  ```
2. Define the following methods in the AVPlayerController class:
  - reset(): calls the reset() method of the AVPlayer instance to reset the playback.
  - pause(): calls the pause() method of the AVPlayer instance to pause playback.
  - seek(): calls the seek() method of the AVPlayer instance to jump to a specific playback position.
  ```
  export class AVPlayerController {
    // ...
  
    reset(fd: number, offset: number, length: number): void {
      this.currentTime = AppStorage.get('progress') as number;
      this.isReset = true;
      this.avPlayer?.reset(() => {
        if (this.avPlayer != undefined) {
          this.avPlayer.fdSrc = { fd: fd, offset: offset, length: length };
        }
      })
    }
    // ...
  
    // Pause playback
    pause(): void {
      this.avPlayer?.pause().catch(() => {
        Logger.error('AVPlayerController pause error!');
      })
    }
  
    // Jump to playback
    seek(currentTime: number): void {
      this.avPlayer?.seek(currentTime, media.SeekMode.SEEK_NEXT_SYNC);
    }
    // ...
  }
  ```
3. Define the following methods in the AudioRendererController class:
  - initAudioRenderer(): initializes and obtains the AudioRenderer instance.
  - setWriteDataCallback(): writes audio data.
  - start(): calls the start() method of AudioRenderer to start the audio renderer.
  - pause(): calls the pause() method of AudioRenderer to pause audio rendering.
  - seek(): saves the current playback progress, time conversion, and byte length, which are used for AudioRenderer to jump to a specified position.
  ```
  export class AudioRendererController {
    // ...
    // Initialization AudioRenderer
    public async initAudioRenderer(fd: number, offset: number, length: number): Promise<void> {
      this.fd = fd; // File descriptor
      this.offset = offset; // Start offset
      this.currentOffset = offset; // Current offset
      this.length = length; // File length
      // Audio stream information
      let audioStreamInfo: audio.AudioStreamInfo = {
        samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000, // Audio file sampling rate
        channels: audio.AudioChannel.CHANNEL_2, // Number of audio file channels
        sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE, // Audio sampling format
        encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW // Audio encoding format
      };
      // AudioRenderer information
      let audioRendererInfo: audio.AudioRendererInfo = {
        usage: audio.StreamUsage.STREAM_USAGE_MUSIC, // Audio stream usage type
        rendererFlags: 0 // Audio renderer flag
      };
      // AudioRenderer options information
      let audioRendererOptions: audio.AudioRendererOptions = {
        streamInfo: audioStreamInfo,
        rendererInfo: audioRendererInfo
      };
      // Get audio renderer
      await audio.createAudioRenderer(audioRendererOptions).then((data) => {
        this.audioRenderer = data;
        if (this.audioRenderer !== undefined) {
          try {
            // Set the focus model to independent focus mode
            this.audioRenderer.setInterruptMode(audio.InterruptMode.INDEPENDENT_MODE);
            this.setWriteDataCallback(); // Write audio data
          } catch (error) {
            Logger.error('createAudioRenderer is calling.');
          }
        }
      });
      // Convert the file length to the corresponding number of milliseconds and store it in AppStorage.
      AppStorage.setOrCreate('progressMax', MediaTools.getMsFromByteLength(this.length));
      // Convert the file length to the corresponding number of milliseconds, then convert it to a timestamp and store it in AppStorage.
      AppStorage.setOrCreate('totalTime', MediaTools.msToCountdownTime(MediaTools.getMsFromByteLength(this.length)));
    }
  
    // Write audio data
    private setWriteDataCallback(): void {
      try {
        // Listening for audio data writing
        this.audioRenderer?.on('writeData', (buffer) => {
          if (this.currentOffset - this.offset >= this.length) {
            this.currentOffset = this.offset;
            this.seek(0);
          }
          let options: ReadOptions = {
            offset: this.currentOffset,
            length: buffer.byteLength
          };
          let bufferLength = fileIo.readSync(this.fd, buffer, options);
          this.currentOffset += buffer.byteLength;
          let processOffset = this.currentOffset - this.offset;
  
          if (this.offset + this.length <= this.currentOffset) {
            let view = new DataView(buffer);
            Logger.info('currentOffset : ' + this.currentOffset + '  endOffset:' + (this.offset + this.length) +
              ' bufferLength:' + bufferLength);
            for (let i = bufferLength - 1; i > processOffset - this.length; i--) {
              view.setUint8(i, 0);
            }
          }
  
          let curMs = MediaTools.getMsFromByteLength(processOffset);
          AppStorage.setOrCreate('progress', curMs);
          AppStorage.setOrCreate('currentTime', MediaTools.msToCountdownTime(curMs));
        })
      } catch (error) {
        Logger.error('setWriteDataCallback is failed. ' + error);
      }
    }
  
  
    public async start(): Promise<void> {
      if (this.audioRenderer !== undefined) {
        // Audio state
        let stateGroup = [audio.AudioState.STATE_PREPARED, audio.AudioState.STATE_PAUSED, audio.AudioState.STATE_STOPPED];
        if (stateGroup.indexOf(this.audioRenderer.state.valueOf()) === -1) {
          return;
        }
        // Starting the AudioRenderer
        this.audioRenderer.start((err: BusinessError) => {
          // ...
        });
      }
    }
  
    public pause(): void {
      if (this.audioRenderer !== undefined) {
        if (this.audioRenderer.state.valueOf() !== audio.AudioState.STATE_RUNNING) {
          return;
        }
       // Pause Audio rendering
        this.audioRenderer.pause((err: BusinessError) => {
          // ...
        });
      }
    }
    // Jump to playback
    public seek(ms: number): void {
      this.curMs = ms;
      AppStorage.setOrCreate('progress', this.curMs);
      AppStorage.setOrCreate('currentTime', MediaTools.msToCountdownTime(this.curMs));
      this.currentOffset = this.offset + MediaTools.getOffsetFromTime(this.curMs);
    }
    // ...
  }
  ```
4. Define the following methods in the PlayerController class:
  - changeType(): passes the RawFileDescriptor audio resource descriptor and determines whether to use AudioRenderer or AVPlayer to play the audio based on the value of audioType.
  - seek(): calls the seek() method of AVPlayerController or AudioRendererController based on the return value of isAVPlayer() to jump to a specified position to play the audio resource.
  - isAVPlayer(): determines whether to use AVPlayer to play audio resources.
  ```
  export class PlayerController {
    // ...
    // Modifying the audio format
    changeType(rawFileDescriptor: resourceManager.RawFileDescriptor, audioType: AudioType) {
      try {
        this.rawFileDescriptor = rawFileDescriptor;
        if (audioType === 1 || audioType === 2) {
          this.audioRendererController?.pause(); // Pause AudioRenderer playback
          // Reset AVPlayer playback
          this.avPlayerController?.reset(this.rawFileDescriptor.fd, this.rawFileDescriptor.offset,
            this.rawFileDescriptor.length);
        } else {
          this.avPlayerController?.pause(); // Pause AVPlayer playback
          if (this.audioRendererController === undefined) {
            this.audioRendererController = new AudioRendererController();
          }
          // Create an AudioRenderer instance and listen for audio data writing
          this.audioRendererController.initAudioRenderer(this.rawFileDescriptor.fd, this.rawFileDescriptor.offset,
            this.rawFileDescriptor.length).then(() => {
            this.audioRendererController?.start(); // Start AudioRenderer audio render
          });
        }
        this.currentType = audioType;
      } catch (error) {
        Logger.error('changeType error!');
      }
    }
    // ...
    // Determine the return value of isAVPlayer() and call the corresponding seek() method
    seek(currentTime: number): void {
      if (this.isAVPlayer()) {
        this.avPlayerController?.seek(currentTime);
      } else {
        this.audioRendererController?.seek(currentTime);
      }
    }
    // ...
    // Determine whether to use AVPlayer for playback
    isAVPlayer(): boolean {
      return this.currentType === 1 || this.currentType === 2;
    }
  }
  ```
5. Customize the changeType() event. Obtain the audio resources in the resources/rawfile directory via getRawfd(), pass the acquired data into the changeType() method of PlayerController, then call the seek() method of playerController and pass in the current slider progress value for playing.
  ```
  private changeType(songSrc: string, audioType: AudioType): void {
    let current: number = this.value;
    this.getUIContext().getHostContext()?.resourceManager.getRawFd(songSrc).then((rawFileDescriptor) => {
      this.playerController.changeType(rawFileDescriptor, audioType);
      this.playerController.seek(current);
    }).catch((error: BusinessError) => {
      Logger.error(`resourceManager error code ${error.code} message ${error.message}`);
    });
  }
  ```
  Add a click event to the corresponding **MenuItem** child component, and call the **changeType()** method to pass the audio resource file path and **audioType** to implement the switchover between the PCM and MP3 formats of audio resources, that is, the playback switchover between **AudioRenderer** and **AVPlayer**.
  ```
  Menu() {
    MenuItem({
      content: $r('app.string.standard_quality'),
    }).onClick(() => {
      if (this.index === 0) {
        return;
      }
      this.text = $r('app.string.standard_quality');
      this.index = 0;
      this.changeType(this.songData.src + AudioName.MP3, AudioType.MP3);
      this.isPlay = true;
    })
    // ...
    MenuItem({
      content: $r('app.string.pcm_high_quality'),
    })
      .onClick(() => {
        if (this.index === 2) {
          return;
        }
        this.text = $r('app.string.pcm_high_quality');
        this.index = 2;
        this.changeType(this.songData.src + AudioName.PCM, AudioType.PCM);
        this.isPlay = true;
      })
  }
  // ...
  ```

#### Switching Between AVPlayer and AVPlayer

#### When to Use

This section describes how to switch between the FLAC format and MP3 format of an audio file. After the switching, the audio playback progress remains the same, that is, the audio file is seamlessly played.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/wOhphoQOSB-XyeDYuO4UGw/en-us_image_0000002795564670.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=55F62C9D3CD9FD51C20D86E56CBC9E9BEE8E87311C944013CEF6FDB088ED14CF)

#### How to Implement

Use the same **AVPlayer** instance to play FLAC files and MP3 files. After each switchover, reset **AVPlayer**, reset the audio resource URL, and then use the **seek()** API of **AVPlayer** to jump directly to the corresponding timestamp position for playback.

#### How to Develop

1. Call the custom changeType() method in the click event of the MenuItem component and pass the audio resource file path and audioType.
  ```
  Menu() {
    MenuItem({
      content: $r('app.string.standard_quality'),
    }).onClick(() => {
      if (this.index === 0) {
        return;
      }
      this.text = $r('app.string.standard_quality');
      this.index = 0;
      this.changeType(this.songData.src + AudioName.MP3, AudioType.MP3);
      this.isPlay = true;
    })
    MenuItem({
      content: $r('app.string.flac_high_quality'),
    })
      .onClick(() => {
        if (this.index === 1) {
          return;
        }
        this.text = $r('app.string.flac_high_quality');
        this.index = 1;
        this.changeType(this.songData.src + AudioName.FLAC, AudioType.FLAC);
        this.isPlay = true;
      })
    // ...
  }
  // ...
  ```
2. Similarly, in the changeType() event of the page, getRawfd() is used to obtain the audio resource, the obtained data is passed to the changeType() method of PlayerController, and the seek() method of playerController is called to pass the current slider progress value for playback.
  ```
  private changeType(songSrc: string, audioType: AudioType): void {
    let current: number = this.value;
    this.getUIContext().getHostContext()?.resourceManager.getRawFd(songSrc).then((rawFileDescriptor) => {
      this.playerController.changeType(rawFileDescriptor, audioType);
      this.playerController.seek(current);
    }).catch((error: BusinessError) => {
      Logger.error(`resourceManager error code ${error.code} message ${error.message}`);
    });
  }
  ```
3. In the changeType() method of PlayerController:
  1. Determine whether the audio is in MP3 or FLAC format based on the value of audioType.
  2. Call the pause() method of audioRendererController to pause audio rendering.
  3. Reset the descriptor, offset, and file length of the audio resource using the reset() method of avPlayerController to switch between the FLAC and MP3 formats of the audio resource, that is, switch between AVPlayer and AVPlayer.
  ```
  export class PlayerController {
    // ...
    // Modifying the audio format
    changeType(rawFileDescriptor: resourceManager.RawFileDescriptor, audioType: AudioType) {
      try {
        this.rawFileDescriptor = rawFileDescriptor;
        if (audioType === 1 || audioType === 2) {
          this.audioRendererController?.pause(); // Pause AudioRenderer playback
          // Reset AVPlayer playback
          this.avPlayerController?.reset(this.rawFileDescriptor.fd, this.rawFileDescriptor.offset,
            this.rawFileDescriptor.length);
        } else {
          // ...
        }
        this.currentType = audioType;
      } catch (error) {
        Logger.error('changeType error!');
      }
    }
    // ...
    // Determine the return value of isAVPlayer() and call the corresponding seek() method
    seek(currentTime: number): void {
      if (this.isAVPlayer()) {
        this.avPlayerController?.seek(currentTime);
      } else {
        // ...
      }
    }
    // ...
  }
  ```

#### Sample Code

- Audio Format Switching

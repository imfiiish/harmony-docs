---
title: "Audio Waveform Animation Based on AudioRenderer and AudioCapturer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-audio-ripple-animation
fileName: bpta-audio-ripple-animation
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:44"
---
# Audio Waveform Animation Based on AudioRenderer and AudioCapturer

#### Overview

Audio waveform animation is a linear waveform display of audio data, where the horizontal X-axis represents time and the vertical Y-axis represents amplitude, as shown in the figure below:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/9_N-rNa6SC6kugzo6gL7fw/en-us_image_0000002823964033.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=E444A893685F2DA4F1EE3252A0F51EC07398F09C0CC4DABB4854D498E1045028)

The audio waveform can clearly display the amplitude change, and is therefore suitable for intuitively displaying the volume change of sound and music. It is often used to display the volume in real time during recording or playback.

This topic describes how to implement the following audio waveform scenarios:

- Audio Playback Waveform Based on AudioRenderer
- Audio Recording Waveform Based on AudioCapturer

#### How to Implement

dBFS is a unit used to describe the amplitude of audio signals in a digital system. In waveform display, dBFS is usually used to measure the signal strength in digital audio. The formula is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/NoPBxMaRTwCzYJBxTB7c5w/en-us_formulaimage_0000002824004021.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B48FC3E4FF801430CD61C0755DD63179DC644D1D0F5853719F4A506279483E47)

**A** indicates the current amplitude value, that is, the bit depth of the current audio data. **Amax** indicates the maximum amplitude value, that is, the maximum bit depth of the audio.

After calculating the amplitude dBFS of the audio, draw the amplitude height on the canvas, then move it to the left via animation. Repeat the above steps to implement the audio waveform animation.

#### Audio Playback Waveform Based on AudioRenderer

#### When to Use

In scenarios such as record playback, you need to implement the audio playback waveform to reflect the current playback volume. The following describes how to implement the audio playback waveform based on **AudioRenderer**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/f8a-cdyCRG2VQt8rHMp_eg/en-us_image_0000002795404042.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C4341CCBCAAE727B1457829AD249028FF18FFC5DB0DAE1AE9FE3FC1332C93BF)

#### How to Implement

In scenarios where the audio playback waveform is implemented based on [AudioRenderer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer), you need to periodically calculate the dBFS of the audio. Because the dBFS needs to be periodically drawn, the average audio bit depth in this period needs to be calculated. Then, calculate the current dBFS based on the average bit depth and draw a line of the corresponding height on the canvas. Finally, move the canvas via animation to implement the audio playback waveform.

#### How to Develop

1. Initialize **AudioRenderer**. In the callback function **writeData()**, calculate the total number of bit depths for subsequent average value calculation.
  ```
  this.renderer.on('writeData', (buffer: ArrayBuffer) => {
    let lastLen: number = this.fileSize - this.readOffset;
    let readLen: number = lastLen >= buffer.byteLength ? buffer.byteLength : lastLen;
    try {
      fileIo.readSync(this.playFile?.fd, buffer, { offset: this.readOffset, length: readLen });
    } catch (error) {
      Logger.error(TAG, `writeData error. message:${(error as BusinessError).message}`);
    }
  
    this.readOffset += readLen;
    AppStorage.setOrCreate('RWOffset', this.readOffset);
    if (this.readOffset >= this.fileSize) {
      this.readOffset = 0;
    }
    // sum samples
    let samples: Int16Array = new Int16Array(buffer);
    for (let i = 0; i < samples.length; i++) {
      let val: number = samples[i] / Constants.VOLUME_MAX;
      this.sampleValSum += val * val;
      this.sampleValCnt += 1;
    }
  });
  ```
  For subsequent waveform display, the bit depth currently obtained is squared during audio data processing.
2. Calculate the dBFS based on the bit depth of the audio data. For example, after the canvas has moved 6px, calculate the average bit depth based on the total bit depth **sampleValSum** and the number of samples **sampleValCnt** during this period, then compute the dBFS for this period based on the average bit depth.
  ```
  calculateDecibel(): number {
    if (this.sampleValCnt === 0) {
      return 0;
    }
    let rms: number = this.sampleValSum / this.sampleValCnt;
    // calculate dBFS
    let dBFS: number = Math.max(Constants.MIN_DB, Math.min(0, 20 * Math.log10(rms)));
    this.sampleValCnt = 0;
    this.sampleValSum = 0;
  
    return (dBFS + Math.abs(Constants.MIN_DB)) / Math.abs(Constants.MIN_DB);
  }
  ```
3. Draw the data on the canvas and achieve the dynamic effect of the audio waveform by moving the canvas.
  ```
  drawOnPlay(): void {
    let drawCanvas = this.forwardCanvas;
    let xPos = this.drawXPos + this.dWidth + 2 * Constants.LINE_SPACE;
    if (xPos >= 2 * this.dWidth) {
      drawCanvas = 1 - drawCanvas;
      xPos = xPos % (2 * this.dWidth);
    }
    let context: CanvasRenderingContext2D = drawCanvas === 0 ? this.context0 : this.context1;
    let h: number = this.audioRendererMgr === undefined ? 0 :
      this.audioRendererMgr.calculateDecibel() * (this.dWidth / Constants.CANVAS_ASPECT_RADIO);
    // draw straight lines
    context.lineCap = 'round';
    context.lineWidth = 2;
    context.strokeStyle = 'rgba(10, 89, 247, 0.6)';
    context.beginPath();
    context.moveTo(xPos, this.dWidth / Constants.CANVAS_ASPECT_RADIO);
    context.lineTo(xPos, this.dWidth / Constants.CANVAS_ASPECT_RADIO + h);
    context.moveTo(xPos, this.dWidth / Constants.CANVAS_ASPECT_RADIO);
    context.lineTo(xPos, this.dWidth / Constants.CANVAS_ASPECT_RADIO - h);
    context.stroke();
  
    this.drawXPos += Constants.LINE_SPACE;
  }
  ```

#### Audio Recording Waveform Based on AudioCapturer

#### When to Use

When developing communication apps, implement an audio recording waveform to reflect the current recording volume in scenarios such as voice recording and sending, as well as music recording. The following describes how to implement an audio recording waveform based on **AudioCapturer**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/bDTGZIo-TyOJwiIqk4-BVA/en-us_image_0000002823964037.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=57B130257A65B5B7C1D61901CA291682E4C5725C278C64829206CD0AC5B95B27)

#### How to Implement

In scenarios where audio playback waveforms are implemented based on **AudioCapturer**, it is necessary to obtain the corresponding bit depth in the callback function of **readData**, then calculate the corresponding dBFS. Other procedures remain consistent with the audio playback waveform implementation based on **AudioRenderer**.

#### How to Develop

1. Initialize **AudioCapturer**. In the callback function **readData()**, calculate the total number of bit depths for subsequent average value calculation.
  ```
  this.capturer.on('readData', (buffer: ArrayBuffer) => {
    let options: WriteOptions = { offset: this.writeOffset, length: buffer.byteLength };
    fileIo.writeSync(this.recordFile?.fd, buffer, options);
    this.writeOffset += buffer.byteLength;
    AppStorage.setOrCreate('RWOffset', this.writeOffset)
    // sum samples
    let samples = new Int16Array(buffer);
    for (let i = 0; i < samples.length; i++) {
      let val = samples[i] / Constants.VOLUME_MAX;
      this.sampleValSum += val * val;
      this.sampleValCnt += 1;
    }
  });
  ```
2. Calculate the dBFS based on the bit depth of the audio data. For example, after the canvas has moved 6px, calculate the average bit depth based on the total bit depth **sampleValSum** and the number of samples **sampleValCnt** during this period, then compute the dBFS for this period based on the average bit depth.
  ```
  calculateDecibel(): number {
    if (this.sampleValCnt === 0) {
      return 0;
    }
    let rms: number = this.sampleValSum / this.sampleValCnt;
    // calculate dBFS
    let dBFS: number = Math.max(Constants.MIN_DB, Math.min(0, 20 * Math.log10(rms)));
    this.sampleValCnt = 0;
    this.sampleValSum = 0;
  
    return (dBFS + Math.abs(Constants.MIN_DB)) / Math.abs(Constants.MIN_DB);
  }
  ```
3. Draw the data on the canvas and achieve the dynamic effect of the audio waveform by moving the canvas.
  ```
  drawOnRecord() {
    let drawCanvas: number = this.forwardCanvas;
    let xPos: number = this.drawXPos + this.dWidth + Constants.LINE_SPACE;
    if (xPos >= 2 * this.dWidth) {
      drawCanvas = 1 - drawCanvas;
      xPos -= 2 * this.dWidth;
    }
    let context: CanvasRenderingContext2D = drawCanvas === 0 ? this.context0 : this.context1;
    let h: number = this.audioCapturerMgr.calculateDecibel() * (this.dWidth / Constants.CANVAS_ASPECT_RADIO);
    // draw straight lines
    context.lineCap = 'round';
    context.lineWidth = 2;
    context.strokeStyle = 'rgba(10, 89, 247, 0.6)';
    context.beginPath();
    context.moveTo(xPos, this.dWidth / Constants.CANVAS_ASPECT_RADIO)
    context.lineTo(xPos, this.dWidth / Constants.CANVAS_ASPECT_RADIO + h);
    context.moveTo(xPos, this.dWidth / Constants.CANVAS_ASPECT_RADIO)
    context.lineTo(xPos, this.dWidth / Constants.CANVAS_ASPECT_RADIO - h);
    context.stroke();
  
    this.drawXPos += Constants.LINE_SPACE;
  }
  ```

#### Sample Code

- Audio Animation

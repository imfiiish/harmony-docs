---
title: "Recording Playback Timeline Built on Canvas"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-implement-timeline-based-on-canvas
fileName: bpta-implement-timeline-based-on-canvas
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:45"
---
# Recording Playback Timeline Built on Canvas

#### **Overview**

Recording playback is essential for scenarios such as security surveillance and dash cams. Users simply swipe through the timeline to watch past recordings from specific moments. This topic describes a complete solution for helping you draw a recording playback timeline based on the **Canvas** and video components. It highlights the [TimeBarView](https://gitcode.com/harmonyos_samples/timebar/blob/master/time_bar/src/main/ets/components/TimeBarView.ets) component, which combines features such as timeline drawing, single-finger swiping, and two-finger pinch-to-zoom on the timeline.

This topic teaches you how to implement the **TimeBarView** component and swipe the timeline to manage video playback.

**TimeBarView** has the following functionalities:

- Custom timeline style, including the scale lines, middle indicator line, and appearance of the video area, such as the color, size, and position
- Two-finger pinch-to-zoom to adjust the time scale precision and single-finger swiping to locate the target time point
- Progress indicator of the timeline
- Secondary customized drawing

#### **How to Implement**

#### Key Technologies

**TimeBarView** has a layered structure with the scale lines, middle indicator line, video area, and top-layer custom drawing area. It updates the status and redraws the timeline in real time upon swiping and zooming events. For details, see [How to Develop](#section42461138131619).

Scale lines are drawn by converting timestamps to the pixel coordinates on a canvas. For example, you can set **intervalWidth** to **10vp**, and assign 10 minutes to an interval. This maps a fixed time point to a fixed pixel point, ensuring any timestamp becomes a unique coordinate on the canvas.

**Figure 1**Time-pixel mapping 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/bahtZrKmSFyNiQTjmLAOvg/en-us_image_0000002824004469.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C7DC29F8B1162E4015130C7B670147EFB277D70C157ADC5B96F9EA2D3E6A2E4)

#### How to Develop

1. Drawing a timeline
  1. Timescale
    **Calculating basic parameters**
    - scaleNum: the number of time intervals to be drawn on a canvas. viewWidth: the total width of the canvas. intervalWidth: the width of each interval (customizable, for example, 10 vp). "+ 2" means to reserve extra intervals on the left and right sides to avoid blank edges during swiping or zooming.
    - middleLineDuration: the actual time corresponding to the left half of the canvas.
    - leftTime: the timestamp (ms) corresponding to the left edge of the canvas.
    The timeline dynamically adjusts the time range based on the canvas size and zoom ratio, and always uses the center point as the visual anchor point to ensure interaction continuity.
    ```
    // Number of small divisions visible
    const scaleNum = Math.floor(viewWidth / this.intervalWidth) + 2;
    
    // Duration represented from left edge to the middle line
    // keep sub-minute precision to avoid truncation that caused a visual gap near the end when zoomed in.
    const middleLineDuration = (viewWidth / 2) * (TimeMsUnit.TEN_MINUTE / this.intervalWidth);
    
    // Time at the far left edge
    this.leftTime = this._currentTime - middleLineDuration;
    ```
    **Drawing scale lines**
    Generate ticks with the smallest unit of 10 minutes. In hour mode (**MODE_HOUR**), draw a major tick and time text every 60 minutes. In minute mode (**MODE_MINUTE**), divide 10 minutes into 10 minor ticks, and draw the ticks for 10 times. **drawTickLine()** is used to draw major and minor ticks, and **drawTimeText()** is used to draw the time text corresponding to the major ticks.
    ```
    // Find the first tick (aligned to 10 minutes)
    let minuteNum = Math.floor(this.leftTime / TimeMsUnit.TEN_MINUTE);
    let xPosition =
      (minuteNum * TimeMsUnit.TEN_MINUTE - this.leftTime) * (this.intervalWidth / TimeMsUnit.TEN_MINUTE);
    
    for (let i = 0; i < scaleNum; i++) {
      const currentX = xPosition + i * this.intervalWidth;
      if (this.divisorMode == ScaleMode.MODE_HOUR) {
        const isMajorTick = minuteNum % 6 === 0;
        const tickLength =
          isMajorTick ? this.timeScaleOption.scaleLineHeight * 2 : this.timeScaleOption.scaleLineHeight;
        const tickRange = this.drawTickLine(currentX, tickLength);
        if (isMajorTick) {
          this.drawTimeText(currentX, minuteNum, tickRange);
        }
    
      } else if (this.divisorMode === ScaleMode.MODE_MINUTE) {
        for (let j = 0; j < 10; j++) {
          const positionX = j === 0 ? currentX : currentX + j * this.intervalWidth * 0.1;
          const isMajorTick = j === 0;
          const tickLength =
            isMajorTick ? this.timeScaleOption.scaleLineHeight * 2 : this.timeScaleOption.scaleLineHeight;
          const tickRange = this.drawTickLine(positionX, tickLength);
          if (isMajorTick) {
            this.drawTimeText(positionX, minuteNum, tickRange);
          }
        }
      }
      minuteNum++;
    }
    ```
  2. Middle indicator line
    The middle indicator line is the current time mark on the timeline. It is fixed in the center of the canvas to identify the currently selected or played time point.
    ```
    /** Draw middle indicator line at canvas center. */
    private drawMiddleLine() {
      this.context.beginPath();
      this.context.moveTo(this.context.width / 2, 0);
      this.context.lineTo(this.context.width / 2, this.middleIndicatorOption.length);
      this.context.strokeStyle = this.middleIndicatorOption.fillColor;
      this.context.lineWidth = 2;
      this.context.stroke();
    }
    ```
  3. Video area
    **Obtaining the PixelMap object of an image**
    The video area is used to display the time distribution of video clips (such as recorded clips and valid video intervals). Off-screen pre-rendering is used to avoid repeated calculation and drawing during swiping and zooming.
    - Pre-rendering timing: when the video clip data timeRange changes, which is monitored by @Watch('onTimeRangeChange').
    - Pre-rendering rule: Use OffscreenCanvasRenderingContext2D to construct the offPaint object, draw all video clips based on the ratio of 1 vp to 1 minute, and call offPaint.getPixelMap() to generate the videoPixelMap.
    ```
    // Offscreen canvas (height uses current view height option)
    const offSettings: RenderingContextSettings = new RenderingContextSettings(false);
    const offCanvas: OffscreenCanvas = new OffscreenCanvas(videoAreaWidth, this.timeBarOption.height);
    const offPaint = offCanvas.getContext('2d', offSettings);
    // ...
    // Draw each segment; clamp and floor pixel coordinates to avoid overlap
    segArr.forEach((recordSegment) => {
      const beginTime = parseTimeString(recordSegment.beginTime).getTime();
      const endTime = parseTimeString(recordSegment.endTime).getTime();
    
      let leftX = (beginTime - this._minTime) / TimeMsUnit.ONE_MINUTE;
      let rightX = (endTime - this._minTime) / TimeMsUnit.ONE_MINUTE;
    
      // Clamp
      leftX = Math.max(0, Math.min(videoAreaWidth - 1, leftX));
      rightX = Math.max(leftX + 1, Math.min(videoAreaWidth, rightX));
    
      const width = Math.max(1, rightX - leftX);
      const videoAreaHeight = this.videoAreaOption.topOffset + this.videoAreaOption.height > this.timeBarOption.height
        ? this.timeBarOption.height - this.videoAreaOption.topOffset : this.videoAreaOption.height;
      offPaint.fillRect(leftX, this.videoAreaOption.topOffset, width, videoAreaHeight);
    });
    
    const data = offPaint.getPixelMap(0, 0, videoAreaWidth, this.timeBarOption.height);
    ```
    **Real-time drawing**
    During zooming, the pre-rendered images are adapted to the canvas ratio through matrix transformation (zooming) to avoid repeated drawing.
    ```
    // Disable smoothing to keep crisp edges on narrow color bars
    this.context.imageSmoothingEnabled = false;
    
    // Offscreen bitmap uses 1px/minute base.
    // Compute the left bitmap x that corresponds to current leftTime.
    const bitmapLeftBase = (this._minTime - this.leftTime) / TimeMsUnit.ONE_MINUTE;
    
    // Front-scale: intervalWidth=10px => 1px/minute; so scale factor is intervalWidth/10.
    const videoZoomSize = this.intervalWidth / 10;
    
    // Draw with transform; do not clear the canvas here (we already cleared in drawScales)
    this.context.save();
    this.context.scale(videoZoomSize, 1);
    this.context.drawImage(this.videoPixelMap, bitmapLeftBase, 0);
    this.context.restore();
    ```
2. Swiping a timeline
  The swiping feature allows users to browse through the timeline by dragging with one finger. The core logic is as follows:
  - Gesture listening: The PanGesture() callback is used to listen for finger press, move, and lift events.
  - Sensitivity control: When the accumulated displacement (_panResidual) exceeds the sensitivity threshold (MOVE_SENSITIVE), the accumulated displacement is processed as the effective displacement (effectiveDelta) to prevent frequent updates triggered by slight finger twitches.
  - Boundary restriction: clampToBounds() is used to restrict the swiping range and prevent swiping to the area without data.
  - Callback notification: The onMoveScaleCallback() callback is triggered in real time during swiping to notify the selected time.
  - Frame sync and rendering: Multiple redraw requests of a frame are combined into one to ensure that each redraw is performed when a new frame starts. The scheduleRedraw() method for redrawing is implemented based on DisplaySync to refresh frames synchronously.
  Convert **effectiveDelta** to a time offset through the **intervalWidth** attribute, update the current time (**_currentTime** attribute) of the timeline, and sync the time to the **TimeBarModel** component controller for external obtaining. Call **scheduleRedraw()** to delay the drawing to the next frame, reducing the performance consumption caused by frequent drawing and ensuring the visual smoothness during the swiping process.
  ```
  // Capture raw delta for accumulation.
  const rawDelta = event.offsetX - this._touchDownPosition;
  this._touchDownPosition = event.offsetX;
  
  // Accumulate sub-pixel movement for smoother tracking.
  this._panResidual += rawDelta;
  if (Math.abs(this._panResidual) < this.MOVE_SENSITIVE) {
    return;
  }
  
  const effectiveDelta = this._panResidual;
  this._panResidual = 0;
  
  // Update middle-line time, then clamp into [min, max]
  const nextTime = this._currentTime - (effectiveDelta * (TimeMsUnit.TEN_MINUTE / this.intervalWidth));
  this._currentTime = this.clampToBounds(nextTime);
  
  this.model.currentTime = this._currentTime;
  
  // Redraw and notify
  this.scheduleRedraw(); // Defer redraw to next frame for smoother visuals.
  this._onTimeBarMoveListener?.onMoveScaleCallback(this._currentTime, PlayStatus.PLAYING);
  ```
3. Zooming in or out on a timeline
  You can zoom in or out on a timeline by pinching two fingers. The core logic is as follows:
  - Gesture listening: Listen to two-finger pinch-to-zoom events through the PinchGesture() callback.
  - Zoom factor filtering: Set scaleChange > 0.1 to prevent frequent updates triggered by minor zooming actions.
  - intervalWidth adjustment: Modify intervalWidth (10-minute pixel width) during zooming. Increase the value when zooming in and decrease the value when zooming out.
  - Mode switching: Switch the display mode (hour/minute) based on the intervalWidth threshold.
    - intervalWidth < 60: hour mode (10 minutes/tick, 6 ticks = 1 hour)
    - 60 ≤ intervalWidth < 180: minute mode (1 minute/minor tick)
    - intervalWidth ≥ 180: maximum zooming limit, which locks the minute mode
  - Boundary restriction: Set the minimum (10 vp) and maximum (180 vp) zooming thresholds to avoid excessive zooming.
  **Figure 2**Pinch-to-zoom on a timeline 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/hsWLPQflQUOeM4f0RjCehw/en-us_image_0000002795564434.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=17729F9A362440AA7195ED9464157F6F446A25780BAB1BC624DDEC885D07C945)
  ```
  // Update per-division width
  if (this.zoomSize > 1) {
    this.intervalWidth += 10;
  } else {
    this.intervalWidth -= 10;
  }
  
  // Switch modes and enforce bounds
  if (this.intervalWidth < 60) {
    this.divisorMode = ScaleMode.MODE_HOUR;
    if (this.intervalWidth < 10) {
      this.intervalWidth = 10;
    }
  } else if (this.intervalWidth < 180) {
    this.divisorMode = ScaleMode.MODE_MINUTE;
  } else {
    this.divisorMode = ScaleMode.MODE_MINUTE;
    this.intervalWidth = 180;
  }
  ```
4. Data-driven interaction
  To associate the timeline component with external data (such as the video controller), the **TimeBarModel** class is constructed. TimeBarModel encapsulates **timeRange** (video clip set) and **currentTime** (current timestamp).
  - timeRange: When an external recording clip is input, timeRange is automatically sorted and the effective time boundary (minTime/maxTime) is calculated to ensure that the timeline displays only the time segment with recording.
    ```
    set timeRange(segments: RecordSegment[]) {
      if (!segments || segments.length === 0) {
        this._timeRange = [];
        this.updateTimeBounds();
        this.notifyDataChange('timeRange');
        return;
      }
    
      const segArr: RecordSegment[] = [...segments];
    
      segArr.sort((a, b) => {
        const ta = parseTimeString(a.beginTime).getTime();
        const tb = parseTimeString(b.beginTime).getTime();
        return ta - tb;
      });
    
      this._timeRange = [...segArr];
    
      // Update time bounds (min/max time)
      this.updateTimeBounds();
      // Ensure current time stays within valid bounds
      this.currentTime = this.clampToBounds(this._currentTime);
      // Notify external listeners of the data change
      this.notifyDataChange('timeRange');
    }
    ```
  - currentTime: The getter and setter mechanisms are used to implement bidirectional sync. The currentTime value is updated based on the external video playback progress and is output to the external system when the timeline swipes.
    ```
    set currentTime(time: number) {
      if (!Number.isFinite(time) || time <= 0) {
        return;
      } // ignore invalid time values
    
      const clampedTime = this.clampToBounds(time);
      if (this._currentTime === clampedTime) {
        return;
      } // do not trigger update if time hasn't changed
    
      this._currentTime = clampedTime;
      this.notifyDataChange('currentTime');
    }
    ```
  - Data change notification: The onDataChange() callback is used to listen to the changes of timeRange and currentTime, simplifying the calling process.
    ```
    private notifyDataChange(type: 'timeRange' | 'currentTime') {
      this._onDataChange && this._onDataChange(type);
    }
    ```

#### Timeline Control for Video Playback

#### When to Use

**TimeBarView** is associated with video playback. You can swipe the timeline to pinpoint the target recording segment.

When swiping stops, if the time point corresponding to the center line of the timeline falls within the valid time range of a recording segment, the video will jump immediately and continue playback. If the time point is in the blank area between two adjacent recording segments, the system will automatically jump to the nearest start time point of a recording segment, which avoids blank playback periods and improves efficiency. Timeline swiping has a boundary limit. When a user attempts to swipe the timeline to the end (the end time of the latest recording segment) of all recording segments, they cannot continue to drag the timeline. This prevents playback exceptions caused by exceeding the recording data range.

**Figure 3**Display effect 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/5uT3C087SuKDpujb8-ooWA/en-us_image_0000002823964487.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1322062606602A2609435EC4455A9E3F81F5A02964BD34E238229121DD96118)

#### How to Develop

1. Importing the TimeBarView component
  Create a **TimeBarModel** instance as the data carrier. The **viewModel** object is passed to the **TimeBarView** component via component parameters to render the basic timeline. The core code is as follows:
  ```
  import {
    TimeBarView,
    TimeBarModel,
    // ...
  } from '@samples/time_bar';
  // ...
  @Component
  struct TimeBarVideoLinkage {
    // ...
    private viewModel: TimeBarModel = new TimeBarModel();
    // ...
    build() {
      NavDestination() {
        Row() {
          // ...
            Column() {
              TimeBarView({
                model: this.viewModel,
                // ...
              })
            }
            // ...
        }
        .height('100%')
        .alignItems(VerticalAlign.Top)
      }
      .title($r('app.string.route_title2'))
    }
  }
  ```
  For details about the attributes of the **TimeBarView** component, see [TimeBarView APIs](https://gitcode.com/harmonyos_samples/timebar#具体实现).
2. Video area on the timeline
  You need to process video clips and generate a set of **RecordSegment**. The **timeRange** attribute of the **viewModel** object is passed to the component so that the video area can be drawn on the timeline. The core code is as follows:
  ```
  async getTimeInfoFromVideo() {
    if (this.videosInfo.length === 0) {
      try {
        this.videosInfo = await extractOnlineVideosInfo(LEGITIMATE_VIDEO_URLS);
      } catch (e) {
        this.videosInfo = [];
      }
    }
    // ...
    const fileInfoList: Array<RecordSegment> = [];
    const initialTimeISO = getTodayStartMs();
  
    // Generate segments aligned to the time bar (including gaps)
    this.videosInfo.forEach((curInfo, index) => {
      const seg = new RecordSegment();
  
      const startOffset = this.timelineOffsets[index] || 0;
      const durMs = Number(curInfo.duration) || 0;
  
      seg.beginTime = dayjs(initialTimeISO).add(startOffset, 'millisecond').format(MILLISECOND_FORMAT);
      seg.endTime = dayjs(initialTimeISO).add(startOffset + durMs, 'millisecond').format(MILLISECOND_FORMAT);
  
      fileInfoList.push(seg)
    });
    this.viewModel.timeRange = fileInfoList;
  }
  ```
  You can pass the **videoAreaOption** attribute to the **TimeBarView** component to change the background color and vertical position of the time area, and pass the **timeScaleOption** attribute to change the length, color, and alignment mode of the scale lines.
3. Binding the timeline event listener to sync the time status
  In the **onContextReady()** callback, obtain the **TimeBarView** instance and bind the **setTimeBarMoveListener()** method to listen for the timeline swiping event and sync the selected time (**curTime**) and operation status (**timeBarStatus**) in real time. The core code is as follows:
  ```
  private handleContextReady = (_ctx: CanvasRenderingContext2D, component: TimeBarView) => {
    this.timeBarRef = component;
    this.timeBarRef.setTimeBarMoveListener({
      onMoveScaleCallback: (curTime: number, status?: PlayStatus) => {
        this.currentTime = curTime;
        this.timeBarStatus = status;
      }
    })
  }
  ```
  ```
  Column() {
    TimeBarView({
      model: this.viewModel,
      onContextReady: this.handleContextReady
    })
  }
  ```
  **onMoveScaleCallback()** is triggered when timeline swiping is started (**START**), in progress (**PLAYING**), or stopped (**STOP**). **curTime**is the absolute timestamp corresponding to the middle indicator line of the timeline, which is the basis for video seeking.
4. Implementing the time sync logic for video seeking
  When the timeline is being swiped, the **@Watch** is used to listen for the **currentTime** change and implement the video seeking logic.
  - Swiping in the effective area: Drag the timeline to a video and release the timeline. The video will seek to the corresponding time and play.
  - Swiping in the blank area: Drag the timeline to the blank interval between two videos. The video will seek to the start position of the next video.
  - Swiping at the boundary: Drag the timeline to the rightmost side (end time of the last video). The timeline cannot be swiped further to the right, and the video stays at the last frame.
    1. Calculating the target video position (time mapping and boundary processing)
      Start from **currentTime** (selected time), and determine the target progress of the video to seek to through time offset calculation, segment locating, and progress correction. The core code is as follows:
      ```
      const totalTimelineMs = this.totalTimelineMs || 0;
      const rawOffset = (this.curTime ?? this.initialTime) - this.initialTime; // relative offset (ms)
      const clampedOffset = clamp(rawOffset, 0, totalTimelineMs);
      
      // Resolve segment index (including gaps) and derive target segment window
      const info = findSegmentIndexByTimeline(this.timelineOffsets ?? [], this.videosInfo, clampedOffset);
      const prevIndex = this.curIndex;
      const nextIndex = info.index !== -1 ? info.index : prevIndex;
      
      // Start time and duration of the target segment
      const segStartMs = this.timelineOffsets?.[nextIndex] ?? 0;
      const segDurMs = Number(this.videosInfo[nextIndex]?.duration) || 0;
      
      // Whether dragged to the "absolute end"
      const playEnd = (nextIndex === this.videosInfo.length - 1) && (clampedOffset === totalTimelineMs);
      
      // Compute the preview/target progress inside the segment (seconds)
      const videoProgressSec = this.computeProgressSeconds(clampedOffset, segStartMs, segDurMs, info, playEnd);
      
      const prevSrc = this.videoSrcArray[prevIndex] ?? '';
      const nextSrc = this.videoSrcArray[nextIndex] ?? '';
      const indexChanged = nextIndex !== prevIndex;
      const willReload = indexChanged && nextSrc !== prevSrc;
      
      // Decide whether player source must reload (URL change) and apply index switch side-effects
      this.decideAndApplyIndexChange(indexChanged, willReload, nextIndex, segStartMs);
      ```
    2. Executing video seeking and play control
      Execute seeking and control the playback behavior based on the **videoProgressSec** attribute and the video loading status. The core code is as follows:
      ```
      private performSeek(videoProgressSec: number, willReload: boolean) {
        if (willReload) {
          // Source will reload: cache and let onPrepared execute precise seek
          this.pendingSeekSec = videoProgressSec;
          return;
        }
      
        // No reload (or no segment change): attempt immediate precise seek
        if (this.durationTime === 0) {
          // Duration is not available yet: still cache the seek
          this.pendingSeekSec = videoProgressSec;
        } else {
          this.controller.setCurrentTime(videoProgressSec, SeekMode.Accurate);
        }
      }
      ```

#### FAQs

#### **How Can I Resolve Video Flickering When I Pinch-to-Zoom the Timeline Drawn with the Canvas Component?**

Video flickering may occur when you pinch-to-zoom the timeline on a canvas. This is because the zooming operation causes the graphics on the canvas to be recalculated and drawn again. To resolve this issue, you can set a critical point. During the continuous callbacks triggered by the pinch-to-zoom gesture, the graphics are redrawn only when specific conditions are met. For example, you can check the distance of the gesture movement and update the canvas only when the movement exceeds a specific threshold.

```
if (Math.abs(offsetX - this.lastOffsetX) < 0.5 && Math.abs(offsetY - this.lastOffsetY) < 0.5) {
    return;
}
this.lastOffsetX = offsetX;
```

The preceding code indicates that the canvas is updated only when the displacement of the X axis and Y axis exceeds 0.5. In this way, unnecessary redrawing is reduced.

#### Sample Code

- Zoomable Timeline

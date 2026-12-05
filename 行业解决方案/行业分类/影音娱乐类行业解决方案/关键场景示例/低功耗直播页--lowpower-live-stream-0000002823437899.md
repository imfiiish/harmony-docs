---
title: "低功耗直播页"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/lowpower-live-stream-0000002823437899
fileName: lowpower-live-stream-0000002823437899
lang: cn
section: "行业解决方案 > 行业分类 > 影音娱乐类行业解决方案 > 关键场景示例"
updated: "2026-11-25 03:48:50"
---
# 低功耗直播页

#### 概述

直播间是典型的高功耗敏感场景：直播画面层持续解码渲染，弹幕、礼物/入场横幅、公屏信息流等动态元素全程高频刷新。其中任何一项持续高负载都会直接推高整机功耗，加剧发热，影响长时间观看体验。本文提供了直播页面功耗优化方案，通过降低功耗，提升用户观看体验。

#### 直播页功耗优化

#### 场景描述

本示例实现了手机直播间的基础功能，可以观看直播和滚动弹幕，送礼物和入场时有横幅通知。页面自下而上分为四层：

- 直播画面：通过AVPlayer + XComponent(SURFACE)实现直播画面显示；
- 弹幕层：通过C++EGL/GLES2在独立XComponent(SURFACE)上自绘弹幕，即用即建纹理、按damage局部刷新、空闲自动停帧；
- 礼物/入场横幅：通过ArkUI组件实时绘制，覆盖在公屏之上，不占用额外的硬件图层，也不引入任何三方动效库；
- 公屏信息流：通过List + LazyForEach + @ReusableV2实现消息懒加载与组件复用，数据源定长防膨胀。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/W8XgwTYeQ8W1bIw_QKNovg/zh-cn_image_0000002795199736.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9C0F68B4707488070AC30ECB24A7CAAEC4CEF94D084242C52ACD5D22FB978B7)

#### 实现原理

**Hardware Composer (HWC)**：

HWC基于专用硬件构建，主要用于多图层叠加送显。接受RS绘制的图层和应用自渲染图层，将多个图层叠加后传递至屏幕。相对于GPU，HWC功耗和性能优势明显，但不具备复杂渲染能力。

**RenderService (RS)**：

系统渲染服务进程，接收来自于其他系统服务进程（如桌面进程）及用户进程（如应用）的自渲染图层及ArkUI控件绘制指令，进行统一的组合以及渲染控制。其渲染调用CPU/GPU等计算器件，能力灵活，兼容性强，但功耗和性能开销较大。

**图形渲染流程**：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/kZgpCj00QTykEsy5zmN4dg/zh-cn_image_0000002823440319.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=556FF17F5491A9AC8837BC5BF49CA52E8DF5D7B8A2B01B276C19C08BD6EC276B)

**图形渲染送显策略**：

RS进程将ArkUI控件统一绘制到UI图层。UI内容来自应用定义的ArkUI控件和桌面进程传递的内容，如状态栏、系统导航等。根据UI图层和应用自渲染内容的Z序控制，优先使能HWC的图层叠加功能进行送显处理。

在该过程中，UI控件的视效和自渲染图层的Z序控制会影响HWC的使用。例如，若自渲染图层上方的UI控件使用了模糊等高阶视效，模糊算法需要实时读取背景自渲染图层的内容，并在图层叠加时进行额外处理。此时，HWC无法使能，RS将使用GPU进行图层叠加。

**功耗分析工具**：

**Profiler（Energy）**：

帮助用户在应用运行过程中查看能耗信息，包括不同器件的能耗、整机温度以及能耗异常帧，从而方便用户对能耗问题进行调优。具体可参考[能耗诊断：Energy分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-energy)。

**ArkUI Inspector**：

开发者可以使用ArkUI Inspector，在DevEco Studio上查看应用在真机上的UI显示效果，并通过查看多次操作后的界面状态，快速分析定位UI界面存在的问题。具体可参考[ArkUI Inspector](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-inspector)。

**RS-Tree Dump**：

RS树是Render Service根据UI组件树转换成的渲染树信息。使用HiSmartPerf查看RS树，具体可参考[可视化展示RS树](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-systemtest-0000002286788036#section182307571364)。

#### 实现约束

访问网络权限：[ohos.permission.INTERNET](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissioninternet)。

#### 开发步骤

直播间页面布局分为三部分：直播画面、弹幕、礼物/入场横幅。

**一、直播画面**：

直播画面基于AVPlayer+XComponent(SURFACE)实现。

通过media.createAVPlayer()创建AVPlayer实例对象，在stateChange回调中，根据state状态做不同处理：

```
const avPlayer = await media.createAVPlayer();
this.player = avPlayer;

/*
* Every AVPlayer property has a **state constraint**, setting it too early reports 5400102 and has no
* effect:
*   url           -> only in the idle state (setting it immediately switches to initialized)
*   surfaceId     -> only in the initialized state
*   loop / volume -> only in prepared / playing / paused / completed
*/
avPlayer.on('stateChange', (state: media.AVPlayerState, reason: media.StateChangeReason) => {
  this.playerState = state;
  hilog.info(DOMAIN, TAG, 'AVPlayer state=%{public}s reason=%{public}s', state, reason);

  if (state === 'initialized') {
    // surfaceId must be bound in the initialized state, otherwise nothing is displayed
    if (this.surfaceId !== '') {
      avPlayer.surfaceId = this.surfaceId;
    }
    avPlayer.prepare().catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, 'prepare failed: %{public}s', JSON.stringify(err));
    });
  } else if (state === 'prepared') {
    // loop / volume can only be set from prepared on
    avPlayer.loop = true;
    avPlayer.setVolume(0);
    // the first frame is about to arrive, remove the cover
    this.showCover = false;
    if (!this.videoPaused) {
      avPlayer.play().catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, 'play failed: %{public}s', JSON.stringify(err));
      });
    }
  } else if (state === 'completed') {
    // with loop=true this is normally unreachable, replay as a safety net
    avPlayer.play().catch(() => {});
  } else if (state === 'error') {
    this.onPlayerError();
  }
});
// ...

// The url can only be set in the idle state; setting it immediately triggers idle -> initialized and
// the remaining properties are set in order inside the state callback
avPlayer.url =
  this.getUIContext().getHostContext()?.resourceManager.getStringSync($r('app.string.live_url').id);
```

**二、弹幕层**：

1. 弹幕渲染负载控制。
  - 减少网络请求和NapiPush调用次数：多条弹幕攒批合并，一次性下发、一次性入队——网络侧减少socket唤醒与消息解析次数，弱网下还降低小包分片开销；减少跨语言调用的总开销（参数解包、字符串UTF-8拷贝按批摊薄）；ArkTS侧集中创建对象，避免高频小对象分配频繁触发GC，主线程更平稳；
  - 弹幕队列定长：按到达顺序处理（FIFO），队列长度超过kMaxQueue时淘汰最旧的弹幕，内存占用有上界；
  - 弹幕轨道数按需扩容或收缩：默认从最小2轨起步、按需扩容（同一秒最多一次）、空闲超过3s逐轨收缩；满轨状态时普通弹幕直接丢弃并计数，自己的发言弹幕（local）挂起等待最早腾空的轨、超过kMaxLocalDelayMs（4s）才丢弃；
  - 无弹幕或关闭弹幕时停帧：无弹幕时帧尾裁决自然停帧；关闭弹幕时主动丢弃全部存活弹幕、释放Texture后停帧，避免空刷。
2. 关闭CPU访问窗口缓冲区。
  CPU访问窗口缓冲区：内存必须保持CPU可映射，每次GPU写完后要做cache维护（flush / invalidate）。而弹幕全程由GPU绘制、由合成器读取送屏，不需要CPU回读。所以关闭CPU访问窗口缓冲区，省去每帧的映射与cache维护开销，合成器读到的内容不受影响，画面与原来一致。
  ```
  /*
  * (1) Drop the CPU access of the window buffer (power optimization).
  *     Must run before the EGL initialization and the first draw, so that the hardware
  *     platform can pick the best image format.
  *     This solution never calls glReadPixels: OH_Drawing renders into an offscreen CPU
  *     bitmap, which has nothing to do with the window buffer.
  */
  uint64_t usage = 0;
  if (OH_NativeWindow_NativeWindowHandleOpt(reinterpret_cast<OHNativeWindow *>(window), GET_USAGE, &usage) == 0) {
      const uint64_t cleaned = usage & ~static_cast<uint64_t>(NATIVEBUFFER_USAGE_CPU_READ);
      if (OH_NativeWindow_NativeWindowHandleOpt(reinterpret_cast<OHNativeWindow *>(window), SET_USAGE,
                                                cleaned) == 0) {
          OH_LOG_INFO(LOG_APP, "[LiveRoom] window usage 0x%{public}llx -> 0x%{public}llx (CPU_READ cleared)",
                      static_cast<unsigned long long>(usage), static_cast<unsigned long long>(cleaned));
      }
  } else {
      OH_LOG_WARN(LOG_APP, "[LiveRoom] GET_USAGE failed, skip CPU_READ optimization");
  }
  ```
3. 弹幕渲染流程：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/zVcWSXtTQsiQgXGD-UsdTQ/zh-cn_image_0000002823441249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6FCCFAB9CA0933CA1FB73C7149499812AF7E5126E6A467BC5589A0AF4C53308)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/YdECaEguR3GcpFDK34pySQ/zh-cn_image_0000002823441251.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E3DF69B951A52F19BD1C3048A18D3EB53FA97B079B2354E0FAAE025AEAD9E07)
  弹幕用独立的XComponent(SURFACE)（id: 'danmaku_band'，type: XComponentType.SURFACE，libraryname: 'entry'）承接，整层透明（backgroundColor(Color.Transparent) + EGL的EGL_ALPHA_SIZE=8+glClear(0,0,0,0)），不拦截触摸（hitTestBehavior(HitTestMode.None)），绘制内容只有文字本身。
  1. Push（入队）。弹幕经NAPI进入C++引擎，队列满时淘汰最旧的弹幕：
    ```
    /*
    * A full queue drops the OLDEST item first (value decays with age, so the fresh danmaku
    * that just arrived is worth more than one that has already waited in the queue), which
    * still bounds the memory usage. Local items are rare and their budget (4s) is well
    * below the queue lifetime, so they practically never reach this branch.
    */
    if (mQueue.size() >= K_MAX_QUEUE) {
        ++evicted;
        ++mDropped;   // eviction is a loss too, keep the stats counter complete
        mQueue.pop_front();
    }
    QueuedItem queued;
    queued.payload = std::move(item);
    queued.notBeforeMs = 0;
    mQueue.push_back(std::move(queued));
    ```
  2. text到image（OH_Drawing排版出图）。弹幕激活时用OH_Drawing排版测量真实文本宽高，画到离屏位图上：
    ```
    // (1) Lay out and measure the real text width / height
    OH_Drawing_TypographyLayout(typography, 100000.0);
    const double lineWidth = OH_Drawing_TypographyGetLongestLine(typography);
    const double lineHeight = OH_Drawing_TypographyGetHeight(typography);
    // ...
    
    // Bitmap = tight text box + shadow padding on every side (NPOT: CLAMP_TO_EDGE + no mipmap is
    // enough on GLES2). RGBA_8888 + PREMUL: cleared to fully transparent, then the text is painted.
    const uint32_t bitmapWidth =
        static_cast<uint32_t>(std::min(K_MAX_BITMAP_WIDTH, static_cast<int>(std::ceil(lineWidth)) + 2 * pad));
    const uint32_t bitmapHeight = static_cast<uint32_t>(static_cast<int>(std::ceil(lineHeight)) + 2 * pad);
    
    // (2) Offscreen bitmap + canvas
    OH_Drawing_Bitmap *bitmap = OH_Drawing_BitmapCreate();
    OH_Drawing_BitmapFormat format = {
        OH_Drawing_ColorFormat::COLOR_FORMAT_RGBA_8888,
        OH_Drawing_AlphaFormat::ALPHA_FORMAT_PREMUL,
    };
    OH_Drawing_BitmapBuild(bitmap, bitmapWidth, bitmapHeight, &format);
    
    OH_Drawing_Canvas *canvas = OH_Drawing_CanvasCreate();
    OH_Drawing_CanvasBind(canvas, bitmap);
    OH_Drawing_CanvasClear(canvas, OH_Drawing_ColorSetArgb(0x00, 0x00, 0x00, 0x00));
    
    // (3) Paint the text (top left anchored, the padding comes from `pad`)
    OH_Drawing_TypographyPaint(typography, canvas, pad, pad);
    
    // (4) Take the pixel pointer, ready for the upload
    void *pixels = OH_Drawing_BitmapGetPixels(bitmap);
    ```
  3. image到texture（glTexImage2D上传）。CPU位图拷进GPU显存成为纹理，此后GPU每帧贴这张图；到期glDeleteTextures删除（即用即销、不缓存）。OnSurfaceChanged只置原子标志，由渲染线程在帧首应用，避免与渲染线程并发读写同一份状态：
    ```
    /* (5) Upload as a GL texture (must run on the thread whose EGL context is current), and delete
    * it as soon as it expires - no texture cache
    */
    GLAPI_GEN_TEXTURES(1, &texture);
    GLAPI_BIND_TEXTURE(GL_TEXTURE_2D, texture);
    GLAPI_TEX_PARAMETERI(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR);
    GLAPI_TEX_PARAMETERI(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);
    GLAPI_TEX_PARAMETERI(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE);
    GLAPI_TEX_PARAMETERI(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE);
    GLAPI_TEX_IMAGE2D(GL_TEXTURE_2D, 0, GL_RGBA, static_cast<GLsizei>(bitmapWidth),
                 static_cast<GLsizei>(bitmapHeight), 0, GL_RGBA, GL_UNSIGNED_BYTE, pixels);
    ```
  4. 弹幕刷新（NativeVSync帧驱动）。OH_NativeVSync_RequestFrame(mVsync, OnVSync, this)请求下一次vsync信号，信号到来时进入ProcessFrame：
    ```
    void DanmuTimer::ProcessFrame(int64_t timestampNs)
    {
        mFramesInFlight.fetch_add(1);
    
        // (1) Frame interval dt: the first frame uses the default, later ones use the real vsync
        //     interval (it drives the danmaku speed)
        const uint64_t nowUs = static_cast<uint64_t>(timestampNs) / 1000ULL;
        uint64_t dtMs = K_DEFAULT_DT_MS;
        if (mLastTimeUs > 0 && nowUs > mLastTimeUs) {
            dtMs = (nowUs - mLastTimeUs) / 1000ULL;
        }
        mLastTimeUs = nowUs;
    
        // Bind the EGL context (owned by the render thread), skip this frame on failure
        if (!mRenderer.MakeCurrent()) {
            OH_LOG_ERROR(LOG_APP, "[Timer] MakeCurrent failed, frame skipped");
            mFramesInFlight.fetch_sub(1);
            FinishFrame(true);
            return;
        }
    
        // (2) Advance the danmaku state frame by frame (Update): push the x coordinate of every
        //     danmaku, activate / retire them and grow the rows on demand
        if (mEngine.Update(dtMs)) {
            NotifyBandChanged(); // the row count changed, tell ArkTS to resize the danmaku band
        }
    
        // (3) Draw: damage based partial clear + one quad per danmaku + swap commit, returns whether
        //     anything was painted
        const bool hadContent = mRenderer.Render(mEngine.GetAlive());
        // ...
    
        // (4) End of frame verdict: paused / invisible / no danmaku and nothing painted in the last
        //     frame -> stop the loop, otherwise request the next frame
        const bool shouldContinue =
            !mPaused.load() && mEngine.IsVisible() && (mEngine.HasWork() || hadContent);
    
        mFramesInFlight.fetch_sub(1);
        FinishFrame(shouldContinue);
    }
    ```
    其中mEngine.Update(dtMs)是每帧的业务核心，与上文“弹幕渲染负载控制”一一对应。
    1. 激活入轨：从待激活队列取出时间已到的弹幕，自上而下找第一条空闲轨（mRowFreeAtMs）；所有轨都忙且未到上限时按需扩容（同一秒最多一次），仍无轨则普通弹幕立即丢弃并计数，本地弹幕挂起等待、超过kMaxLocalDelayMs（4s）才丢弃；
    2. 公式推进位置：x=startX-speed×(now-startTime)，无浮点累积；y每帧按当前surface高度重算，所以切档/扩容时位置不抖；
    3. 到期回收：存活超过lifetimeMs的弹幕立即释放纹理并删除（不缓存），随后HasWork()返回false，帧循环自然停下。
      ```
      // -- 1. Activate the queued danmaku whose time has come --
      for (auto it = mQueue.begin(); it != mQueue.end();) {
          if (it->notBeforeMs > now) {
              ++it;
              continue;
          }
      
          int row = -1;
          for (int i = 0; i < mRows; ++i) {
              if (now >= mRowFreeAtMs[static_cast<size_t>(i)]) {
                  row = i;
                  break; // prefer the first free row from the top
              }
          }
      
          if (row < 0 && mRows < mConfig.maxRows && mConfig.growOnDemand &&
              (now - mLastGrowMs) >= K_GROW_DEBOUNCE_MS) {
              // Grow on demand: never twice within the same second, so a dense burst cannot pull
              // the row count to the ceiling instantly
              row = mRows;
              ++mRows;
              mRowFreeAtMs[static_cast<size_t>(row)] = 0;
              mLastGrowMs = now;
              mRowsDirty = true;
              OH_LOG_INFO(LOG_APP, "[Engine] grow rows -> %{public}d", mRows);
          }
      
          if (row < 0) {
              if (it->payload.local) {
                  // "My message" is guaranteed a row: rather delayed than dropped, and never
                  // overlapping another danmaku in the same row
                  uint64_t earliest = mRowFreeAtMs[0];
                  for (int i = 1; i < mRows; ++i) {
                      earliest = std::min(earliest, mRowFreeAtMs[static_cast<size_t>(i)]);
                  }
                  if (earliest > now && (earliest - now) <= K_MAX_LOCAL_DELAY_MS) {
                      it->notBeforeMs = earliest;
                      ++it;
                      continue;
                  }
              }
              // Every row is busy: drop this item and count it
              ++mDropped;
              it = mQueue.erase(it);
              continue;
          }
      
          // The texture width of the previous danmaku in that row decides when the next one may
          // enter the row
          ActivateLocked(*it, row, now);
          mLastActivityMs = now;
          it = mQueue.erase(it);
      }
      
      // -- 2. Advance every alive danmaku with a formula (no float accumulation) --
      for (DanmakuItem *item : mAlive) {
          if (!item->alive) {
              continue;
          }
          const float wNdc = item->GetTexWidthInNDC(mSurfaceWidth);
          const float startX = 1.0f + wNdc / 2.0f;
          const float elapsed = static_cast<float>(now - item->startTimeMs);
          item->x = startX - item->speed * elapsed;
          /*
          * y is recomputed every frame: the NDC row pitch depends on the **current surface
          * height** (see RowHeightNdc), so the NDC value of the same row changes after a surface
          * resize - but converted back to pixels the position is unchanged. That is exactly what
          * keeps the band stable when switching the display area or growing the rows. Computing
          * it only once on activation would misplace the danmaku after a resize.
          */
          item->y = RowCenterY(item->row);
      }
      
      // -- 3. Remove the expired danmaku (textures are released at once, never cached) --
      size_t writeIdx = 0;
      for (size_t i = 0; i < mAlive.size(); ++i) {
          DanmakuItem *item = mAlive[i];
          const uint64_t elapsed = now - item->startTimeMs;
          if (elapsed >= item->lifetimeMs) {
              item->alive = false;
              item->ReleaseTexture();
              delete item;   // the renderer reconciles by id, not by pointer, so this is safe
              mLastActivityMs = now;
              continue;
          }
          mAlive[writeIdx++] = item;
      }
      mAlive.resize(writeIdx);
      ```
  5. Render（damage局部填充与提交）。渲染器把每条弹幕的「上一帧矩形∪本帧矩形」按行合并成damage区，矩形数超过kMaxDamageRects（=4）就放弃局部、退回整屏——矩形太多时逐个scissor与逐个提交的开销会超过收益：
    ```
    std::vector<Rect> damageRects;
    const bool damageOk = BuildDamageRects(items, damageRects);
    
    // When a full redraw is mandatory: resize / first frame (damage rect semantics are
    // undefined), or too many rects
    const bool fullRedraw = mNeedFullRedraw || !damageOk;
    
    // The viewport is only set on the render thread (the main thread has no current context)
    GLAPI_VIEWPORT(0, 0, mSurfaceWidth, mSurfaceHeight);
    GLAPI_CLEAR_COLOR(0.0f, 0.0f, 0.0f, 0.0f);
    
    const float surfaceArea = static_cast<float>(mSurfaceWidth) * static_cast<float>(mSurfaceHeight);
    
    /*
    * Clear: scissor limited to the damage area instead of a full screen GLAPI_CLEAR per frame.
    * Even if eglSwapBuffersWithDamageKHR is unavailable (only the swap degrades), the scissor
    * is still safe and power friendly.
    */
    if (fullRedraw) {
        GLAPI_DISABLE(GL_SCISSOR_TEST);
        GLAPI_CLEAR(GL_COLOR_BUFFER_BIT);
        mLastDamageRatio = 1.0f;
    } else {
        GLAPI_ENABLE(GL_SCISSOR_TEST);
        long long damagedArea = 0;
        for (const Rect &r : damageRects) {
            if (IsEmptyRect(r)) {
                continue;
            }
            GLAPI_SCISSOR(r.x, r.y, r.w, r.h);
            GLAPI_CLEAR(GL_COLOR_BUFFER_BIT);
            damagedArea += static_cast<long long>(r.w) * static_cast<long long>(r.h);
        }
        GLAPI_DISABLE(GL_SCISSOR_TEST);
        mLastDamageRatio = surfaceArea > 0.0f ? static_cast<float>(damagedArea) / surfaceArea : 0.0f;
    }
    // ...
    
    // Swap: only submit the changed area to the compositor (degrade to eglSwapBuffers when the
    // extension is unavailable)
    if (mSwapDamage != nullptr && !fullRedraw && !damageRects.empty()) {
        EGLint eglRects[K_MAX_DAMAGE_RECTS * 4] = { 0 };
        EGLint n = 0;
        for (const Rect &r : damageRects) {
            if (IsEmptyRect(r)) {
                continue;
            }
            eglRects[n * 4 + 0] = r.x;
            eglRects[n * 4 + 1] = r.y;
            eglRects[n * 4 + 2] = r.w;
            eglRects[n * 4 + 3] = r.h;
            ++n;
        }
        // Semantics: the whole back buffer is still swapped, the rects are only a hint for the
        // compositor
        mSwapDamage(mEglDisplay, mEglSurface, eglRects, n);
    } else {
        // Full redraw path (equivalent to eglSwapBuffers; the degraded path when the extension is
        // unavailable also lands here)
        eglSwapBuffers(mEglDisplay, mEglSurface);
    }
    ```
    每帧只在damage矩形内做清屏与重绘（填充面积随弹幕数量变化），省掉全屏的填充率与带宽。
4. 冗余DisplaySync：
  可变帧率支持让开发者自己调整绘制频率，以满足不同场景的需求。
  - 通过这种方式创建的对象需由开发者做好生命周期管理，及时释放，避免应用进程空刷帧。
  - 通过DisplaySync.on('frame')重复订阅回调函数，会成倍占用主线程内存。要避免重复订阅，及时取消订阅。

**三、公屏信息流**：

1. 公屏信息流负载控制。
  - 减少网络请求和NapiPush调用次数：多条弹幕攒批合并，一次性下发、一次性入队——网络侧减少socket唤醒与消息解析次数，弱网下还降低小包分片开销；减少跨语言调用的总开销（参数解包、字符串UTF-8拷贝按批摊薄）；ArkTS侧集中创建对象，避免高频小对象分配频繁触发GC，主线程更平稳；
  - LazyForEach懒加载：首屏只需要构建少量组件，提高首屏渲染速度；数据源用FixedQueue定长队列，先进先出。内存占用不会无限增长。
  - @ReusableV2组件复用：滚动时出屏组件进复用池、新入屏直接改属性绑定，减少重复创建，避免组件对象反复销毁/重建带来的GC抖动，滑动更流畅。
2. 公屏信息流实现。
  ```
  List({ scroller: this.scroller, space: Constants.chatRowGap }) {
    LazyForEach(
      this.dataSource,
      (msg: Msg) => {
        ListItem() {
          if (msg.type === 'gift') {
            GiftRow({ msg: msg })
          } else if (msg.type === 'enter' || msg.type === 'guard') {
            EnterRow({ msg: msg })
          } else if (msg.type === 'system') {
            SystemRow({ msg: msg })
          } else {
            ChatRow({ msg: msg })
          }
        }
      },
      (msg: Msg) => msg.id
    )
  }
  .width('100%')
  .height('100%')
  .cachedCount(6)
  .scrollBar(BarState.Off)
  .edgeEffect(EdgeEffect.None)
  ```
  懒加载数据源是定长队列，超出指定长度后淘汰队首：
  ```
  /** The data source owns a fixed length queue */
  private queue: FixedQueue<Msg> = new FixedQueue<Msg>(Constants.chatQueueMax);
  
  /** Append: evict from the head first when over capacity, which keeps the length fixed */
  append(msg: Msg): void {
    const evicted = this.queue.push(msg);
    if (evicted !== undefined) {
      for (const listener of this.listeners) {
        listener.onDataDelete(0);
      }
    }
    for (const listener of this.listeners) {
      listener.onDataAdd(this.queue.length - 1);
    }
  }
  ```

**四、入场/礼物横幅特效**：

进场横幅、送礼横幅共用一套横幅浮层，覆盖在公屏列表之上；两者都由ArkUI组件绘制，使用this.getUIContext().animateTo()实现淡入淡出效果。

```
/** Fade in + expand 250ms -> hold 3s -> scroll up and fade out 300ms */
private showBanner(effect: EntryEffect, onDone: () => void): void {
  this.bannerNick = effect.nick;
  this.bannerSubtitle = effect.subtitle;
  this.bannerTheme = effect.theme;
  this.bannerAvatar = effect.avatar;
  this.bannerProgress = 0;
  this.bannerVisible = true;

  this.getUIContext().animateTo({ duration: Constants.bannerFadeInMs, curve: Curve.EaseOut }, () => {
    this.bannerProgress = 1;
  });

  setTimeout(() => {
    this.getUIContext().animateTo({ duration: Constants.bannerFadeOutMs, curve: Curve.EaseIn }, () => {
      this.bannerProgress = 0;
    });
    setTimeout(() => {
      this.bannerVisible = false;
      onDone();
    }, Constants.bannerFadeOutMs);
  }, Constants.bannerFadeInMs + Constants.bannerHoldMs);
}
```

横幅UI组件（横竖屏靠landscape条件关掉横幅，槽位与送礼横幅共用Constants.bannerSlot*常量）：

```
Row({ space: 8 }) {
  Image(this.bannerAvatar)
    .width(30)
    .height(30)
    .borderRadius(15)
    .border({ width: 1.5, color: '#FFFFFF' })
    .objectFit(ImageFit.Cover)

  Column({ space: 2 }) {
    Text(this.bannerNick)
      .fontSize(13)
      .fontColor('#FFFFFF')
      .fontWeight(FontWeight.Medium)
      .maxLines(1)
      .textOverflow({ overflow: TextOverflow.Ellipsis })
    Text(this.bannerSubtitle)
      .fontSize(11)
      .fontColor('#FFF3F8')
      .maxLines(1)
      .textOverflow({ overflow: TextOverflow.Ellipsis })
  }
  .alignItems(HorizontalAlign.Start)
  // The width hugs the content (no fixed width), an overlong text is bounded by the parent constraint
  .constraintSize({ maxWidth: 180 })

  Text($r('app.string.entry_sword_badge'))
    .fontSize(11)
    .fontColor('#3A2A00')
    .width(20)
    .height(20)
    .textAlign(TextAlign.Center)
    .borderRadius(10)
    .backgroundColor(this.bannerTheme === 'gold' ? '#FFE9B0' : '#FFFFFF')
}
.padding({ left: 8, right: 10, top: 6, bottom: 6 })
.linearGradient({ angle: 90, colors: this.gradientColors() })
.borderRadius(Constants.bannerHeight / 2)
.shadow({ radius: 10, color: 'rgba(0,0,0,0.35)', offsetY: 3 })
.constraintSize({ minHeight: Constants.bannerHeight })
.opacity(this.bannerProgress)
// Scroll up and fade out / a slight move up on fade in, which gives the "expand" feel
.translate({ y: (1 - this.bannerProgress) * 12 })
// The slot **shares the same constants** as the gift banner (Constants.bannerSlot*),
// which keeps both banners aligned
.margin({
  left: Constants.bannerSlotLeft,
  bottom: Constants.bottomBarHeight + Constants.bannerSlotBottomGap
})
```

除了使用animateTo实现入场、礼物横幅特效外，还可以通过播放透明视频的方式实现更复杂的入场或礼物动画效果，相比Webp, Apng动图方案，具有高压缩率(素材更小)、硬件解码(解码更快)的优点。相比Lottie，能实现更复杂的动画效果(比如粒子特效)。

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 示例代码

[低功耗直播页示例代码](https://gitcode.com/scenario_samples/LiveRoomDemo)

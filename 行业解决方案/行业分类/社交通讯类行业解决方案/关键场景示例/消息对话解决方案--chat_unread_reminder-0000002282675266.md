---
title: "消息对话解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/chat_unread_reminder-0000002282675266
fileName: chat_unread_reminder-0000002282675266
lang: cn
section: "行业解决方案 > 行业分类 > 社交通讯类行业解决方案 > 关键场景示例"
updated: "2026-11-26 03:26:05"
---
# 消息对话解决方案

#### 概述

在即时通讯场景中，消息对话是用户最核心的交互界面，直接决定沟通效率和体验。围绕日常聊天中的高频需求，本文提供了一套完整的消息对话解决方案，覆盖以下七大功能：

- 置顶聊天：用户可将重要会话置顶，便于快速定位；置顶区域支持折叠与展开，保持列表整洁。
- 消息免打扰：对特定会话开启免打扰后，消息不再计入未读提醒，减少不必要干扰。
- 语音消息：提供语音通讯功能，支持长按录音、松开发送；接收语音消息后，可一键将语音转为文字，适合不便听语音的场景。
- 表情回复：支持文本和表情混合发送，满足多样化的表达需求。
- 表情评论：长按任意消息，弹出表情选择面板，快速以表情对消息做出反应。
- 图片发送：发送图片时生成压缩预览图并在聊天中展示，压缩图同时存入应用沙箱并建立文本搜索索引，供查找聊天记录功能检索；点击缩略图可查看大图。
- 查找聊天记录：在聊天设置页按关键词搜索当前会话的文本和图片消息，文本匹配不区分大小写，结果按时间倒序展示；点击搜索结果可跳转回聊天页并定位到对应消息。

#### 置顶聊天

#### 场景描述

用户可将重要会话置顶，便于快速定位；置顶区域支持折叠与展开，保持列表整洁。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/b-VobqWLQM2qYbDogqaQhg/zh-cn_image_0000002825383597.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBF7DE59FB0D918C57296F2FA02A458A3DF164A436DF0DAF650C323B6450A3A8)

#### 实现原理

- 数据模型层SessionItem中定义isPinned字段控制会话是否置顶。
- 会话列表MyChat组件维护pinnedSessions集合，渲染时先展示所有已置顶会话，再展示其他会话。
- 置顶区域可通过isCollapsed状态折叠，节省列表空间。

#### 开发步骤

会话列表排序与置顶状态切换。

```
  // Sort conversation list
  private sortSessionList(): void {
    let pinnedItems: SessionItem[] = [];
    let unpinnedItems: SessionItem[] = [];
    this.sessionList.forEach(item => {
      if (item.isPinned) {
        pinnedItems.push(item);
      } else {
        unpinnedItems.push(item);
      }
    });
    this.sessionList = [...pinnedItems, ...unpinnedItems];
  }

  // Toggle pinned status
  private togglePin(item: SessionItem): void {
    if (this.pinnedSessions.has(item.receiver)) {
      this.pinnedSessions.delete(item.receiver);
      item.isPinned = false;
    } else {
      this.pinnedSessions.add(item.receiver);
      item.isPinned = true;
    }
    // Reordering the session list.
    this.sortSessionList();
  }
}
```

#### 消息免打扰

#### 场景描述

对特定会话开启免打扰后，未读消息不再显示角标提醒，减少不必要干扰。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/iRMFPpwCSlq7NOcFppgxBQ/zh-cn_image_0000002796705718.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=33DFB96BBB9B761485BAF821BA8897D5410E2536C04E2E6F45186EA3C62728BB)

#### 实现原理

- MyChat组件维护mutedSessions集合，会话项右侧提供以铃铛图标展示的免打扰开关。
- 未读角标仅在会话未开启免打扰时展示。

#### 开发步骤

开启免打扰的会话不显示未读角标。

```
if ((this.reminders.get(item.receiver) as number) > 0 && !this.mutedSessions.has(item.receiver)) {
  Badge({
    value: (this.reminders.get(item.receiver) as number).toString(),
    position: BadgePosition.RightTop,
    style: { badgeSize: 18, fontSize: 10 }
  }) {
    Row() {
    }.width(18).height(18)
  }
  .margin({ top: 5 });
}
```

#### 语音消息

#### 场景描述

提供语音通讯功能：长按录音、松开发送，接收方点击语音消息可播放；接收语音消息后，可一键将语音转为文字，识别结果展示在语音消息下方的独立气泡中，适合不便听语音的场景。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/k1FaTZ9aRg25VfkfgtyxBA/zh-cn_image_0000002825308177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B3A8A5F1B03975490B4286344273F9A9FD444291089D118B932167A4DB24A19)

#### 实现原理

- 语音消息的录制使用AudioCapturerUtil封装audio.AudioCapturer，将采集到的PCM数据写入文件生成音频文件，同时记录录制时长。
- 发送时将isVoiceMessage标记为true，将音频URI和时长存入消息对象，并刷新会话列表的最后一条消息。
- 语音播放通过AudioRendererUtil渲染PCM音频数据。
- 使用speechRecognizer引擎进行语音识别转文字：startListening后按块写入PCM数据，写入完成通知引擎结束，识别结果以文本返回。

#### 实现约束

- 使用麦克风录音权限：ohos.permission.MICROPHONE。

#### 开发步骤

1. 录制与发送。
  ```
  private async startRecording(): Promise<void> {
    if (this.isRecording) {
      return;
    }
    let hasPermission: boolean = await this.checkAndRequestMicrophonePermission();
    if (!hasPermission) {
      return;
    }
    try {
      let context: Context = this.getUIContext().getHostContext() as Context;
      let filesDir: string = context.filesDir;
      let timestamp: number = Date.now();
      this.audioFilePath = `${filesDir}/voice_${timestamp}.pcm`;
      await AUDIO_CAPTURER.startCapture(this.audioFilePath);
      this.isRecording = true;
    } catch (err) {
      console.error(`Failed to start recording: ${JSON.stringify(err)} `);
    }
  }
  
  private async stopAndSendVoice(): Promise<void> {
    if (!this.isRecording) {
      return;
    }
    await AUDIO_CAPTURER.stopCapture();
    this.isRecording = false;
    let duration: number = AUDIO_CAPTURER.getDuration();
    if (duration < 1000) {
      return;
    }
    let messageSent: Message = new Message(
      this.user, this.receiver, '[Voice]', Date.now(), Status.SENT,
      true, this.audioFilePath, duration
    );
    let existingMsgs: Message[] = this.chatMessage.get(this.receiver) as Message[];
    this.chatMessage.set(this.receiver, [...existingMsgs, messageSent]);
    this.sessionList.forEach((session: SessionItem) => {
      let newArray = this.chatMessage.get(session.receiver) as Message[];
      let item: Message = newArray[newArray.length - 1];
      if (item?.senderId === this.user) {
        this.lastMessage.set(item.receiverId, item);
      } else if (item?.receiverId === this.user) {
        this.lastMessage.set(item.senderId, item);
      }
    });
  }
  ```
2. 语音识别转文字。
  ```
  /**
   * Transcribes the PCM voice file and returns the converted text.
   * @param filePath PCM Absolute file path.
   * @returns Transcribed text
   */
  async recognizeFromFile(filePath: string): Promise<string> {
    if (this.asrEngine === undefined) {
      let ok = await this.initRecognizer();
      if (!ok) {
        throw new Error('Failed to initialize recognizer');
      }
    }
  
    return new Promise<string>(async (resolve, reject) => {
      this.resolveResult = resolve;
      this.rejectResult = reject;
      this.recognizedText = '';
  
      let sessionId = new Date().getTime().toString();
      this.sessionId = sessionId;
  
      // startListening
      let startParams: speechRecognizer.StartParams = {
        sessionId: sessionId,
        audioInfo: {
          audioType: 'pcm',
          sampleRate: 16000,
          soundChannel: 1,
          sampleBit: 16
        }
      };
      this.asrEngine?.startListening(startParams);
  
      // Write audio block by block.
      try {
        let file = fileIo.openSync(filePath, fileIo.OpenMode.READ_ONLY);
        try {
          let bufSize = 1280;
          let buf: ArrayBuffer = new ArrayBuffer(bufSize);
          let offset: number = 0;
          let bytesRead: number = 0;
          do {
            let options: ReadOptions = {
              offset: offset,
              length: bufSize
            };
            bytesRead = fileIo.readSync(file.fd, buf, options);
            if (bytesRead > 0) {
              let uint8Array: Uint8Array = new Uint8Array(buf.slice(0, bytesRead));
              this.asrEngine?.writeAudio(sessionId, uint8Array);
              offset += bytesRead;
              // 40 ms latency, giving the engine time to process the data.
              await this.sleep(40);
            }
          } while (bytesRead === bufSize);
        } finally {
          fileIo.closeSync(file);
        }
  
        // Writing completed, notify the engine to end.
        this.asrEngine?.finish(sessionId);
      } catch (err) {
        hilog.error(0x0000, TAG, `recognizeFromFile error: ${JSON.stringify(err)} `);
        if (this.rejectResult !== null) {
          this.rejectResult(new Error('File reading failed'));
          this.resolveResult = null;
          this.rejectResult = null;
        }
      }
    });
  }
  ```

#### 表情回复

#### 场景描述

支持文本和表情混合发送，满足多样化的表达需求。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/JgKL8gcJQYGnu0an7oAKAA/zh-cn_image_0000002825309915.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=F528AE1B2BB5B0515C4538A709479D7538E73D26D9077958974B5C44280D2DD1)

#### 实现原理

- 文本消息中的表情采用标签化存储和运行时解析渲染，将表情包的标签写入文本。
- 解析时使用parseEmojiContent()正则匹配标签并查表找到对应表情，未识别的标签按普通文本处理，实现文本与表情图片的混合展示。

#### 开发步骤

1. 构建表情映射表。
  ```
  // Build mapping table
  function buildUnifiedEmojiMap(): void {
    for (let i: number = 0; i < UNIFIED_EMOJI_LIST.length; i++) {
      const item: EmojiItem = UNIFIED_EMOJI_LIST[i];
      if (item.tag) {
        UNIFIED_EMOJI_MAP.set(item.tag, item);
      }
    }
  };
  ```
2. 解析文本中的表情标签。
  ```
  /**
   * Parse text content, splitting emoji tags into text segments and emoji segments
   * @param text Message text
   * @returns Segment array, text segments rendered with Text, emoji segments rendered with Image
   */
  export function parseEmojiContent(text: string): EmojiSegment[] {
    const segments: EmojiSegment[] = [];
    let lastIndex: number = 0;
    let match: RegExpExecArray | null = null;
  
    // Reset regex lastIndex
    EMOJI_TAG_REGEX.lastIndex = 0;
  
    while ((match = EMOJI_TAG_REGEX.exec(text)) !== null) {
      // Text segment before the tag
      if (match.index > lastIndex) {
        segments.push({
          type: 'text',
          value: text.substring(lastIndex, match.index)
        });
      }
  
      const tag: string = match[0];
      const emojiItem: EmojiItem | undefined = UNIFIED_EMOJI_MAP.get(tag);
      if (emojiItem) {
        segments.push({
          type: 'emoji',
          value: tag,
          resource: emojiItem.content
        });
      } else {
        // Unrecognized tags are treated as plain text
        segments.push({
          type: 'text',
          value: tag
        });
      }
      lastIndex = match.index + tag.length;
    }
  
    // Remaining text segment
    if (lastIndex < text.length) {
      segments.push({
        type: 'text',
        value: text.substring(lastIndex)
      });
    }
  
    return segments;
  }
  ```

#### 表情评论

#### 场景描述

长按任意消息，弹出表情选择面板，快速以表情对消息做出反应。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/5EZVe43-SwWIXIVDrVWDMg/zh-cn_image_0000002825310777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=64D6716859C9BA4FEDD92E5AAD52B3F44FE54970D332D00F3345247CA4D7F4CB)

#### 实现原理

- 长按手势触发：在消息气泡组件上绑定LongPressGesture，长按后依据按压点位置浮层展示EmojiReactionContent构建器构建的表情选择面板。
- 用户选择某个表情后，该表情被添加到消息的emojiComments数组中。
- 每个表情评论记录发送者列表，支持多人对同一条消息回复同一表情。
- 表情评论面板使用ForEach遍历EMOJI_REACTION_LIST；消息下方以角标形式展示评论表情与数量，点击可查看发送者列表。

#### 开发步骤

1. 长按消息弹出表情选择面板，所选表情写入emojiComments。
  ```
  @Builder
  EmojiReactionContent() {
    Column() {
      Text($r('app.string.choose_emoji'))
        .fontSize(10)
      List({ space: 10 }) {
        ForEach(EMOJI_REACTION_LIST, (emoji: EmojiItem) => {
          ListItem() {
            Column() {
              if (emoji.type === 'image') {
                Image(emoji.content)
                  .size({ width: 34, height: 34 })
                  .aspectRatio(1)
                  .objectFit(ImageFit.Contain)
                  .clip(true)
              } else {
                Text(emoji.content as string)
                  .fontSize(24)
              }
            }
            .padding(4)
            .borderRadius(8)
            .onClick(() => {
              let currentItem: Message | null = this.emojiReactionItem;
              if (currentItem !== null) {
                let existing: EmojiComment | undefined = currentItem.emojiComments.find(
                  (c: EmojiComment) => c.emojiResource === emoji.content
                );
                if (existing) {
                  if (!existing.senders.includes(this.user)) {
                    existing.senders.push(this.user);
                    existing.total += 1;
                  }
                } else {
                  let newComment: EmojiComment = new EmojiComment(
                    emoji.content, emoji.type, this.user, emoji.tag ?? ''
                  );
                  currentItem.emojiComments.push(newComment);
                }
                // Replace chatData reference to trigger ForEach re-render
                this.chatData = [...this.chatData];
              }
              this.showEmojiReaction = false;
              this.emojiReactionItem = null;
            })
          }
        }, (emoji: EmojiItem) => JSON.stringify(emoji))
      }
      .listDirection(Axis.Horizontal)
      .height(44)
      .margin({ top: 8 })
      .scrollBar(BarState.Off)
    }
    .width(this.getScreenWidthVp() * 0.6)
    .constraintSize({ minWidth: 240, maxWidth: 320 })
    .backgroundColor(Color.White)
    .padding(16)
    .alignItems(HorizontalAlign.Start)
    .borderRadius(8)
  }
  ```
2. 在消息下方展示表情评论，点击评论可查看发送者列表。
  ```
  if (item.emojiComments && item.emojiComments.length > 0) {
    Row({ space: 4 }) {
      ForEach(item.emojiComments, (comment: EmojiComment) => {
        Row({ space: 2 }) {
          if (comment.emojiType === 'image') {
            Image(comment.emojiResource)
              .width(18)
              .height(18)
              .objectFit(ImageFit.Contain)
          } else {
            Text(comment.emojiResource as string)
              .fontSize(14)
          }
          Text(comment.total.toString())
            .fontSize(11)
            .fontColor('#666666')
        }
        .padding({
          left: 6,
          right: 6,
          top: 2,
          bottom: 2
        })
        .backgroundColor('#F0F0F0')
        .borderRadius(12)
        .onClick(() => {
          this.reactionSendersList = comment.senders;
          this.reactionSendersEmoji = comment.emojiResource;
          this.showReactionSenders = true;
        })
        .bindPopup(this.showReactionSenders && this.reactionSendersEmoji === comment.emojiResource, {
          builder: this.ReactionSendersContent(),
          placement: Placement.Top,
          popupColor: Color.White,
          enableArrow: false,
          onStateChange: (event: PopupStateChangeEvent): void => {
            if (!event.isVisible) {
              this.showReactionSenders = false;
            }
          }
        })
      }, (comment: EmojiComment) => JSON.stringify(comment))
    }
    .margin({ top: 2 })
  }
  ```

#### 图片发送

#### 场景描述

发送图片时生成压缩预览图并在聊天中展示，压缩图同时存入应用沙箱并建立文本搜索索引，供查找聊天记录功能检索；点击缩略图可查看大图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/Apk8vVCNT2Kw6h591BqZyA/zh-cn_image_0000002796871364.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=680C3FEBF8064D9DEE42F355ABBBDF0CB7A99E5A512FA927A02DB2FC5AFDCF15)

#### 实现原理

- 图片发送通过photoAccessHelper.PhotoViewPicker从相册选择图片，单次最多可选9张。
- 读取图片尺寸后生成Base64格式的压缩预览图，消息的isImageMessage标记为true，imageBase64存储压缩预览图。
- 压缩图保存到应用沙箱并调用textSearchImage建立文本搜索索引，索引路径写入imageUri；若索引失败，例如预览器环境不支持该能力，不影响图片正常发送。

#### 开发步骤

相册选图与压缩发送。

```
private async pickImagesFromAlbum(): Promise<void> {
  try {
    let helper: photoAccessHelper.PhotoViewPicker = new photoAccessHelper.PhotoViewPicker();
    let pickerResult: photoAccessHelper.PhotoSelectResult = await helper.select({
      maxSelectNumber: 9,
      MIMEType: photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE
    });
    if (pickerResult && pickerResult.photoUris && pickerResult.photoUris.length > 0) {
      for (let uri of pickerResult.photoUris) {
        await this.sendImageMessage(uri);
      }
      this.listScroller.scrollEdge(Edge.End);
    }
  } catch (err) {
    console.error(`pickImagesFromAlbum failed: ${JSON.stringify(err)}`);
  }
}

private async sendImageMessage(uri: string): Promise<void> {
  let messageSent: Message = new Message(this.user, this.receiver, '[Image]', Date.now(), Status.SENT);
  messageSent.isImageMessage = true;
  let compressed: ArrayBuffer = new ArrayBuffer(0);
  try {
    let size = await ImageUtils.getImageSize(uri);
    messageSent.imageWidth = size.width;
    messageSent.imageHeight = size.height;

    compressed = await ImageUtils.compressImage(uri, 'image/jpeg', 30);
    messageSent.imageBase64 = ImageUtils.arrayBufferToDataUri(compressed, 'image/png');
  } catch (err) {
    console.error(`sendImageMessage failed: ${JSON.stringify(err)}`);
    return;
  }
  /* Save the compressed image into the sandbox and index it for text-based
   * image search. Indexing is unavailable in the previewer, so a failure
   * here must not block sending the image. */
  try {
    let indexedPath: string = await TextSearchImageUtil.saveAndIndexImage(this.context, compressed,
      TextSearchImageUtil.scopeOfSession(this.chatObject.id));
    if (indexedPath !== '') {
      messageSent.imageUri = indexedPath;
    }
  } catch (err) {
    console.error(`index image for search failed: ${JSON.stringify(err)}`);
  }
  let existingMsgs: Message[] = this.chatMessage.get(this.receiver) as Message[];
  this.chatMessage.set(this.receiver, [...existingMsgs, messageSent]);
}
```

#### 查找聊天记录

#### 场景描述

在聊天设置页点击"查找聊天记录"进入搜索页。按关键词搜索当前会话的文本和图片消息，文本匹配不区分大小写，结果按时间倒序展示；点击搜索结果可跳转回聊天页并定位到对应消息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/xNXiLJd_QOmrUFDyZgsIqQ/zh-cn_image_0000002796712192.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6E3CD707581E1358AF8071431EECECE3BD74E5D84CB1F917BA7097E90843D94)

#### 实现原理

- 搜索框输入关键词后防抖400ms触发搜索：先在当前会话的消息列表中以不区分大小写的方式过滤文本消息，再调用textSearchImage文本搜索图片能力检索图片消息并按相似度过滤，仅保留与关键词相似度不低于25%的图片，最后将两路结果按时间倒序合并为一条结果列表。
- 点击搜索结果后，将目标消息ID写入AppStorage，通过popToName返回聊天页。
- 聊天页在NavDestination的onShown回调中读取该ID，使用scrollToIndex将目标消息滚动到可视区顶部，实现消息定位。

#### 实现约束

[textSearchImage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/core-vision-text-search-image-api#textsearchimagesearch)的起始版本为26.0.0，[textSearchImage.search](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/core-vision-text-search-image-api#textsearchimagesearch)的参数query当前不支持纯数字和纯字母。

#### 开发步骤

1. 执行搜索，将文本消息过滤与图片检索的结果按时间倒序合并。
  ```
  private executeSearch(query: string): void {
    let seq: number = ++this.searchSeq;
    let messages: Message[] = this.chatMessage.get(this.chatObject.receiver) ?? [];
    // Case-insensitive matching: upper and lower case letters match each other
    let normalizedQuery: string = query.toLowerCase();
    let textHits: Message[] = messages.filter((item: Message): boolean => {
      return !item.isImageMessage && !item.isVoiceMessage && item.content.toLowerCase().includes(normalizedQuery);
    });
    this.searchResults = this.sortByTimeDesc(textHits);
    console.info(`SearchChatHistory query=${query}, key=${this.chatObject.receiver}, ` +
      `total=${messages.length}, textHits=${textHits.length}`);
    try {
      let scope: string = TextSearchImageUtil.scopeOfSession(this.chatObject.id);
      TextSearchImageUtil.searchImages(query, scope).then((hits: Array<textSearchImage.ImageObject>) => {
        if (seq !== this.searchSeq) {
          return;
        }
      let imageHits: Message[] = [];
      hits.forEach((img: textSearchImage.ImageObject) => {
        if (img.similarity < IMAGE_SEARCH_MIN_SIMILARITY) {
          return;
        }
        let matched: Message | undefined = messages.find((item: Message): boolean => {
          return item.isImageMessage && item.imageUri === img.imagePath;
        });
        if (matched !== undefined) {
          imageHits.push(matched);
        }
      });
        this.searchResults = this.sortByTimeDesc([...textHits, ...imageHits]);
      });
    } catch (err) {
      console.error(`search images failed: ${JSON.stringify(err)}`);
    }
  }
  ```
2. 点击搜索结果，写入目标消息ID并返回聊天页。
  ```
  private onResultClick(item: Message): void {
    AppStorage.setOrCreate('pendingScrollMessageId', item.id);
    AppRouter.popToName(Constants.CHAT_PAGE);
  }
  ```
3. 聊天页在重新展示时滚动定位到目标消息。
  ```
  // Scroll to the target message when the chat page is shown again
  private handlePendingScroll(): void {
    let pending: string = AppStorage.get<string>('pendingScrollMessageId') ?? '';
    if (pending !== '') {
      this.hasInitialScrollDone = true;
      // Position at the target message, not at the bottom: later viewport
      // resizes (e.g. keyboard closing) must not pull the list back down.
      this.stickToBottom = false;
      AppStorage.setOrCreate('pendingScrollMessageId', '');
      let fresh: Message[] = this.chatMessage.get(this.receiver) ?? this.chatData;
      if (fresh !== this.chatData) {
        this.chatData = fresh;
      }
      let index: number = this.chatData.findIndex((item: Message): boolean => item.id === pending);
      if (index >= 0) {
        this.listScroller.scrollToIndex(index, false, ScrollAlign.START);
      } else {
        this.listScroller.scrollEdge(Edge.End);
      }
      return;
    }
    if (this.hasInitialScrollDone) {
      return;
    }
    this.hasInitialScrollDone = true;
    setTimeout(() => {
      this.listScroller.scrollEdge(Edge.End);
    }, 50);
  }
  ```

#### 环境准备

- 本方案基于DevEco Studio 26.0.0 Release版本进行编译运行。
- 本方案基于API Version 26 Release版本进行开发与验证。
- 支持设备类型：直板机/平板/折叠屏。

#### 示例代码

[消息对话解决方案示例代码](https://gitcode.com/scenario_samples/ChatUnreadReminder)

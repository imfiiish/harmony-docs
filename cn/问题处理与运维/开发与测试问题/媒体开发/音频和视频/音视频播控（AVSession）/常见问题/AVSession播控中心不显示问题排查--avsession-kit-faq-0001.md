---
title: "AVSession播控中心不显示问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/avsession-kit-faq-0001
fileName: avsession-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音视频播控（AVSession） > 常见问题"
updated: "2026-10-27 03:22:48"
---
# AVSession播控中心不显示问题排查

**Q：音视频应用接入本地媒体会话（AVSession）后，在播控中心没有显示怎么办？**

**A**：播控中心的正常展示需要音视频应用正确接入媒体会话。

对于媒体类应用接入[AVSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-avsession-avsession)场景：

- 媒体类应用创建AVSession时需要选择会话类型（AVSessionType）为'audio'或者'video'。
- 在创建完成AVSession后，还必须要设元数据（AVMetadata），并至少注册一个控制命令（播放、暂停等），播控中心才能正常显示。

对于通话类应用接入AVSession场景：

- 通话类应用创建AVSession时需要选择会话类型（AVSessionType）为"voice_call"或"video_call"。
- 在6.0之前通话类应用接入AVSession不会在播控中心展示。在6.0之后，当应用在应用市场上架为通讯类应用时，可以在播控中心显示正在通话中，且可以使用播控中心的投播组件进行通话设备切换。

音视频应用接入AVSession的流程可参考：[应用接入AVSession](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/avsession-access-scene)。

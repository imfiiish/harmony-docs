---
title: "AVSession Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-avsessionkit-6021
fileName: js-apidiff-avsessionkit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# AVSession Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Custom type changed | Class Name: avSession; API declaration: type AVSessionType = 'audio' \| 'video' \| 'voice_call' \| 'video_call'; Difference: 'audio' \| 'video' \| 'voice_call' \| 'video_call' | Class Name: avSession; API declaration: type AVSessionType = 'audio' \| 'video' \| 'voice_call' \| 'video_call' \| 'photo'; Difference: 'audio' \| 'video' \| 'voice_call' \| 'video_call' \| 'photo' | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: avSession; API declaration: function getAVSession(context: Context): Promise<AVSession>; Difference: function getAVSession(context: Context): Promise<AVSession>; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: avSession; API declaration: type NoParamCallback = () => void; Difference: type NoParamCallback = () => void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: avSession; API declaration: type TwoParamCallback<T, G> = (data1: T, data2: G) => void; Difference: type TwoParamCallback<T, G> = (data1: T, data2: G) => void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: readonly sessionTag: string; Difference: readonly sessionTag: string; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: onPlay(callback: Callback<CommandInfo>): void; Difference: onPlay(callback: Callback<CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: onPlayNext(callback: Callback<CommandInfo>): void; Difference: onPlayNext(callback: Callback<CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: onPlayPrevious(callback: Callback<CommandInfo>): void; Difference: onPlayPrevious(callback: Callback<CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: onFastForward(callback: TwoParamCallback<number, CommandInfo>): void; Difference: onFastForward(callback: TwoParamCallback<number, CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: onRewind(callback: TwoParamCallback<number, CommandInfo>): void; Difference: onRewind(callback: TwoParamCallback<number, CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: offPlay(callback?: Callback<CommandInfo>): void; Difference: offPlay(callback?: Callback<CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: offPlayNext(callback?: Callback<CommandInfo>): void; Difference: offPlayNext(callback?: Callback<CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: offPlayPrevious(callback?: Callback<CommandInfo>): void; Difference: offPlayPrevious(callback?: Callback<CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: offFastForward(callback?: TwoParamCallback<number, CommandInfo>): void; Difference: offFastForward(callback?: TwoParamCallback<number, CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVSession; API declaration: offRewind(callback?: TwoParamCallback<number, CommandInfo>): void; Difference: offRewind(callback?: TwoParamCallback<number, CommandInfo>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: avSession; API declaration: interface MenuPosition Difference: interface MenuPosition | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: MenuPosition; API declaration: x: number; Difference: x: number; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: MenuPosition; API declaration: y: number; Difference: y: number; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: MenuPosition; API declaration: width: number; Difference: width: number; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: MenuPosition; API declaration: height: number; Difference: height: number; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVCastPickerOptions; API declaration: pickerStyle?: AVCastPickerStyle; Difference: pickerStyle?: AVCastPickerStyle; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVCastPickerOptions; API declaration: menuPosition?: MenuPosition; Difference: menuPosition?: MenuPosition; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AVControlCommand; API declaration: commandInfo?: CommandInfo; Difference: commandInfo?: CommandInfo; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: avSession; API declaration: interface CommandInfo Difference: interface CommandInfo | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: CommandInfo; API declaration: callerBundleName?: string; Difference: callerBundleName?: string; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: CommandInfo; API declaration: callerModuleName?: string; Difference: callerModuleName?: string; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: CommandInfo; API declaration: callerDeviceId?: string; Difference: callerDeviceId?: string; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: CommandInfo; API declaration: callerType?: CallerType; Difference: callerType?: CallerType; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: avSession; API declaration: enum CallerType Difference: enum CallerType | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: CallerType; API declaration: TYPE_CAST = 'cast' Difference: TYPE_CAST = 'cast' | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: CallerType; API declaration: TYPE_BLUETOOTH = 'bluetooth' Difference: TYPE_BLUETOOTH = 'bluetooth' | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: CallerType; API declaration: TYPE_NEARLINK = 'nearlink' Difference: TYPE_NEARLINK = 'nearlink' | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: CallerType; API declaration: TYPE_APP = 'app' Difference: TYPE_APP = 'app' | api/@ohos.multimedia.avsession.d.ts |

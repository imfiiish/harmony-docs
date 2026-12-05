---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-abilitykit-b105
fileName: js-apidiff-abilitykit-b105
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.1(13) > OS平台能力 > API变更清单 > HarmonyOS 5.0.1(13) Beta3引入的API"
updated: "2026-11-30 09:44:24"
---
# Ability Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：childProcessManager； API声明：function startArkChildProcess(srcEntry: string, args: ChildProcessArgs, options?: ChildProcessOptions): Promise<number>; 差异内容：16000050,16000061,401,801 | 类名：childProcessManager； API声明：function startArkChildProcess(srcEntry: string, args: ChildProcessArgs, options?: ChildProcessOptions): Promise<number>; 差异内容：16000050,16000061,16000062,401,801 | api/@ohos.app.ability.childProcessManager.d.ts |
| 新增API | NA | 类名：childProcessManager； API声明：function startNativeChildProcess(entryPoint: string, args: ChildProcessArgs, options?: ChildProcessOptions): Promise<number>; 差异内容：function startNativeChildProcess(entryPoint: string, args: ChildProcessArgs, options?: ChildProcessOptions): Promise<number>; | api/@ohos.app.ability.childProcessManager.d.ts |
| 新增API | NA | 类名：bundleManager； API声明：function getLaunchWant(): Want; 差异内容：function getLaunchWant(): Want; | api/@ohos.bundle.bundleManager.d.ts |
| 新增API | NA | 类名：ApplicationContext； API声明：setFontSizeScale(fontSizeScale: number): void; 差异内容：setFontSizeScale(fontSizeScale: number): void; | api/application/ApplicationContext.d.ts |
| 删除API | 类名：bundleManager； API声明：function verifyAbc(abcPaths: Array<string>, deleteOriginalFiles: boolean, callback: AsyncCallback<void>): void; 差异内容：function verifyAbc(abcPaths: Array<string>, deleteOriginalFiles: boolean, callback: AsyncCallback<void>): void; | NA | api/@ohos.bundle.bundleManager.d.ts |
| 删除API | 类名：bundleManager； API声明：function verifyAbc(abcPaths: Array<string>, deleteOriginalFiles: boolean): Promise<void>; 差异内容：function verifyAbc(abcPaths: Array<string>, deleteOriginalFiles: boolean): Promise<void>; | NA | api/@ohos.bundle.bundleManager.d.ts |
| 删除API | 类名：bundleManager； API声明：function deleteAbc(abcPath: string): Promise<void>; 差异内容：function deleteAbc(abcPath: string): Promise<void>; | NA | api/@ohos.bundle.bundleManager.d.ts |

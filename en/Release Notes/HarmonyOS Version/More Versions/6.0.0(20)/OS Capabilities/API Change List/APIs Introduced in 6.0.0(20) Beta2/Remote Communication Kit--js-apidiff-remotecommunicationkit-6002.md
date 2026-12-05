---
title: "Remote Communication Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-remotecommunicationkit-6002
fileName: js-apidiff-remotecommunicationkit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:13"
---
# Remote Communication Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: rcp; API declaration: export interface ResponseSendable Difference: export interface ResponseSendable | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly requestId: string; Difference: readonly requestId: string; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly statusCode: number; Difference: readonly statusCode: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly headers: ResponseHeaders; Difference: readonly headers: ResponseHeaders; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly effectiveUrl?: string; Difference: readonly effectiveUrl?: string; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly body?: ArrayBuffer; Difference: readonly body?: ArrayBuffer; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly downloadedTo?: DownloadedTo; Difference: readonly downloadedTo?: DownloadedTo; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly debugInfo?: DebugInfo[]; Difference: readonly debugInfo?: DebugInfo[]; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly timeInfo?: TimeInfo; Difference: readonly timeInfo?: TimeInfo; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly cookies?: ResponseCookie[]; Difference: readonly cookies?: ResponseCookie[]; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly httpVersion?: HttpVersion; Difference: readonly httpVersion?: HttpVersion; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly reasonPhrase?: string; Difference: readonly reasonPhrase?: string; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseSendable; API declaration: readonly cacheInfo?: CacheInfo; Difference: readonly cacheInfo?: CacheInfo; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface CacheControl Difference: export interface CacheControl | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheControl; API declaration: expirationPolicy?: TimeLimitedExpirationPolicy; Difference: expirationPolicy?: TimeLimitedExpirationPolicy; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheControl; API declaration: keepCache?: boolean; Difference: keepCache?: boolean; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheControl; API declaration: noCache?: boolean; Difference: noCache?: boolean; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheControl; API declaration: noStore?: boolean; Difference: noStore?: boolean; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheControl; API declaration: maxAge?: TimeInterval; Difference: maxAge?: TimeInterval; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheControl; API declaration: maxStale?: TimeInterval; Difference: maxStale?: TimeInterval; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheControl; API declaration: minFresh?: TimeInterval; Difference: minFresh?: TimeInterval; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheControl; API declaration: noTransform?: boolean; Difference: noTransform?: boolean; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheControl; API declaration: onlyIfCached?: boolean; Difference: onlyIfCached?: boolean; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface CacheInfo Difference: export interface CacheInfo | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheInfo; API declaration: originalRequestId: string; Difference: originalRequestId: string; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheInfo; API declaration: age: TimeInterval; Difference: age: TimeInterval; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export type TimeLimitedExpirationPolicy = AbsoluteTimeExpirationPolicy \| RelativeTimeExpirationPolicy \| SlidingTimeExpirationPolicy; Difference: export type TimeLimitedExpirationPolicy = AbsoluteTimeExpirationPolicy \| RelativeTimeExpirationPolicy \| SlidingTimeExpirationPolicy; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export type ExpirationPolicy = NeverExpirationPolicy \| TimeLimitedExpirationPolicy; Difference: export type ExpirationPolicy = NeverExpirationPolicy \| TimeLimitedExpirationPolicy; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface NeverExpirationPolicy Difference: export interface NeverExpirationPolicy | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: NeverExpirationPolicy; API declaration: kind: 'never'; Difference: kind: 'never'; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface AbsoluteTimeExpirationPolicy Difference: export interface AbsoluteTimeExpirationPolicy | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: AbsoluteTimeExpirationPolicy; API declaration: kind: 'absolute'; Difference: kind: 'absolute'; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: AbsoluteTimeExpirationPolicy; API declaration: time: Date; Difference: time: Date; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface RelativeTimeExpirationPolicy Difference: export interface RelativeTimeExpirationPolicy | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: RelativeTimeExpirationPolicy; API declaration: kind: 'relative'; Difference: kind: 'relative'; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: RelativeTimeExpirationPolicy; API declaration: time: TimeInterval; Difference: time: TimeInterval; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface SlidingTimeExpirationPolicy Difference: export interface SlidingTimeExpirationPolicy | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: SlidingTimeExpirationPolicy; API declaration: kind: 'sliding'; Difference: kind: 'sliding'; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: SlidingTimeExpirationPolicy; API declaration: time: TimeInterval; Difference: time: TimeInterval; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface TimeInterval Difference: export interface TimeInterval | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: TimeInterval; API declaration: units: TimeIntervalUnits; Difference: units: TimeIntervalUnits; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: TimeInterval; API declaration: value: number; Difference: value: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export type TimeIntervalUnits = 'seconds' \| 'minutes' \| 'hours' \| 'days'; Difference: export type TimeIntervalUnits = 'seconds' \| 'minutes' \| 'hours' \| 'days'; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface CachedResponse Difference: export interface CachedResponse | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CachedResponse; API declaration: timeStamp: Date; Difference: timeStamp: Date; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CachedResponse; API declaration: originalRequestId: string; Difference: originalRequestId: string; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CachedResponse; API declaration: statusCode: number; Difference: statusCode: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CachedResponse; API declaration: headers: rcp.ResponseHeaders; Difference: headers: rcp.ResponseHeaders; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CachedResponse; API declaration: body?: ArrayBuffer; Difference: body?: ArrayBuffer; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CachedResponse; API declaration: effectiveUrl?: string; Difference: effectiveUrl?: string; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CachedResponse; API declaration: httpVersion?: rcp.HttpVersion; Difference: httpVersion?: rcp.HttpVersion; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CachedResponse; API declaration: reasonPhrase?: string; Difference: reasonPhrase?: string; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CachedResponse; API declaration: extra?: ArrayBuffer; Difference: extra?: ArrayBuffer; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface ResponseCacheKey Difference: export interface ResponseCacheKey | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCacheKey; API declaration: url: URLOrString; Difference: url: URLOrString; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCacheKey; API declaration: method: HttpMethod; Difference: method: HttpMethod; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCacheKey; API declaration: extra?: string; Difference: extra?: string; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface ResponseCacheRecord Difference: export interface ResponseCacheRecord | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCacheRecord; API declaration: expirationPolicy: ExpirationPolicy; Difference: expirationPolicy: ExpirationPolicy; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCacheRecord; API declaration: response: CachedResponse; Difference: response: CachedResponse; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCacheRecord; API declaration: key: ResponseCacheKey; Difference: key: ResponseCacheKey; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface CacheConfiguration Difference: export interface CacheConfiguration | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheConfiguration; API declaration: persistent: PersistentStorageConfiguration; Difference: persistent: PersistentStorageConfiguration; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheConfiguration; API declaration: inMemory?: InMemoryCacheConfiguration; Difference: inMemory?: InMemoryCacheConfiguration; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheConfiguration; API declaration: maxItems?: number; Difference: maxItems?: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheConfiguration; API declaration: maxSize?: number; Difference: maxSize?: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheConfiguration; API declaration: defaultExpirationPolicy?: TimeLimitedExpirationPolicy; Difference: defaultExpirationPolicy?: TimeLimitedExpirationPolicy; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export type PersistentStorageConfiguration = FileSystemStorageConfiguration; Difference: export type PersistentStorageConfiguration = FileSystemStorageConfiguration; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface FileSystemStorageConfiguration Difference: export interface FileSystemStorageConfiguration | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: FileSystemStorageConfiguration; API declaration: kind: 'file-system'; Difference: kind: 'file-system'; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: FileSystemStorageConfiguration; API declaration: pathToFolder: string; Difference: pathToFolder: string; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface InMemoryCacheConfiguration Difference: export interface InMemoryCacheConfiguration | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: InMemoryCacheConfiguration; API declaration: maxItems?: number; Difference: maxItems?: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: InMemoryCacheConfiguration; API declaration: maxSize?: number; Difference: maxSize?: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export interface CacheState Difference: export interface CacheState | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheState; API declaration: size: number; Difference: size: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheState; API declaration: count: number; Difference: count: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: CacheState; API declaration: hitCount: number; Difference: hitCount: number; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export class ResponseCache Difference: export class ResponseCache | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCache; API declaration: close(): Promise<void>; Difference: close(): Promise<void>; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCache; API declaration: set(key: ResponseCacheKey, response: CachedResponse, expirationPolicy?: ExpirationPolicy): Promise<void>; Difference: set(key: ResponseCacheKey, response: CachedResponse, expirationPolicy?: ExpirationPolicy): Promise<void>; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCache; API declaration: get(key: ResponseCacheKey): Promise<ResponseCacheRecord>; Difference: get(key: ResponseCacheKey): Promise<ResponseCacheRecord>; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCache; API declaration: clear(): Promise<void>; Difference: clear(): Promise<void>; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCache; API declaration: getState(): Promise<CacheState>; Difference: getState(): Promise<CacheState>; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCache; API declaration: remove(key: ResponseCacheKey): Promise<boolean>; Difference: remove(key: ResponseCacheKey): Promise<boolean>; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: ResponseCache; API declaration: removeMultiple(url: URLOrString, matchKind: URLMatchKind, method?: HttpMethod): Promise<boolean>; Difference: removeMultiple(url: URLOrString, matchKind: URLMatchKind, method?: HttpMethod): Promise<boolean>; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export type URLMatchKind = 'exact' \| 'as-substring'; Difference: export type URLMatchKind = 'exact' \| 'as-substring'; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export function createResponse(request: Request, cachedResponse: CachedResponse, currentTime: Date): Response; Difference: export function createResponse(request: Request, cachedResponse: CachedResponse, currentTime: Date): Response; | api/@hms.collaboration.rcp.d.ts |
| API added | NA | Class Name: rcp; API declaration: export function createCachedResponse(response: Response, timeStamp?: Date): CachedResponse; Difference: export function createCachedResponse(response: Response, timeStamp?: Date): CachedResponse; | api/@hms.collaboration.rcp.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: Request; API declaration: cacheControl?: CacheControl; Difference: cacheControl?: CacheControl; | api/@hms.collaboration.rcp.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Session; API declaration: fetchForSendable(request: Request): Promise<ResponseSendable>; Difference: fetchForSendable(request: Request): Promise<ResponseSendable>; | api/@hms.collaboration.rcp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Configuration; API declaration: cache?: ResponseCache; Difference: cache?: ResponseCache; | api/@hms.collaboration.rcp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Response; API declaration: readonly cacheInfo?: CacheInfo; Difference: readonly cacheInfo?: CacheInfo; | api/@hms.collaboration.rcp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SessionConfiguration; API declaration: cacheControl?: CacheControl; Difference: cacheControl?: CacheControl; | api/@hms.collaboration.rcp.d.ts |

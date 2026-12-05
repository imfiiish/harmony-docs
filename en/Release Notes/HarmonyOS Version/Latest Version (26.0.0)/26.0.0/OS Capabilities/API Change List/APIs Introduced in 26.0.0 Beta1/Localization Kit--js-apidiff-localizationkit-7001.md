---
title: "Localization Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-localizationkit-7001
fileName: js-apidiff-localizationkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Localization Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：I18NUtil； API declaration：static convertCanonicalLocaleIdentifier(locale: string): string; Difference：static convertCanonicalLocaleIdentifier(locale: string): string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：I18NUtil； API declaration：static setUnicodeWrappedBidiDirection(text: string, direction: 'RTL' \| 'LTR'): string; Difference：static setUnicodeWrappedBidiDirection(text: string, direction: 'RTL' \| 'LTR'): string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：Unicode； API declaration：static detectEncoding(bytes: Uint8Array): EncodingInfo; Difference：static detectEncoding(bytes: Uint8Array): EncodingInfo; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export interface EncodingInfo Difference：export interface EncodingInfo | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：EncodingInfo； API declaration：encodingName: string; Difference：encodingName: string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：EncodingInfo； API declaration：confidence: number; Difference：confidence: number; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：TimeZone； API declaration：public isDaylightSavingTime(date: Date): boolean; Difference：public isDaylightSavingTime(date: Date): boolean; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：TimeZone； API declaration：static setAppDefaultTimeZoneById(zoneID: string): void; Difference：static setAppDefaultTimeZoneById(zoneID: string): void; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：TimeZone； API declaration：static getAppDefaultTimeZone(): TimeZone; Difference：static getAppDefaultTimeZone(): TimeZone; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export class SymbolDateTimeFormat Difference：export class SymbolDateTimeFormat | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolDateTimeFormat； API declaration：public format(date?: Date \| number): string; Difference：public format(date?: Date \| number): string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolDateTimeFormat； API declaration：public formatRange(startDate: Date \| number \| bigint, endDate: Date \| number \| bigint): string; Difference：public formatRange(startDate: Date \| number \| bigint, endDate: Date \| number \| bigint): string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolDateTimeFormat； API declaration：public formatRangeToParts(startDate: Date \| number \| bigint, endDate: Date \| number \| bigint): Intl.DateTimeRangeFormatPart[]; Difference：public formatRangeToParts(startDate: Date \| number \| bigint, endDate: Date \| number \| bigint): Intl.DateTimeRangeFormatPart[]; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolDateTimeFormat； API declaration：public formatToParts(date?: Date \| number): Intl.DateTimeFormatPart[]; Difference：public formatToParts(date?: Date \| number): Intl.DateTimeFormatPart[]; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolDateTimeFormat； API declaration：public resolvedOptions(): ResolvedSymbolDateTimeFormatOptions; Difference：public resolvedOptions(): ResolvedSymbolDateTimeFormatOptions; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export interface SymbolDateTimeFormatOptions Difference：export interface SymbolDateTimeFormatOptions | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolDateTimeFormatOptions； API declaration：amPMSymbol?: string[] \| undefined; Difference：amPMSymbol?: string[] \| undefined; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export interface ResolvedSymbolDateTimeFormatOptions Difference：export interface ResolvedSymbolDateTimeFormatOptions | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ResolvedSymbolDateTimeFormatOptions； API declaration：amPMSymbol?: string[]; Difference：amPMSymbol?: string[]; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export class SymbolNumberFormat Difference：export class SymbolNumberFormat | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormat； API declaration：public format(value: number \| bigint): string; Difference：public format(value: number \| bigint): string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormat； API declaration：public formatRange(startRange: number, endRange: number): string; Difference：public formatRange(startRange: number, endRange: number): string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormat； API declaration：public formatToParts(value?: number \| bigint): Intl.NumberFormatPart[]; Difference：public formatToParts(value?: number \| bigint): Intl.NumberFormatPart[]; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormat； API declaration：public formatRangeToParts(startRange: number, endRange: number): Intl.NumberFormatPart[]; Difference：public formatRangeToParts(startRange: number, endRange: number): Intl.NumberFormatPart[]; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormat； API declaration：public resolvedOptions(): ResolvedSymbolNumberFormatOptions; Difference：public resolvedOptions(): ResolvedSymbolNumberFormatOptions; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export interface SymbolNumberFormatOptions Difference：export interface SymbolNumberFormatOptions | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormatOptions； API declaration：zero?: string \| undefined; Difference：zero?: string \| undefined; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormatOptions； API declaration：nan?: string \| undefined; Difference：nan?: string \| undefined; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormatOptions； API declaration：minusSign?: string \| undefined; Difference：minusSign?: string \| undefined; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormatOptions； API declaration：plusSign?: string \| undefined; Difference：plusSign?: string \| undefined; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormatOptions； API declaration：infinity?: string \| undefined; Difference：infinity?: string \| undefined; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：SymbolNumberFormatOptions； API declaration：groupingSeparator?: string \| undefined; Difference：groupingSeparator?: string \| undefined; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export interface ResolvedSymbolNumberFormatOptions Difference：export interface ResolvedSymbolNumberFormatOptions | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ResolvedSymbolNumberFormatOptions； API declaration：zero?: string; Difference：zero?: string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ResolvedSymbolNumberFormatOptions； API declaration：nan?: string; Difference：nan?: string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ResolvedSymbolNumberFormatOptions； API declaration：minusSign?: string; Difference：minusSign?: string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ResolvedSymbolNumberFormatOptions； API declaration：plusSign?: string; Difference：plusSign?: string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ResolvedSymbolNumberFormatOptions； API declaration：infinity?: string; Difference：infinity?: string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ResolvedSymbolNumberFormatOptions； API declaration：groupingSeparator?: string; Difference：groupingSeparator?: string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export class ISO8601DateTimeFormat Difference：export class ISO8601DateTimeFormat | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ISO8601DateTimeFormat； API declaration：public format(date: Date): string; Difference：public format(date: Date): string; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export interface ISO8601DateTimeFormatOptions Difference：export interface ISO8601DateTimeFormatOptions | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ISO8601DateTimeFormatOptions； API declaration：dateFormat?: 'calendar' \| 'ordinal' \| 'week'; Difference：dateFormat?: 'calendar' \| 'ordinal' \| 'week'; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ISO8601DateTimeFormatOptions； API declaration：timePrecision?: 'dateOnly' \| 'hours' \| 'minutes' \| 'seconds' \| 'milliSeconds'; Difference：timePrecision?: 'dateOnly' \| 'hours' \| 'minutes' \| 'seconds' \| 'milliSeconds'; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ISO8601DateTimeFormatOptions； API declaration：separatorStyle?: 'extended' \| 'basic'; Difference：separatorStyle?: 'extended' \| 'basic'; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ISO8601DateTimeFormatOptions； API declaration：timeZone?: TimeZone; Difference：timeZone?: TimeZone; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ISO8601DateTimeFormatOptions； API declaration：displayTimeZone?: boolean; Difference：displayTimeZone?: boolean; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export function getChineseCalendar(locale?: Intl.Locale): ChineseCalendar; Difference：export function getChineseCalendar(locale?: Intl.Locale): ChineseCalendar; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export class ChineseCalendar Difference：export class ChineseCalendar | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendar； API declaration：public setChineseCalendarTime(chineseCalendarTime: ChineseCalendarTime): void; Difference：public setChineseCalendarTime(chineseCalendarTime: ChineseCalendarTime): void; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendar； API declaration：public static checkLeapMonth(gregorianYear: number, cyclicalYear: number, month: number): boolean; Difference：public static checkLeapMonth(gregorianYear: number, cyclicalYear: number, month: number): boolean; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：i18n； API declaration：export interface ChineseCalendarTime Difference：export interface ChineseCalendarTime | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendarTime； API declaration：gregorianYear: number; Difference：gregorianYear: number; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendarTime； API declaration：cyclicalYear: number; Difference：cyclicalYear: number; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendarTime； API declaration：month: number; Difference：month: number; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendarTime； API declaration：date: number; Difference：date: number; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendarTime； API declaration：isLeapMonth?: boolean; Difference：isLeapMonth?: boolean; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendarTime； API declaration：hour?: number; Difference：hour?: number; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendarTime； API declaration：minute?: number; Difference：minute?: number; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ChineseCalendarTime； API declaration：second?: number; Difference：second?: number; | api/@ohos.i18n.d.ts |
| API added | NA | Class Name：ResourceManager； API declaration：getResourceName(resId: number): string; Difference：getResourceName(resId: number): string; | api/@ohos.resourceManager.d.ts |

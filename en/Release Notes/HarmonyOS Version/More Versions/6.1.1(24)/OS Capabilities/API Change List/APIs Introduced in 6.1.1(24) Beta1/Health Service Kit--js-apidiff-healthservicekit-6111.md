---
title: "Health Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-healthservicekit-6111
fileName: js-apidiff-healthservicekit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# Health Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: workout; API declaration: interface SportInfo Difference: interface SportInfo | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SportInfo; API declaration: sportType: number; Difference: sportType: number; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SportInfo; API declaration: sportState: SportState; Difference: sportState: SportState; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function getCurrentSportInfo(): Promise<SportInfo>; Difference: function getCurrentSportInfo(): Promise<SportInfo>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: enum SportState Difference: enum SportState | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SportState; API declaration: IDLE = 0 Difference: IDLE = 0 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SportState; API declaration: READY = 1 Difference: READY = 1 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SportState; API declaration: RUNNING = 2 Difference: RUNNING = 2 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SportState; API declaration: PAUSED = 3 Difference: PAUSED = 3 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SportState; API declaration: STOPPED = 4 Difference: STOPPED = 4 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: healthDataTypes; API declaration: const MENSTRUAL_CYCLE: healthStore.DataType; Difference: const MENSTRUAL_CYCLE: healthStore.DataType; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: type MenstrualCycle = { status: number; remarks?: string; }; Difference: type MenstrualCycle = { status: number; remarks?: string; }; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: type MenstrualCycleDetail = { menstrualFlow?: MenstrualFlow[]; dysmenorrhea?: Dysmenorrhea[]; physicalSymptoms?: PhysicalSymptoms[]; mood?: Mood[]; skin?: Skin[]; sexuality?: Sexuality[]; ovulationTestPaper?: OvulationTestPaper[]; cervicalMucus?: CervicalMucus[]; }; Difference: type MenstrualCycleDetail = { menstrualFlow?: MenstrualFlow[]; dysmenorrhea?: Dysmenorrhea[]; physicalSymptoms?: PhysicalSymptoms[]; mood?: Mood[]; skin?: Skin[]; sexuality?: Sexuality[]; ovulationTestPaper?: OvulationTestPaper[]; cervicalMucus?: CervicalMucus[]; }; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: interface MenstrualFlow Difference: interface MenstrualFlow | api/@hms.health.store.d.ts |
| API added | NA | Class Name: MenstrualFlow; API declaration: volume: number; Difference: volume: number; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: interface Dysmenorrhea Difference: interface Dysmenorrhea | api/@hms.health.store.d.ts |
| API added | NA | Class Name: Dysmenorrhea; API declaration: level: number; Difference: level: number; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: interface PhysicalSymptoms Difference: interface PhysicalSymptoms | api/@hms.health.store.d.ts |
| API added | NA | Class Name: PhysicalSymptoms; API declaration: physicalSymptoms: string; Difference: physicalSymptoms: string; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: interface Mood Difference: interface Mood | api/@hms.health.store.d.ts |
| API added | NA | Class Name: Mood; API declaration: mood: string; Difference: mood: string; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: interface Skin Difference: interface Skin | api/@hms.health.store.d.ts |
| API added | NA | Class Name: Skin; API declaration: skinStatus: string; Difference: skinStatus: string; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: interface Sexuality Difference: interface Sexuality | api/@hms.health.store.d.ts |
| API added | NA | Class Name: Sexuality; API declaration: sexuality: number; Difference: sexuality: number; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: interface OvulationTestPaper Difference: interface OvulationTestPaper | api/@hms.health.store.d.ts |
| API added | NA | Class Name: OvulationTestPaper; API declaration: result: number; Difference: result: number; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: interface CervicalMucus Difference: interface CervicalMucus | api/@hms.health.store.d.ts |
| API added | NA | Class Name: CervicalMucus; API declaration: cervicalMucus: number; Difference: cervicalMucus: number; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthModels; API declaration: type MenstrualCycle = healthStore.HealthSequence<healthFields.MenstrualCycle, healthFields.MenstrualCycleDetail>; Difference: type MenstrualCycle = healthStore.HealthSequence<healthFields.MenstrualCycle, healthFields.MenstrualCycleDetail>; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthSequenceHelper; API declaration: namespace menstrualCycle Difference: namespace menstrualCycle | api/@hms.health.store.d.ts |
| API added | NA | Class Name: menstrualCycle; API declaration: const DATA_TYPE: healthStore.DataType; Difference: const DATA_TYPE: healthStore.DataType; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: menstrualCycle; API declaration: type Model = healthModels.MenstrualCycle; Difference: type Model = healthModels.MenstrualCycle; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: menstrualCycle; API declaration: type Fields = healthFields.MenstrualCycle; Difference: type Fields = healthFields.MenstrualCycle; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: menstrualCycle; API declaration: type DetailFields = healthFields.MenstrualCycleDetail; Difference: type DetailFields = healthFields.MenstrualCycleDetail; | api/@hms.health.store.d.ts |

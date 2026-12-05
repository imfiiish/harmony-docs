---
title: "Enterprise Space Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-enterprisespacekit-6101
fileName: js-apidiff-enterprisespacekit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:12"
---
# Enterprise Space Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: spaceManager; API declaration: function queryWorkspace(queryFlag: QueryType): Promise<WorkspaceInfo[]>; Difference: 1020400007 | Class Name: spaceManager; API declaration: function queryWorkspace(queryFlag: QueryType): Promise<WorkspaceInfo[]>; Difference: NA | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: enum SpaceGuidePolicy Difference: enum SpaceGuidePolicy | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: SpaceGuidePolicy; API declaration: SHOW = 0 Difference: SHOW = 0 | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: SpaceGuidePolicy; API declaration: HIDE = 1 Difference: HIDE = 1 | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: interface StatusBarIcon Difference: interface StatusBarIcon | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: StatusBarIcon; API declaration: white: image.PixelMap; Difference: white: image.PixelMap; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: StatusBarIcon; API declaration: black: image.PixelMap; Difference: black: image.PixelMap; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: interface AuthResult Difference: interface AuthResult | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: AuthResult; API declaration: result: number; Difference: result: number; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: AuthResult; API declaration: workspaceId: number; Difference: workspaceId: number; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function setWorkspaceStatusBarIcon(icon: StatusBarIcon, workspaceId?: number): Promise<void>; Difference: function setWorkspaceStatusBarIcon(icon: StatusBarIcon, workspaceId?: number): Promise<void>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function authenticate(enterpriseAuthInfo: WorkspaceDomainInfo, credential: Uint8Array): Promise<AuthResult>; Difference: function authenticate(enterpriseAuthInfo: WorkspaceDomainInfo, credential: Uint8Array): Promise<AuthResult>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function getAccessToken(businessParams: Record<string, string>): Promise<Uint8Array>; Difference: function getAccessToken(businessParams: Record<string, string>): Promise<Uint8Array>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function setWorkspaceLocalName(localName: string, workspaceId?: number): Promise<void>; Difference: function setWorkspaceLocalName(localName: string, workspaceId?: number): Promise<void>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |

---
title: "Enterprise Space Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-enterprisespacekit-6003
fileName: js-apidiff-enterprisespacekit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Enterprise Space Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace spaceManager Difference: declare namespace spaceManager | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: interface CreateWorkspaceParams Difference: interface CreateWorkspaceParams | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: CreateWorkspaceParams; API declaration: shortName: string; Difference: shortName: string; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: interface WorkspaceDomainInfo Difference: interface WorkspaceDomainInfo | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceDomainInfo; API declaration: domain: string; Difference: domain: string; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceDomainInfo; API declaration: workspaceName: string; Difference: workspaceName: string; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceDomainInfo; API declaration: accountId?: string; Difference: accountId?: string; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceDomainInfo; API declaration: isAuthenticated?: boolean; Difference: isAuthenticated?: boolean; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceDomainInfo; API declaration: serverConfigId?: string; Difference: serverConfigId?: string; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: interface WorkspaceInfo Difference: interface WorkspaceInfo | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: workspaceId: number; Difference: workspaceId: number; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: localName: string; Difference: localName: string; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: shortName?: string; Difference: shortName?: string; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: isUnlocked: boolean; Difference: isUnlocked: boolean; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: photo: string; Difference: photo: string; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: createTime: number; Difference: createTime: number; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: lastLoginTime: number; Difference: lastLoginTime: number; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: serialNumber: number; Difference: serialNumber: number; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: isActivated: boolean; Difference: isActivated: boolean; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: isCreateCompleted: boolean; Difference: isCreateCompleted: boolean; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: isAllowedToBeDeleted: boolean; Difference: isAllowedToBeDeleted: boolean; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceInfo; API declaration: domainInfo: WorkspaceDomainInfo; Difference: domainInfo: WorkspaceDomainInfo; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: interface EventData Difference: interface EventData | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: EventData; API declaration: event: EventType; Difference: event: EventType; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: EventData; API declaration: currentWorkspaceId?: number; Difference: currentWorkspaceId?: number; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: enum WorkspaceType Difference: enum WorkspaceType | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: WorkspaceType; API declaration: ADMIN = 0 Difference: ADMIN = 0 | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: enum QueryType Difference: enum QueryType | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: QueryType; API declaration: ALL = 0 Difference: ALL = 0 | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: QueryType; API declaration: NON_DELETABLE = 1 Difference: NON_DELETABLE = 1 | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: enum EventType Difference: enum EventType | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: EventType; API declaration: EVENT_WORKSPACE_SWITCHED = 0 Difference: EVENT_WORKSPACE_SWITCHED = 0 | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function createWorkspace(localName: string, workspaceType: WorkspaceType, params?: CreateWorkspaceParams): Promise<WorkspaceInfo>; Difference: function createWorkspace(localName: string, workspaceType: WorkspaceType, params?: CreateWorkspaceParams): Promise<WorkspaceInfo>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function enableWorkspace(enable: boolean): Promise<void>; Difference: function enableWorkspace(enable: boolean): Promise<void>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function queryWorkspace(queryFlag: QueryType): Promise<WorkspaceInfo[]>; Difference: function queryWorkspace(queryFlag: QueryType): Promise<WorkspaceInfo[]>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function removeWorkspace(workspaceId: number): Promise<void>; Difference: function removeWorkspace(workspaceId: number): Promise<void>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function setWorkspaceInfo(workspaceId: number, domainInfo: WorkspaceDomainInfo): Promise<void>; Difference: function setWorkspaceInfo(workspaceId: number, domainInfo: WorkspaceDomainInfo): Promise<void>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function setWorkspaceProfilePhoto(workspaceId: number, photo: string): Promise<void>; Difference: function setWorkspaceProfilePhoto(workspaceId: number, photo: string): Promise<void>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function subscribeEvent(eventId: EventType[], callback: AsyncCallback<EventData>): number; Difference: function subscribeEvent(eventId: EventType[], callback: AsyncCallback<EventData>): number; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function unsubscribeEvent(subscribeId: number): void; Difference: function unsubscribeEvent(subscribeId: number): void; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: fileTransfer; API declaration: function policyPush(policyContext: string): void; Difference: function policyPush(policyContext: string): void; | api/@hms.enterpriseSpaceService.fileTransfer.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.enterpriseSpaceService.spaceManager.d.ts Difference: EnterpriseSpaceKit | api/@hms.enterpriseSpaceService.spaceManager.d.ts |

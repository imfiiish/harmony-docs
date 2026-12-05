---
title: "What should I do if an error occurs when I define a method in a custom component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-486
fileName: faqs-arkui-486
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# What should I do if an error occurs when I define a method in a custom component?

**Symptom**

Some methods in the framework defined in @Component have the same names as those defined by developers in @Component. As a result, the methods in the framework are overridden, and the error message "is not callable" may be displayed or an application exception may occur.

**Solution**

To avoid runtime exceptions caused by the same name of a method defined by a developer in a custom component and a method defined by the custom component framework, developers can refer to the following table. Developers need to define different names for the methods listed in the table to prevent runtime exceptions.

| Names of Methods or Attributes Defined by the Custom Component Already |  |  |  |
| --- | --- | --- | --- |
| isRenderInProgress | isInitialRenderDone | runReuse_ | paramsGenerator_ |
| watchedProps | recycleManager_ | hasBeenRecycled_ | preventRecursiveRecycle_ |
| delayRecycleNodeRerender | delayRecycleNodeRerenderDeep | defaultConsume_ | reconnectConsume_ |
| providedVars_ | dirtyElementIdsNeedsUpdateSynchronously_ | localStoragebackStore_ | ownObservedPropertiesStore__ |
| get ownObservedPropertiesStore_ | obtainOwnObservedProperties | get localStorage_ | set localStorage_ |
| get isViewV2() | aboutToBeDeleted | aboutToBeDeletedInternal | purgeDeleteElmtId |
| purgeVariableDependenciesOnElmtIdOwnFunc | debugInfoStateVars | initAllowComponentFreeze | setActiveInternal |
| onActiveInternal | onInactiveInternal | purgeVariableDependenciesOnElmtId | initialRender |
| rerender | updateRecycleElmtId | updateStateVars | initialRenderView |
| UpdateElement | delayCompleteRerender | flushDelayCompleteRerender | forceRerenderNode |
| collectElementsNeedToUpdateSynchronously | viewPropertyHasChanged | uiNodeNeedUpdateV2 | performDelayedUpdate |
| declareWatch | addProvidedVar | findProvidePU__ | initializeConsume |
| reconnectToConsume | disconnectedConsume | markElemenDirtyById | updateDirtyElements |
| observeComponentCreation | observeComponentCreation2 | getOrCreateRecycleManager | getRecycleManager |
| hasRecycleManager | initRecycleManager | rebuildUpdateFunc | observeRecycleComponentCreation |
| aboutToReuseInternal | stopRecursiveRecycle | aboutToRecycleInternal | recycleSelf |
| isRecycled | UpdateLazyForEachElements | createStorageLink | createStorageProp |
| createLocalStorageLink | createLocalStorageProp | debugInfoView | debugInfoViewInternal |
| debugInfoDirtyDescendantElementIds | debugInfoDirtyDescendantElementIdsInternal | __mkRepeatAPI | reuseOrCreateNewComponent |
| dirtDescendantElementIds_ | monitorIdsDelayedUpdate | monitorIdsDelayedUpdateForAddMonitor_ | computedIdsDelayedUpdate |
| recyclePoolV2_ | resetStateVarsOnReuse | aboutToReuseInternals | aboutToRecycleInternal |
| freezeRecycledComponent | unfreezeReusedComponent | getOrCreateRecyclePool | getRecyclePool |
| hasRecyclePool | cleanupRecycledElmtId | get isViewV2 | purgeDeleteElmtId |
| aboutToBeDeletedInternal | initialRenderView | resetMonitorsOnReuse | resetComputed |
| resetConsumer | observeComponentCreation2 | initParam | updateParam |
| resetParam | uiNodeNeedUpdateV2 | updateDirtyElements | UpdateElement |
| getViewV2ChildById | addDelayedMonitorIdsForAddMonitor | addDelayedComputedIds | setActiveInternal |
| performDelayedUpdate | findProvidePU__ | get localStorage_() | reuseOrCreateNewComponent |
| debugInfoDirtDescendantElementIdsInternal | debugInfoStateVars | __mkRepeatAPI | debugInfoView |
| debugInfoViewInternal | debugInfoDirtDescendantElementIds | observeRecycleComponentCreation | debugInfo__ |
| recycleSelf | finalizeConstruction | hasBeenRecycled_ | paramsGenerator_ |
| inactiveComponents_ | get isReusable_() | compareNumber | currentlyRenderedElmtIdStack_ |
| dirtDescendantElementIds_ | dirtRetakenElementIds_ | parent_ | renderingPaused |
| isDeleting_ | isCompFreezeAllowed_ | prebuildFuncQueues | propertyChangedFuncQueues |
| extraInfo_ | __isBlockRecycleOrReuse__ | elmtIdsDelayedUpdate_ | prebuildPhase_ |
| isPrebuilding_ | prebuildingElmtId_ | doRecycle | doReuse |
| nativeViewPartialUpdate | create | createRecycle | markNeedUpdate |
| syncInstanceId | restoreInstanceId | getInstanceId | markStatic |
| finishUpdateFunc | setCardId | getCardId | elmtIdExists |
| isLazyItemRender | isFirstRender | findChildByIdForPreview | resetRecycleCustomNode |
| queryNavDestinationInfo | queryNavigationInfo | queryRouterPageInfo | getUIContext |
| sendStateInfo | getUniqueId | setIsV2 | getDialogController |
| allowReusableV2Descendant | id__() | updateId | scheduleDelayedUpdate |
| get elmtIdsDelayedUpdate | setParent | getParent | removeChild |
| aboutToBeDeleted | isDeleting | setDeleting | setDeleteStatusRecursively |
| isCompFreezeAllowed | setActiveCount | getChildViewV2ForElmtId | purgeVariableDependenciesOnElmtIdOwnFunc |
| debugInfo__ | debugInfoRegisteredElmtIds | debugInfoElmtIds | dumpStateVars |
| debugInfoStateVars | isViewActive | purgeVariableDependenciesOnElmtId | initialRender |
| rerender | get isViewV2 | updateRecycleElmtId | updateStateVars |
| UpdateElement | dumpReport | forceCompleteRerender | __ClearAllRecycle__PUV2ViewBase__Internal |
| forceRerenderNode | hasNodeUpdateFunc | pauseRendering | restoreRendering |
| forEachUpdateFunction | getNodeById | getCurrentlyRenderedElmtId | debugInfoViewHierarchy |
| debugInfoUpdateFuncByElmtId | debugInfoUpdateFuncByElmtIdInternal | debugInfoInactiveComponents | __mkRepeatAPI |
| findViewInHierarchy | onDumpInfo | printDFXHeader | processOnDumpCommands |
| traverseChildDoRecycleOrReuse | processPropertyChangedFuncQueue | setPrebuildPhase | isNeedBuildPrebuildCmd |
| prebuildComponent | isEnablePrebuildInMultiFrame | ifElseBranchUpdateFunctionDirtyRetaken | onDumpInspector |
| prebuildPhase_ | activeCount_ | isView_ | childrenWeakrefMap_ |
| builderNodeWeakrefMap_ | updateFuncByElmtId | id_ | shareLocalStorage_ |
| __parentViewBuildNode__ | __enableBuilderNodeConsume__ | __elmtId2Repeat___ | arkThemeScopeManager |
| ifElseBranchUpdateFunctionDirtyRetaken | forceCompleteRerender | forceRerenderNode | purgeDeleteElmtId |
| findProvidePU__ | id__() | debugInfo__() | debugInfoElmtId |
| getChildById | addChild | setParentBuilderNode__ | addChildBuilderNode |
| propagateToChildrenToConnected | removeChildBuilderNode | clearChildBuilderNode | propagateToChildrenToDisconnected |
| purgeDeletedElmtIds | updateStateVarsOfChildByElmtId | createOrGetNode | ifElseBranchUpdateFunction |
| setArkThemeScopeManager | onWillApplyThemeInternally | getShareLocalStorage | setShareLocalStorage |
| propagateToChildren | setActiveInternal |  |  |

---
title: "Rule Changes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-codelinter-rules-change
fileName: ide-codelinter-rules-change
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules"
updated: "2026-12-03 06:51:36"
---
# Rule Changes

#### 26.0.1.290

**New Rules**

- @performance/suggest-use-socket-in-async-thread
- @correctness/request-user-authorization-second-time-check
- @correctness/reasons-for-user-grant-check
- @correctness/paste-board-for-user-grant-check

#### 26.0.0.621

**New Rules**

- @compatibility/deprecate-api-check

#### 26.0.0.461

**New Rules**

- @correctness/accessibility-label-check
- @correctness/accessibility-focus-redundancy-check
- @correctness/accessibility-type-redundancy-check
- @correctness/accessibility-status-missing-check

#### 6.1.0.609

**New Rules**

- @performance/custom-node-memory-leak-check
- @performance/state-variable-usage-in-ui-format-check
- @correctness/multimedia-use-stride-in-image-receiver
- @correctness/v1-nested-object-property-change-format-check
- @correctness/v1-state-object-member-used-in-function-parameter-check

#### 6.0.2.636

**New Rules**

- @correctness/redundant-dependency-check
- @cross-device-app-dev/immersive-effect-check

#### 6.0.1.246

**New Rules**

- @compatibility/api-compatibility-check

#### 6.0.0.848

**New Rules**

- @security/no-unsafe-kdf
- @security/no-unsafe-sm4
- @security/no-unsafe-sm2-key
- @security/no-unsafe-sm2-cipher
- @security/no-unsafe-ecdh
- @security/no-unsafe-huks

#### 6.0.0.828

**New Rules**

- @performance/no-use-any-import
- @performance/avoid-overusing-custom-component-check
- @performance/bad-deep-clone-check
- @performance/reasonable-audio-use-check
- @performance/reasonable-sensor-use-check
- @performance/reasonable-gps-use-check
- @performance/reuse-date-instances-check
- @performance/crypto-replacement-check
- @performance/monitor-invisible-area-in-image-animation
- @performance/datashare-query-unrelease-check
- @performance/dark-color-mode-check
- @performance/update-state-var-between-animatetos-check
- @performance/tabs-on-change-check
- @performance/nested-post-frame-callback-check
- @cross-device-app-dev/window-size-change-listener-check

#### 6.0.0.418

**New Rules**

- @performance/web-on-active-check
- @performance/gif-hardware-decoding-check
- @cross-device-app-dev/one-multi-breakpoint-check

Changed rules

- @typescript-eslint/explicit-function-return-type: option allowArkTS added. The default value is false. If this option is set to true, the .ets file can be checked.

#### 5.1.0.828

**New Rules**

- @performance/web-cache-mode-check
- @correctness/audio-interrupt-check
- @correctness/audio-pause-or-mute-check
- @correctness/avsession-metadata-check
- @correctness/avsession-buttons-check
- @correctness/image-interpolation-check
- @correctness/image-pixel-format-check
- @performance/hp-ffrt-no-use-std

Changed rules

- @performance/hp-arkui-use-taskpool-for-web-request: moved from the recommended rule set to the all rule set.

#### 5.0.7.100

**New Rules**

- @performance/foreach-index-check
- @performance/js-code-cache-by-precompile-check
- @performance/js-code-cache-by-interception-check
- @performance/init-list-component
- @correctness/listen-default-network-change
- @correctness/listen-multi-network-concurrent
- @security/no-unsafe-3des

**Changed Rules**

- @performance/high-frequency-log-check: adds a check on the frequently called function onWillScroll.
- @typescript-eslint/prefer-readonly-parameter-types and @typescript-eslint/no-magic-numbers: changes the default severity from error to warn.
- @typescript-eslint/lines-between-class-members: updated from requiring blank lines between member variables to no longer requiring blank lines between member variables.
- @security/no-unsafe-hash: adds checks for insecure hash algorithms in the @ohos/crypto-js package.
- @security/no-unsafe-mac: adds checks for insecure MAC algorithms in the @ohos/crypto-js package.

#### 5.0.5.200

**Changed Rules**

- @performance/hp-arkui-avoid-empty-callback: moved from the recommended rule set to the all rule set.
- @performance/hp-arkui-use-word-break-to-replace-zero-width-space: moved from the recommended rule set to the all rule set.
- @performance/hp-arkui-remove-redundant-nest-container: moved from the recommended rule set to the all rule set.
- @performance/hp-arkui-remove-container-without-property: : moved from the recommended rule set to the all rule set.
- @performance/sparse-array-check: moved from the recommended rule set to the all rule set.
- @performance/number-init-check: moved from the recommended rule set to the all rule set.
- @performance/typed-array-check: moved from the recommended rule set to the all rule set.

#### 5.0.3.800

**New Rules**

- @performance/hp-arkui-reduce-pangesture-distance
- @performance/hp-arkui-suggest-use-get-anonymousid-async
- @performance/multiple-associations-state-var-check
- @performance/constant-property-referencing-check-in-loops
- @performance/foreach-args-check

**Changed Rules**

- @security/specified-interface-call-chain-check: adds namespace, type, interface, enum, and struct support; changes the configuration type of the namespace field from string to array.

- @performance/high-frequency-log-check: changes the default severity from suggestion to warn; added to the all rule set.
- @performance/number-init-check: changes the default severity from warn to suggestion; added to the recommended rule set.
- @performance/start-window-icon-check: changes the default severity from warn to suggestion; added to the recommended rule set.
- @performance/sparse-array-check: changes the default severity from warn to suggestion; added to the recommended rule set.
- @performance/typed-array-check: changes the default severity from warn to suggestion; added to the recommended rule set.
- @performance/waterflow-data-preload-check: added to the recommended rule set.
- @performance/hp-arkts-no-use-any-export-current: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkts-no-use-any-export-other: added to the recommended rule set.
- @performance/hp-arkui-avoid-empty-callback: changes the severity from warn to suggestion.
- @performance/hp-arkui-avoid-update-auto-state-var-in-aboutToReuse: added to the recommended rule set.
- @performance/hp-arkui-image-async-load: moved from the recommended rule set to the all rule set.
- @performance/hp-arkui-load-on-demand: changes the severity from suggestion to warn.
- @performance/hp-arkui-no-stringify-in-lazyforeach-key-generator: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkui-remove-container-without-property: changes the severity from warn to suggestion.
- @performance/hp-arkui-remove-redundant-nest-container: changes the severity from warn to suggestion.
- @performance/hp-arkui-replace-nested-reusable-component-by-builder: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkui-suggest-cache-avplayer: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkui-suggest-reuseid-for-if-else-reusable-component: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkui-suggest-use-effectkit-blur: added to the recommended rule set.
- @performance/hp-arkui-use-grid-layout-options: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkui-use-local-var-to-replace-state-var: changes the severity from suggestion to warn.
- @performance/hp-arkui-use-onAnimationStart-for-swiper-preload: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkui-use-reusable-component: changes the severity from suggestion to warn.
- @performance/hp-arkui-use-row-column-to-replace-flex: moved from the recommended rule set to the all rule set.
- @performance/hp-arkui-use-scale-to-replace-attr-animateto: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkui-use-taskpool-for-web-request: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkui-use-transition-to-replace-animateto: changes the severity from suggestion to warn; added to the recommended rule set.
- @performance/hp-arkui-use-word-break-to-replace-zero-width-space: added to the recommended rule set.
- @performance/hp-arkui-set-cache-count-for-lazyforeach-grid: changes the severity from warn to suggestion.

**Removed Rules**

- @performance/hp-arkui-wrap-waterflow-if-else-footer

#### 5.0.3.600

**New Rules**

- @performance/hp-arkui-wrap-waterflow-if-else-footer
- @performance/hp-arkui-remove-unchanged-state-var
- @performance/hp-arkts-no-use-any-export-current
- @performance/hp-arkts-no-use-any-export-other
- @performance/hp-arkui-suggest-cache-avplayer
- @performance/hp-arkui-suggest-use-effectkit-blur
- @performance/lottie-animation-destroy-check
- @performance/timezone-interface-check

**Changed Rules**

For certain scenarios of the following rules, Code Linter checks report errors after DevEco Studio is upgraded to 5.0.3.600, which do not occur in previous versions.

- @typescript-eslint/no-unnecessary-condition
  ```
  // Scenario 1: logical expression check
  interface GeneratedTypeLiteralInterface {}
  declare let foo: GeneratedTypeLiteralInterface;
  foo ??= 1; // This does not trigger an error before the upgrade, but it will after the upgrade.
  // Scenario 2: In chain expressions where non-nullity can be inferred, there is no need to add null checks.
  interface GeneratedTypeLiteralInterface {
    bar: () => number;
  }
  type Foo = GeneratedTypeLiteralInterface | null;
  declare const foo: Foo;
  foo?.bar()?.toExponential(); // This does not trigger an error before the upgrade, but it will after the upgrade.
  ```

- @typescript-eslint/promise-function-async
  ```
  // In scenarios where a function's return type is not explicitly defined and the return value could be a Promise, the function should be defined as async.
  function promiseInUnionWithoutExplicitReturnType(p: boolean) { // This does not trigger an error before the upgrade, but it will after the upgrade.
    return p ? Promise.resolve(5) : 5;
  }
  ```

- @typescript-eslint/member-ordering
  ```
  // When the optionalityOrder option is configured and the class property does not contain optional variables, the order option configured in the rule is ineffective in previous versions.
  // Rule settings: "@typescript-eslint/member-ordering": ["error", {"default": {"memberTypes": 'never', "order": 'natural-case-insensitive', "optionalityOrder": 'required-first',}}].
  class X {
    b: string = '';
    a: string = ''; // This does not trigger an error before the upgrade, but it will after the upgrade.
  }
  ```

- @typescript-eslint/naming-convention
  ```
  // Support for checking typeMethod in the interface
  // Rule settings: "@typescript-eslint/naming-convention": ["error", {selector: 'typeMethod', format: ['PascalCase']}].
  interface SOME_INTERFACE {
    someMethod: () => void; // This does not trigger an error before the upgrade, but it will after the upgrade.
    some_property: string;
  }
  ```

- @typescript-eslint/ban-types
  ```
  // Support for checking the type after extend and implements
  // Rule settings: "@typescript-eslint/ban-types": ["error",{"types": {"Bar": {"message": ""}}}].
  interface Bar {}
  interface Baz {}
  interface Foo extends Bar, Baz {} // This does not trigger an error before the upgrade, but it will after the upgrade.
  ```

- @typescript-eslint/no-floating-promises
  ```
  // Scenario 1: .finally() is considered as not effectively handling potential exceptions that may occur in the Promise.
  Promise.reject().finally(() => {}) // This does not trigger an error before the upgrade, but it will after the upgrade.
  // Scenario 2: If the second parameter in .then() is undefined or null, it is considered as not effectively handling potential exceptions that may occur in the Promise.
  Promise.resolve().then(() => {}, undefined); // This does not trigger an error before the upgrade, but it will after the upgrade.
  Promise.resolve().then(() => {}, null); // This does not trigger an error before the upgrade, but it will after the upgrade.
  ```

- @typescript-eslint/no-inferrable-types
  ```
  // Support for checking the parameter type in the constructor
  class Foo {
    constructor(param: boolean = true) {} // This does not trigger an error before the upgrade, but it will after the upgrade.
  }
  ```

- @typescript-eslint/prefer-readonly
  ```
  interface GeneratedObjectLiteralInterface {
    prop?: string
  }
  
  class Test {
  // Support for checking private properties
    #testObj: GeneratedObjectLiteralInterface = {}; // This does not trigger an error before the upgrade, but it will after the upgrade.
  
    public test(): void {
      this.#testObj?.prop;
    }
  }
  ```

#### 5.0.3.500

**New Rules**

- @security/no-unsafe-dh-key
- @security/no-unsafe-dsa-key
- @security/no-unsafe-rsa-key
- @performance/hp-arkui-use-attributeUpdater-control-refresh-scope
- @performance/hp-arkui-use-id-in-get-resource-sync-api
- @performance/hp-arkui-use-transition-to-replace-animateto
- @performance/hp-arkui-remove-redundant-state-var
- @performance/hp-arkui-use-taskpool-for-web-request
- @security/specified-interface-call-chain-check
- @hw-stylistic/file-naming-convention

**Changed Rules**

- @performance/high-frequency-log-check: moved from the all rule set to the recommended rule set.

**Removed Rules**

- @performance/object-creation-check
- @performance/hp-arkui-limit-refresh-scope
- @performance/lazyforeach-args-check

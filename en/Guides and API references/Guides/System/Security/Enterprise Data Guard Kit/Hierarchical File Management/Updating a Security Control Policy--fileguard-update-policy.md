---
title: "Updating a Security Control Policy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-update-policy
fileName: fileguard-update-policy
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:19"
---
# Updating a Security Control Policy

#### Use Cases

Enterprise Data Guard Kit allows apps to deliver control policies to HarmonyOS for security control.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [updatePolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#updatepolicy)(policy: string, callback: AsyncCallback<void>): void | Updates a security control policy using a callback. |
| [updatePolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#updatepolicy-1)(policy: string): Promise<void> | Updates a security control policy using a promise. |
| [getPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#getpolicy)(): Promise<string \| null> | Obtains the content of the control policy that takes effect on the current device using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { bundleManager } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [updatePolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#updatepolicy) API to update a security control policy in either of the following ways:
  - Update a security control policy using a callback.
    ```
    const TAG: string = 'FileGuard_Policy';
    const DOMAIN: number = 0x0000;
    
    /**
     * Update a security control policy and returns the result asynchronously using a callback.
     * @param accountId: user ID
     */
    async function updatePolicyCallback(accountId: number) {
      let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION |
        bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
      let bundleInfo: bundleManager.BundleInfo = await bundleManager.getBundleInfoForSelf(bundleFlags);
      let appId: string = bundleInfo.signatureInfo.appId;
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let policy: string = '{' +
        // Network policy
        '"net_intercept_toggle":1,' +
        '"default_policy":1,' +
        '"boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
        '"netsegment_trustlist":["10.0.0.0-10.255.255.255","192.168.0.0-192.168.255.255"],' +
        '"netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '"netsegment_update_type": 0,' +
        '"net_reject_cache_time":30,' +
        // File policy
        '"usb_intercept_toggle":1,' +
        '"smb_client_intercept_toggle":1,' +
        '"smb_server_intercept_toggle":1,' +
        '"new_file_audit_toggle":1,' +
        '"kia_variant_toggle":1,' +
        '"audit_filter_toggle":1,' +
        '"print_intercept_toggle":0,' +
        // Bluetooth policy
        '"bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '"bluetooth_intercept_time":30,' +
        // NearLink policy
        '"nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '"nearlink_intercept_time":30,' +
        // Multi-user policy
        `"user_id":${accountId},` +
        // List of trusted apps
        `"trust_app_list":["${appId}"],` +
        '"kia_file_access_toggle":0,' +
        // Five categories of custom tags
        '"Tag1":{' +
        '   "tag":"sensitive",' +
        '   "usb_intercept_toggle":1,' +
        '   "net_intercept_toggle":1,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  },' +
        '"Tag2":{' +
        '   "tag":"confidential",' +
        '   "usb_intercept_toggle":1,' +
        '   "net_intercept_toggle":1,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  },' +
        '"Tag3":{' +
        '   "tag":"public",' +
        '   "usb_intercept_toggle":0,' +
        '   "net_intercept_toggle":0,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  },' +
        '"Tag4":{' +
        '   "tag":"general",' +
        '   "usb_intercept_toggle":1,' +
        '   "net_intercept_toggle":0,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  },' +
        '"Tag5":{' +
        '   "tag":"special",' +
        '   "usb_intercept_toggle":1,' +
        '   "net_intercept_toggle":1,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  }' +
        '}';
      guard.updatePolicy(policy, (err: BusinessError) => {
        if (err) {
          hilog.error(DOMAIN, TAG, `Failed to update policy. Code: ${err.code}, message: ${err.message}.`);
        } else {
          hilog.info(DOMAIN, TAG, `Succeeded in updating policy.`);
        }
      });
    }
    ```
  - Update a security control policy using a promise.
    ```
    const TAG: string = 'FileGuard_Policy';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Update a security control policy and returns the result asynchronously using a promise.
     * @param accountId: user ID
     */
    async function updatePolicyPromise(accountId: number) {
      let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION |
        bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
      let bundleInfo: bundleManager.BundleInfo = await bundleManager.getBundleInfoForSelf(bundleFlags);
      let appId: string = bundleInfo.signatureInfo.appId;
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let policy: string = '{' +
        // Network policy
        '"net_intercept_toggle":1,' +
        '"default_policy":1,' +
        '"boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
        '"netsegment_trustlist":["10.0.0.0-10.255.255.255","192.168.0.0-192.168.255.255"],' +
        '"netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '"netsegment_update_type": 0,' +
        '"net_reject_cache_time":30,' +
        // File policy
        '"usb_intercept_toggle":1,' +
        '"smb_client_intercept_toggle":1,' +
        '"smb_server_intercept_toggle":1,' +
        '"new_file_audit_toggle":1,' +
        '"kia_variant_toggle":1,' +
        '"audit_filter_toggle":1,' +
        '"print_intercept_toggle":0,' +
        // Bluetooth policy
        '"bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '"bluetooth_intercept_time":30,' +
        // NearLink policy
        '"nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '"nearlink_intercept_time":30,' +
        // Multi-user policy
        `"user_id":${accountId},` +
        // List of trusted apps
        `"trust_app_list":["${appId}"],` +
        '"kia_file_access_toggle":0,' +
        // Five categories of custom tags
        '"Tag1":{' +
        '   "tag":"sensitive",' +
        '   "usb_intercept_toggle":1,' +
        '   "net_intercept_toggle":1,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  },' +
        '"Tag2":{' +
        '   "tag":"confidential",' +
        '   "usb_intercept_toggle":1,' +
        '   "net_intercept_toggle":1,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  },' +
        '"Tag3":{' +
        '   "tag":"public",' +
        '   "usb_intercept_toggle":0,' +
        '   "net_intercept_toggle":0,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  },' +
        '"Tag4":{' +
        '   "tag":"general",' +
        '   "usb_intercept_toggle":1,' +
        '   "net_intercept_toggle":0,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  },' +
        '"Tag5":{' +
        '   "tag":"special",' +
        '   "usb_intercept_toggle":1,' +
        '   "net_intercept_toggle":1,' +
        '   "boundary":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_trustlist":["10.0.0.0-10.255.255.255"],' +
        '   "netsegment_blocklist":["172.16.0.0-172.31.255.255"],' +
        '   "smb_client_intercept_toggle":1,' +
        '   "smb_server_intercept_toggle":1,' +
        '   "print_intercept_toggle":1,' +
        '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
        '   "bluetooth_intercept_time":30,' +
        '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
        '   "nearlink_intercept_time":30' +
        '  }' +
        '}';
      guard.updatePolicy(policy).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in updating policy.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to update policy. Code: ${err.code}, message: ${err.message}.`);
      });
    }
    ```
3. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [getPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#getpolicy) API to obtain the control policy that takes effect on the current device.
  ```
  const TAG: string = 'FileGuard_Policy';
  const DOMAIN: number = 0x0000;
  
  // ...
  /**
   * Obtain the content of the control policy that takes effect on the current device.
   */
  function getPolicyPromise() {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    guard.getPolicy().then((policy: string | null) => {
      if (policy === null) {
        hilog.info(DOMAIN, TAG, `The obtained policy is null.`);
        return;
      }
      hilog.info(DOMAIN, TAG, `Succeeded in getting policy. policy length: ${policy.length}`);
      // The returned string is too long and is printed in multiple parts.
      let len: number = 2000; // Print 2000 characters at a time.
      let totalLen: number = policy.length;
      for (let i: number = 0; i < totalLen; i += len) {
        let end: number = Math.min(i + len, totalLen);
        let item: string = policy.substring(i, end);
        hilog.info(DOMAIN, TAG, `policy: ${item}`);
      }
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, `Failed to get policy. Code: ${err.code}, message: ${err.message}.`);
    });
  }
  ```

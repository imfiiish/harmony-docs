---
title: "Threat Process Termination"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-virusremediation-terminate
fileName: enterprisethreatprotection-virusremediation-terminate
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit > Virus Detection And Handling"
updated: "2026-12-02 11:53:19"
---
# Threat Process Termination

Since 26.0.0, the threat process termination API is added to provide enterprise security app with the capability of handling malicious and suspicious processes.

#### Basic Concepts

Threat process termination is a proactive defense method. It terminates processes that have been identified as malicious or risky, thereby eliminating the carriers of threats and preventing attacks to protect device security. This capability is mainly intended for enterprise-level security vendors, helping their security products automatically or controllably clear threats in the client environment.

#### Use Cases

Third-party antivirus software can terminate threat processes within the specified specifications. Typical use cases include immediate blocking of threats detected by real-time protection, forcible termination of non-compliant software or behaviors, and rapid threat containment during emergency response events.

#### API Description

For details about this API, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#terminateprocess).

| API | Description |
| --- | --- |
| terminateProcess(pid: number): Promise<void> | Called by a third-party anti-virus app to terminate a threat process. |

#### Development Procedure

1. Import the required module.
  ```
  import { virusRemediation } from '@kit.EnterpriseThreatProtectionKit';
  ```
2. Call the [terminateProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#terminateprocess) API to terminate a threat process with a specified PID.
  ```
  function terminateProcessPromise() {
    let pid: number = 0;
    virusRemediation.terminateProcess(pid).then(() => {
      console.info(`Succeeded in terminating process.`);
    }).catch((err: BusinessError) => {
      if (err.code === 1023807001) {
        console.error('Process not found.');
      } else if (err.code === 1023807002) {
        console.error('Access and disposal are denied for this process.');
      } else if (err.code === 1023807003) {
        console.error(`Access to other users' processes is not allowed.`);
      } else {
        console.error(`Failed to terminate process. Code: ${err.code}, message: ${err.message}.`);
      }
    });
  }
  ```

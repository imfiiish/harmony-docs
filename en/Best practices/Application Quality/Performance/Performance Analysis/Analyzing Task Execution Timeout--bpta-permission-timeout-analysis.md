---
title: "Analyzing Task Execution Timeout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-permission-timeout-analysis
fileName: bpta-permission-timeout-analysis
lang: en
section: "Best practices > Application Quality > Performance  > Performance Analysis"
updated: "2026-11-23 13:52:53"
---
# Analyzing Task Execution Timeout

During app development, you may expect that a piece of service logic is executed within the expected time. If the service logic is not executed within the expected time, the task times out.

Task timeout detection involves both main thread and task execution that can be implemented using HiCollie. The selected service logic is proactively monitored within a user-defined duration. The main thread can also be detected using the default duration for timeout. For details, see [HiCollie](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hicollie).

For details about the principles, log obtaining methods, and specifications of task timeout detection, see [Task Timeout Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apptask-timeout-guidelines).

#### Analysis

1. Main thread timeout
  During [main thread timeout detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apptask-timeout-guidelines#main-thread-timeout-detection), stacks are sampled for multiple times and then clustered to provide the final stack. When analyzing such problems, you only need to focus on the stack related to the service logic (the stack with the highest hit count) and optimize the stack.

#### Analysis Procedure

1. Example: Stacks are sampled during main thread timeout, where the number indicates the number of sampling hits
  ```
  9 #00 pc 0000757c /system/bin/appspawn(55679d09bcdea35bb1e0d4e1d9a3e58f)
      9 #01 pc 000731c0 /system/lib/ld-musl-aarch64.so.1(add9e521e4eaf5cb009d4260f3b69ccd)
          9 #02 pc 000090a9 /system/bin/appspawn(main+396)(55679d09bcdea35bb1e0d4e1d9a3e58f)
              9 #03 pc 0000ab5d /system/bin/appspawn(AppSpawnRun+100)(55679d09bcdea35bb1e0d4e1d9a3e58f)
                  9 #04 pc 0000e7f1 /system/lib/chipset-pub-sdk/libbegetutil.z.so(RunLoop_+200)(52ace27d827ad482439bf32cc75bb17b)
                  ......
                                          9 #21 pc 00107aec /system/lib/ld-musl-aarch64.so.1(__pthread_cond_timedwait+628)(add9e521e4eaf5cb009d4260f3b69ccd)
  1 #00 pc 00032e67 /system/lib/platformsdk/libmmi-util.z.so(OHOS::MMI::UDSSocket::OnReadPackets(OHOS::MMI::CircleStreamBuffer&, std::__h::function<void (OHOS::MMI::NetPacket&)>)+158)(99e56bc765f9208f7b7ba8b268886a59)
      1 #01 pc 0000312e5 /system/lib/platformsdk/libmmi-client.z.so(OHOS::MMI::ClientMsgHandler::OnMsgHandler(OHOS::MMI::UDSClient const&, OHOS::MMI::NetPacket&)+340)(66ac85e964777ae89f0c26c339093cd1)
          1 #02 pc 0003016b /system/lib/platformsdk/libmmi-client.z.so(OHOS::MMI::ClientMsgHandler::OnPointerEvent(OHOS::MMI::UDSClient const&, OHOS::MMI::NetPacket&)+1222)(66ac85e964777ae89f0c26c339093cd1)
              1 #03 pc 0003b96b /system/lib/platformsdk/libmmi-client.z.so(OHOS::MMI::InputManagerImpl::OnPointerEvent(std::__h::shared_ptr<OHOS::MMI::PointerEvent>)+1370)(66ac85e964777ae89f0c26c339093cd1)
                  1 #04 pc 00095903 /system/lib/platformsdk/libwm.z.so(OHOS::Rosen::InputEventListener::OnInputEvent(std::__h::shared_ptr<OHOS::MMI::PointerEvent>) const+478)(9c40c5f416d6f830435126998fbcad42)
                  ......
                                          1 #21 pc 003f5c55 /system/lib/platformsdk/libark_jsruntime.so(4e6a2651ec80a7f639233f414d6486fe)
                                              1 #22 at anonymous (/entry/build/default/cache/default/default@CompileArkTS/esmodule/debug/entry/src/main/ets/pages/Index.js:67:17)
                                                  1 #23 at wait2 (/entry/build/default/cache/default/default@CompileArkTS/esmodule/debug/entry/src/main/ets/pages/Index.js:16:12)
                                                  ......
  ```
  As shown in the preceding example, after subscribing to related events and obtaining the log information, you can check the stack based on the number before #xx. After excluding the system stack, you can search for the stack related to the service logic. A larger number indicates that the sampling stack is hit more frequently and is more likely to be optimized. In the preceding example, you need to analyze whether the service execution duration logic of #22 is proper.

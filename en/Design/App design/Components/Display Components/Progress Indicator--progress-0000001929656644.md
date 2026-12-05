---
title: "Progress Indicator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/progress-0000001929656644
fileName: progress-0000001929656644
lang: en
section: "Design > App design > Components > Display Components"
updated: "2026-01-27 09:42:48"
---
# Progress Indicator

A progress indicator is a common mobile UI component that provides feedback during content loading or long-running operations. It reassures users that the app is still active and has not stopped responding. For indeterminate progress (such as the HarmonyOS feature animation effect), see [LoadingProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-loadingprogress). For determinate progress, see [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174247.32361266908278469088561048745495:50001231000000:2800:AE4C7A25434F116285F172BB053050F8E8257B93D600EFEB8F9DAB87CD040372.png)

#### How to Use

**Use the progress indicator only when there is content to be loaded or the user needs to wait.** The progress visualization applies to content loading, such as web page loading and video buffering, as well as other operations such as file upload and download, app installation and update, and time-consuming tasks like data processing and file transfer.

**Use a proper progress style.** The progress indicator should clearly display the progress of the current operation to reflect the remaining time. For a determinate operation, display the exact percentage of completion. For an indeterminate operation, display an infinite loop animation. The progress indicator is supposed to update the progress of the operation in real time.

**Provide explicit visual feedback.** Use two distinguished colors for the overall progress and real-time progress. Too similar colors may confuse users. Ensure consistent visual style based on the brand color of your app.

**Provide a clear indication of progress.** When handling data with a defined completion path, use progress indicators that show the specific completion status, such as linear progress bars and circular progress bars. For details about all progress types, see [ProgressStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress#progressstyle).

In practice, UI description is required for determinate progress. Providing a progress bar with specific data helps improve users' reading efficiency.

|  |  |
| --- | --- |
| Linear progress bar loading animation, shown in linear style. | Use a linear progress bar animation for tasks that complete within 400 ms, and play the animation for the full 400 ms duration. |
|  |  |
| Capsule-shaped progress bar loading animation in capsule style. At both ends, the bar transitions smoothly between an arc and a straight line. In the middle section, the progress indicator moves to the right. | Circular progress bar loading animation in eclipse style. |

#### Device Difference

#### Wearable

**Progress Indicator on Wearables**

- Circular progress bars primarily rely on text to describe the current operation. The information layout can be adjusted based on the usage scenario and the type of task being performed.
- Linear progress bars, compared with the more flexible layouts of circular progress bars, mainly adopt a layout of text above and a linear progress indicator below.

Circular progress bar showing real-time progress

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174247.04168535174957666692918190981170:50001231000000:2800:779BC60A444361C624EB495D0C1182A30A19B6AC7B7AFE12F3E5953166773D63.png)

Circular progress bar showing task progress

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174247.50233307282058249030157179131631:50001231000000:2800:B035DFC5974B5B8E0FC38B74F4F170B6540EB3DD8390F454C8FCCE79F1C2DDBA.png)![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174247.68460396966946629375454368542639:50001231000000:2800:B909B307FD70CDBC9B6E4C107B82948AF6C8BDAD845593716287741D8927C612.png)

Linear progress bar showing task progress

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174247.00971788109098176241802292003213:50001231000000:2800:3178F9C36184008712D4CD1258C040B55257CE29CE911F3D53922D0900A61830.png)

**Indeterminate Progress**

An indeterminate progress bar is used for scenarios such as full-page loading or establishing a data connection, where the completion time is unpredictable and waiting periods can be long. To address these issues, provide clear text to pacify the user, explaining why the waiting time is long, or provide other function choices. For details about the APIs for development, see [LoadingProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-loadingprogress).

|  |  |
| --- | --- |
| A combination of components | Full-page loading |

#### Development Documents

[Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress)

[LoadingProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-loadingprogress)

---
title: "Application UX Standards for PCs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-2in1-0000001777895636
fileName: ux-guidelines-2in1-0000001777895636
lang: en
section: "Design > App design > Application UX Experience Standards"
updated: "2025-10-31 09:28:55"
---
# Application UX Standards for PCs

Standards listed in this topic are specific to PCs. Additionally, applications must comply with standards applicable to PCs in *Application UX Standards for General Devices* and *Application UX Standards for Large-Screen Devices*.

#### Window Responsiveness

5.1.1 Window-based Running

|  |  |  |
| --- | --- | --- |
| Standard No. | 5.1.1 | Window-based running |
| Standard Description | Except for gaming applications, applications should support window-based running. It is recommended that the default window size be used when an application is launched. For applications that require a window size different from the default size, you can change the window size as required. |  |
| Test Method | Open an application and check the window size. |  |
| Determination Criteria | The window is displayed in the default size. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Supported by system capabilities |  |

5.1.2 Window State Transition

|  |  |  |
| --- | --- | --- |
| Standard No. | 5.1.2 | Window state transition |
| Standard Description | The application opened on PCs should support window state transitions via the window controller. 1. Except for gaming applications, the application must support switching between full-screen/maximized window, minimized window, and closed state via the window controller. Minimization and closure functions are mandatory, while maximization is recommended. 2. The order of window state transition buttons from left to right shall be Maximize, Minimize, and Close. |  |
| Test Method | Use the window controller to resize the application window. |  |
| Determination Criteria | 1. Except for gaming applications, the application can switch between full-screen/maximized window, minimized window, and other-sized window via the window controller. Minimization and closure functions are mandatory, while maximization is recommended. 2. The order of window state transition buttons from left to right shall be Maximize, Minimize, and Close. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive#section168201953194710). |  |

5.1.3 Window Size Adjustment

|  |  |  |
| --- | --- | --- |
| Standard No. | 5.1.3 | Window size adjustment |
| Standard Description | The application window can be resized between the minimum and the maximum sizes by dragging the mouse. During adjustment, the application UI content can dynamically respond to window size changes in real time without any layout display disorders. |  |
| Test Method | Resize the window and check the application window and UI content. |  |
| Determination Criteria | The application window can be resized between the minimum and the maximum sizes.During adjustment, the application UI content can dynamically respond to window size changes in real time, and no layout display disorders occur. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | PCs |  |
| Special Items to Be Considered | None |  |
| System Capability |  |  |

5.1.4 Split-screen Display and Window Display Ratio Adjustment

|  |  |  |
| --- | --- | --- |
| Standard No. | 5.1.4 | Split-screen display and window display ratio adjustment |
| Standard Description | The application supports split-screen mode with a draggable splitter to adjust window proportions. The UI content dynamically adapts to these proportion changes, ensuring consistent and functional display across all configurations. |  |
| Test Method | Enable the split-screen mode for the application, adjust the display ratio, and check the application window and UI content. |  |
| Determination Criteria | The application can be displayed in the split-screen mode, and no display exception occurs during window ratio adjustment. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Product Details Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison#section112893356386). |  |

5.1.5 Window Content Status Retaining

|  |  |  |
| --- | --- | --- |
| Standard No. | 5.1.5 | Window content status retaining |
| Standard Description | During size adjustments, form transformations, and when gaining or losing focus, the application window should retain the status of its contents such as the typed text, selected text or images, and selected items (like those in lists and grids). |  |
| Test Method | Adjust the window size, window status, and focus status, and check the window content. |  |
| Determination Criteria | The window content status remains the same. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Supported by system capabilities |  |

5.1.6 Application Subwindow Following on Foldable PCs

|  |  |  |
| --- | --- | --- |
| Standard No. | 5.1.6 | Application subwindow following on foldable PCs |
| Standard Description | For foldable PCs in the folded state, any application subwindow shall adhere to the dual-screen independent feedback principle. This means a subwindow triggered on the top or bottom screen must appear on the same top or bottom screen, respectively. Additionally, the subwindow must avoid the center axis. |  |
| Test Method | Open an app and check whether the subwindow is on the same screen as the main window. |  |
| Determination Criteria | 1. For foldable PCs in the folded state, if the main window is on the top screen, any opened subwindow shall also appear on the top screen. 2. For foldable PCs in the folded state, if the main window is on the bottom screen, any opened subwindow shall also appear on the bottom screen. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldable PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Supported by system capabilities |  |

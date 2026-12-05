---
title: "Keyboard"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-keyboard-0000001928070488
fileName: hmi-keyboard-0000001928070488
lang: en
section: "Design > App design > Human-Machine Interaction"
updated: "2026-01-27 09:42:53"
---
# Keyboard

A keyboard is an important productivity input device. An excellent keyboard usage experience allows users to quickly and accurately enter text, navigate within the system and applications without leaving the keyboard, and access all functions, and supports accessibility experience. Generally, users can use keyboard shortcuts to directly access certain functions in one step. For details about the design principles such as the focus moving sequence and focus interaction, see Chapter "Focus Navigation".

#### Design Strategies and Principles of Shortcut Keys

#### Design Strategies

|  |  |
| --- | --- |
| **A PC as the compatible object** | **Global response of system features** |
| The traditional PC has the largest user base and follows users' existing usage habits to avoid learning costs. | Ensure that the system features globally respond to shortcut key operations. The features of tablets and PCs are streamlined to ensure that users can easily get started and learn to operate within 1+8 devices. |

#### Design Principles

|  |  |
| --- | --- |
| **The first letters of the English words in a function name are combined to form shortcut keys.** | **Avoid using system shortcuts that contain the logo key in an application.** |
| For high-efficiency office personnel, select a shortcut key combination containing letters based on the initial letter of the most common English words to facilitate understanding and memory. | To ensure the stability of system-level capability calling and ease of understanding, avoid calling the system logo key when customizing shortcut keys in an application. |
|  |  |
| **A maximum of three keys can be combined for a shortcut operation.** | **Assign shortcut keys to common functions.** |
| To reduce the complexity of finger operations, ensure that the number of keys combined for a shortcut operation is less than or equal to 3. | Shortcut keys are allocated only to common functions and commands. Shortcut keys are not recommended for functions that are seldom used. |
|  |  |
| **Allow users to press only one key at a time.** |  |
| Ensures that users who use the mouse cursor to perform operations or cannot use traditional physical input devices due to mobility impairment can lift their hands and press the combined shortcut keys. |  |

#### Focus Navigation Shortcut Keys

| Function | PC | Tablet |
| --- | --- | --- |
| **Activating the focus moving state** | Tab | Tab |
| **Moving the focus to the next item** | Tab | Tab |
| **Moving the focus to the previous item** | Shift + Tab | Shift + Tab |
| **Moving the relative focus position** | Arrow keys | Arrow keys |
| **Moving the focus to the first item in the region** | Home Fn + ← | Home Fn + ← |
| **Moving the focus to the last item in the region** | End Fn + → | End Fn + → |
| **Activating the current focus** | Space | Space |
| **Entering the focus** | Enter | Enter |
| **Cancelling the operation** | Esc | Esc |
| **Opening the context menu of the current item** | Shift + F10 | Shift + F10 |

#### Common Application Shortcut Keys

In all applications, the design of shortcut key values for common functions must be consistent with the definition in the system specifications. The application designs the shortcut key response scope based on scenarios. On the other hand, avoid redefining the functions of common shortcut keys in applications. Otherwise, users may be confused.

#### General Editing

| Function Category | Function | PC | Tablet |
| --- | --- | --- | --- |
| **Content editing** | **Copying the selected content to the clipboard** | Ctrl + C | Ctrl + C |
| **Pasting the content on the clipboard to the position of the cursor** | Ctrl + V | Ctrl + V |  |
| **Cutting the selected content to the clipboard** | Ctrl + X | Ctrl + X |  |
| **Undoing the last operation** | Ctrl + Z | Ctrl + Z |  |
| **Restoring the last operation** | Ctrl + Y, Ctrl + Shift + Z | Ctrl + Y, Ctrl + Shift + Z |  |
| **Delete** | Ctrl + D, Delete | Ctrl + D, Delete |  |
| **Delete permanently** | Shift + Delete | Shift + Delete |  |
| **Save** | Ctrl + S | Ctrl + S |  |
| **Save as** | F12, Ctrl + Shift + S | F12, Ctrl + Shift + S |  |
| **Selection** | **Selecting all items in a window** | Ctrl + A | Ctrl + A |
| **Successive selection addition and subtraction** | Shift + ↑↓←→ Shift + left mouse button | Shift + ↑↓←→ Shift + left mouse button |  |
| **Discontinuous selection addition and subtraction** | Ctrl + left mouse button | Ctrl + left mouse button |  |
| **Others** | **In-app search** | Ctrl + F | Ctrl + F |
| **Zoom in/out** | Ctrl and +, Ctrl and -, and Ctrl and scroll wheel | Ctrl and +, Ctrl and -, and Ctrl and scroll wheel |  |
| **Previous/Next** | Page Up/Page Down | Page Up/Page Down |  |
| **Play/Pause** | Space | Space |  |
| **Cancelling the current task** | Esc | Esc |  |

#### Text Editing

| Function | PC | Tablet |
| --- | --- | --- |
| **Bold** | Ctrl + B | Ctrl + B |
| **Underline** | Ctrl + U | Ctrl + U |
| **Italic** | Ctrl + I | Ctrl + I |
| **Text selection - word** | Ctrl + Shift + ← → | Ctrl + Shift + ← → |
| **Text selection - paragraph** | Shift + ↑↓← → | Shift + ↑↓← → |
| **Deleting the phrase on the left of the cursor** | Ctrl + Backspace | Ctrl + Backspace |
| **Jumping to the head of the line** | Home Fn + ← | Home Fn + ← |
| **Jumping to the end of the line** | End Fn + → | End Fn + → |
| **Previous word** | Ctrl + ← | Ctrl + ← |
| **Next word** | Ctrl + → | Ctrl + → |
| **Jumping to the head of the paragraph** | Ctrl + ↑ | Ctrl + ↑ |
| **Jumping to the end of the paragraph** | Ctrl + ↓ | Ctrl + ↓ |
| **Jumping to the beginning of the document** | Ctrl + Home Ctrl + Fn + ← | Ctrl + Home Ctrl + Fn + ← |
| **Jumping to the end of the document** | Ctrl + End Ctrl + Fn + → | Ctrl + End Ctrl + Fn + → |
| **Previous line** | ↑ | ↑ |
| **Next line** | ↓ | ↓ |

#### Custom Shortcut Keys

1. In some scenarios, users may be more accustomed to using the keyboard to access the system and application functions. For example, in productivity software, keyboard shortcuts are used to improve efficiency, and some people with disabilities prefer to use the keyboard for interaction. Therefore, ensure that the core functions of the application can be accessed through the keyboard.

2. Users can use keyboard shortcuts to access functions in menus: Keyboard shortcuts are often associated with functions in application menus. Users can use keyboard shortcuts to access these functions. For example, use shortcut keys to select all, delete, copy, and share photos in the photo list of Gallery.

3. Keyboard shortcuts for other core functions in the application are provided: Some common functions in the application do not have corresponding menu items and require corresponding shortcut keys. These functions usually correspond to direct operations on components. For example, on a chat page, the **Enter** key must be associated with the click operation of the send button. Users can directly send messages by pressing **Enter** after entering the message content in the text box.

---
title: "oh_key_code.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-key-code-h
fileName: capi-oh-key-code-h
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:24"
---
# oh_key_code.h

#### Overview

Defines key codes of the key device.

**File to include**: <multimodalinput/oh_key_code.h>

**Library**: libohinput.so

**System capability**: SystemCapability.MultimodalInput.Input.Core

**Since**: 12

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Input_KeyCode](#input_keycode) | Input_KeyCode | Key code. |

#### Enum Description

#### Input_KeyCode

```
enum Input_KeyCode
```

**Description**

Enumerates the key codes.

**Since**: 12

| Enum | Description |
| --- | --- |
| KEYCODE_UNKNOWN = -1 | Unknown key |
| KEYCODE_FN = 0 | Function (Fn) key |
| KEYCODE_HOME = 1 | Function (Home) key **Since**: 22 |
| KEYCODE_BACK = 2 | Back button **Since**: 22 |
| KEYCODE_SEARCH = 9 | Search key **Since**: 22 |
| KEYCODE_MEDIA_PLAY_PAUSE = 10 | Media: Play/Pause key **Since**: 22 Difference between this key and **KEYCODE_PLAYPAUSE**: **KEYCODE_PLAYPAUSE** is an earlier definition, while **KEYCODE_MEDIA_PLAY_PAUSE** is designed for modern media key devices. |
| KEYCODE_MEDIA_STOP = 11 | Media: Stop Key **Since**: 22 |
| KEYCODE_MEDIA_NEXT = 12 | Media: Next key **Since**: 22 |
| KEYCODE_MEDIA_PREVIOUS = 13 | Media: Previous key **Since**: 22 |
| KEYCODE_MEDIA_REWIND = 14 | Media: Rewind key **Since**: 22 |
| KEYCODE_MEDIA_FAST_FORWARD = 15 | Media: Fast Forward key **Since**: 22 |
| KEYCODE_VOLUME_UP = 16 | Volume Up key |
| KEYCODE_VOLUME_DOWN = 17 | Volume Down key |
| KEYCODE_POWER = 18 | Power key |
| KEYCODE_CAMERA = 19 | Camera key |
| KEYCODE_VOLUME_MUTE = 22 | Speaker Mute key |
| KEYCODE_MUTE = 23 | Mute key |
| KEYCODE_BRIGHTNESS_UP = 40 | Brightness Up key |
| KEYCODE_BRIGHTNESS_DOWN = 41 | Brightness Down key |
| KEYCODE_0 = 2000 | Key 0 |
| KEYCODE_1 = 2001 | Key 1 |
| KEYCODE_2 = 2002 | Key 2 |
| KEYCODE_3 = 2003 | Key 3 |
| KEYCODE_4 = 2004 | Key 4 |
| KEYCODE_5 = 2005 | Key 5 |
| KEYCODE_6 = 2006 | Key 6 |
| KEYCODE_7 = 2007 | Key 7 |
| KEYCODE_8 = 2008 | Key 8 |
| KEYCODE_9 = 2009 | Key 9 |
| KEYCODE_STAR = 2010 | Key * |
| KEYCODE_POUND = 2011 | Key # |
| KEYCODE_DPAD_UP = 2012 | Up key on D-pad |
| KEYCODE_DPAD_DOWN = 2013 | Down key on D-pad |
| KEYCODE_DPAD_LEFT = 2014 | Left key on D-pad |
| KEYCODE_DPAD_RIGHT = 2015 | Right key on D-pad |
| KEYCODE_DPAD_CENTER = 2016 | Center key on D-pad |
| KEYCODE_A = 2017 | Key A |
| KEYCODE_B = 2018 | Key B |
| KEYCODE_C = 2019 | Key C |
| KEYCODE_D = 2020 | Key D |
| KEYCODE_E = 2021 | Key E |
| KEYCODE_F = 2022 | Key F |
| KEYCODE_G = 2023 | Key G |
| KEYCODE_H = 2024 | Key H |
| KEYCODE_I = 2025 | Key I |
| KEYCODE_J = 2026 | Key J |
| KEYCODE_K = 2027 | Key K |
| KEYCODE_L = 2028 | Key L |
| KEYCODE_M = 2029 | Key M |
| KEYCODE_N = 2030 | Key N |
| KEYCODE_O = 2031 | Key O |
| KEYCODE_P = 2032 | Key P |
| KEYCODE_Q = 2033 | Key Q |
| KEYCODE_R = 2034 | Key R |
| KEYCODE_S = 2035 | Key S |
| KEYCODE_T = 2036 | Key T |
| KEYCODE_U = 2037 | Key U |
| KEYCODE_V = 2038 | Key V |
| KEYCODE_W = 2039 | Key W |
| KEYCODE_X = 2040 | Key X |
| KEYCODE_Y = 2041 | Key Y |
| KEYCODE_Z = 2042 | Key Z |
| KEYCODE_COMMA = 2043 | Key , |
| KEYCODE_PERIOD = 2044 | Key . |
| KEYCODE_ALT_LEFT = 2045 | Left Alt key |
| KEYCODE_ALT_RIGHT = 2046 | Right Alt key |
| KEYCODE_SHIFT_LEFT = 2047 | Left Shift key |
| KEYCODE_SHIFT_RIGHT = 2048 | Right Shift key |
| KEYCODE_TAB = 2049 | Tab key |
| KEYCODE_SPACE = 2050 | Space key |
| KEYCODE_SYM = 2051 | Symbol key |
| KEYCODE_EXPLORER = 2052 | Browser function key, used to launch the browser application. |
| KEYCODE_ENVELOPE = 2053 | Email function key, used to launch the email application. |
| KEYCODE_ENTER = 2054 | Enter key |
| KEYCODE_DEL = 2055 | Delete key |
| KEYCODE_GRAVE = 2056 | Key ` |
| KEYCODE_MINUS = 2057 | Key - |
| KEYCODE_EQUALS = 2058 | Key = |
| KEYCODE_LEFT_BRACKET = 2059 | Key [ |
| KEYCODE_RIGHT_BRACKET = 2060 | Key ] |
| KEYCODE_BACKSLASH = 2061 | Key \ |
| KEYCODE_SEMICOLON = 2062 | Key ; |
| KEYCODE_APOSTROPHE = 2063 | Key ''' (single quote) |
| KEYCODE_SLASH = 2064 | Key / |
| KEYCODE_AT = 2065 | Key @ |
| KEYCODE_PLUS = 2066 | Key + |
| KEYCODE_MENU = 2067 | Menu key |
| KEYCODE_PAGE_UP = 2068 | Page Up key |
| KEYCODE_PAGE_DOWN = 2069 | Page Down key |
| KEYCODE_ESCAPE = 2070 | Esc key |
| KEYCODE_FORWARD_DEL = 2071 | Forward Delete key |
| KEYCODE_CTRL_LEFT = 2072 | Left Ctrl key |
| KEYCODE_CTRL_RIGHT = 2073 | Right Ctrl key |
| KEYCODE_CAPS_LOCK = 2074 | Caps Lock key |
| KEYCODE_SCROLL_LOCK = 2075 | Scroll Lock key |
| KEYCODE_META_LEFT = 2076 | Left Meta key |
| KEYCODE_META_RIGHT = 2077 | Right Meta key |
| KEYCODE_FUNCTION = 2078 | Function key |
| KEYCODE_SYSRQ = 2079 | System Request/Print Screen key |
| KEYCODE_BREAK = 2080 | Break/Pause key |
| KEYCODE_MOVE_HOME = 2081 | Move to Home key |
| KEYCODE_MOVE_END = 2082 | Move to End key |
| KEYCODE_INSERT = 2083 | Insert key |
| KEYCODE_FORWARD = 2084 | Forward key |
| KEYCODE_MEDIA_PLAY = 2085 | Media: Play key |
| KEYCODE_MEDIA_PAUSE = 2086 | Media: Pause key |
| KEYCODE_MEDIA_CLOSE = 2087 | Media: Close key |
| KEYCODE_MEDIA_EJECT = 2088 | Media: Eject key |
| KEYCODE_MEDIA_RECORD = 2089 | Media: Record key |
| KEYCODE_F1 = 2090 | F1 key |
| KEYCODE_F2 = 2091 | F2 key |
| KEYCODE_F3 = 2092 | F3 key |
| KEYCODE_F4 = 2093 | F4 key |
| KEYCODE_F5 = 2094 | F5 key |
| KEYCODE_F6 = 2095 | F6 key |
| KEYCODE_F7 = 2096 | F7 key |
| KEYCODE_F8 = 2097 | F8 key |
| KEYCODE_F9 = 2098 | F9 key |
| KEYCODE_F10 = 2099 | F10 key |
| KEYCODE_F11 = 2100 | F11 key |
| KEYCODE_F12 = 2101 | F12 key |
| KEYCODE_NUM_LOCK = 2102 | Number Lock key |
| KEYCODE_NUMPAD_0 = 2103 | Key 0 on numeric keypad |
| KEYCODE_NUMPAD_1 = 2104 | Key 1 on numeric keypad |
| KEYCODE_NUMPAD_2 = 2105 | Key 2 on numeric keypad |
| KEYCODE_NUMPAD_3 = 2106 | Key 3 on numeric keypad |
| KEYCODE_NUMPAD_4 = 2107 | Key 4 on numeric keypad |
| KEYCODE_NUMPAD_5 = 2108 | Key 5 on numeric keypad |
| KEYCODE_NUMPAD_6 = 2109 | Key 6 on numeric keypad |
| KEYCODE_NUMPAD_7 = 2110 | Key 7 on numeric keypad |
| KEYCODE_NUMPAD_8 = 2111 | Key 8 on numeric keypad |
| KEYCODE_NUMPAD_9 = 2112 | Key 9 on numeric keypad |
| KEYCODE_NUMPAD_DIVIDE = 2113 | Key / on numeric keypad |
| KEYCODE_NUMPAD_MULTIPLY = 2114 | Key * on numeric keypad |
| KEYCODE_NUMPAD_SUBTRACT = 2115 | Key - on numeric keypad |
| KEYCODE_NUMPAD_ADD = 2116 | Key + on numeric keypad |
| KEYCODE_NUMPAD_DOT = 2117 | Key . on numeric keypad |
| KEYCODE_NUMPAD_COMMA = 2118 | Key , on numeric keypad |
| KEYCODE_NUMPAD_ENTER = 2119 | Enter key on numeric keypad |
| KEYCODE_NUMPAD_EQUALS = 2120 | Key = on numeric keypad |
| KEYCODE_NUMPAD_LEFT_PAREN = 2121 | Key ( on numeric keypad |
| KEYCODE_NUMPAD_RIGHT_PAREN = 2122 | Key ) on numeric keypad |
| KEYCODE_VIRTUAL_MULTITASK = 2210 | Multi-task key **Since**: 22 |
| KEYCODE_BUTTON_A = 2301 | Joystick key A **Since**: 22 |
| KEYCODE_BUTTON_B = 2302 | Joystick key B **Since**: 22 |
| KEYCODE_BUTTON_X = 2304 | Joystick key X **Since**: 22 |
| KEYCODE_BUTTON_Y = 2305 | Joystick key Y **Since**: 22 |
| KEYCODE_BUTTON_L1 = 2307 | Joystick key L1 **Since**: 22 |
| KEYCODE_BUTTON_R1 = 2308 | Joystick key R1 **Since**: 22 |
| KEYCODE_BUTTON_L2 = 2309 | Joystick key L2 **Since**: 22 |
| KEYCODE_BUTTON_R2 = 2310 | Joystick key R2 **Since**: 22 |
| KEYCODE_BUTTON_SELECT = 2311 | Joystick key Select **Since**: 22 |
| KEYCODE_BUTTON_START = 2312 | Joystick key Start **Since**: 22 |
| KEYCODE_BUTTON_MODE = 2313 | Joystick key Mode **Since**: 22 |
| KEYCODE_BUTTON_THUMBL = 2314 | Joystick key THUMBL **Since**: 22 |
| KEYCODE_BUTTON_THUMBR = 2315 | Joystick key THUMBR **Since**: 22 |
| KEYCODE_SLEEP = 2600 | Sleep key **Since**: 22 |
| KEYCODE_ZENKAKU_HANKAKU = 2601 | Zenkaku/Hankaku key **Since**: 22 |
| KEYCODE_102ND = 2602 | International Keyboard Extension key **Since**: 22 |
| KEYCODE_RO = 2603 | Ro key **Since**: 22 |
| KEYCODE_KATAKANA = 2604 | Katakana key **Since**: 22 |
| KEYCODE_HIRAGANA = 2605 | Hiragana key **Since**: 22 |
| KEYCODE_HENKAN = 2606 | Henkan key **Since**: 22 |
| KEYCODE_KATAKANA_HIRAGANA = 2607 | Katakana/Hiragana key **Since**: 22 |
| KEYCODE_MUHENKAN = 2608 | Muhenkan key **Since**: 22 |
| KEYCODE_LINEFEED = 2609 | Linefeed key **Since**: 22 |
| KEYCODE_MACRO = 2610 | Macro key **Since**: 22 |
| KEYCODE_NUMPAD_PLUSMINUS = 2611 | Plus/Minus key on the numeric keypad **Since**: 22 |
| KEYCODE_SCALE = 2612 | Scale key **Since**: 22 |
| KEYCODE_HANGUEL = 2613 | Hangul key. **Since:** 22 |
| KEYCODE_HANJA = 2614 | Hanja key. **Since:** 22 |
| KEYCODE_YEN = 2615 | Yen key **Since**: 22 |
| KEYCODE_STOP = 2616 | Stop key **Since**: 22 |
| KEYCODE_AGAIN = 2617 | Again key **Since**: 22 |
| KEYCODE_PROPS = 2618 | Props key **Since**: 22 |
| KEYCODE_UNDO = 2619 | Undo key. **Since:** 22 |
| KEYCODE_COPY = 2620 | Copy key **Since**: 22 |
| KEYCODE_OPEN = 2621 | Open key **Since**: 22 |
| KEYCODE_PASTE = 2622 | Paste key **Since**: 22 |
| KEYCODE_FIND = 2623 | Find key **Since**: 22 |
| KEYCODE_CUT = 2624 | Cut key **Since**: 22 |
| KEYCODE_HELP = 2625 | Help key **Since**: 22 |
| KEYCODE_CALC = 2626 | Calculator special function key, used to launch the calculator application. **Since:** 22 |
| KEYCODE_FILE = 2627 | File key **Since**: 22 |
| KEYCODE_BOOKMARKS = 2628 | Bookmarks key **Since**: 22 |
| KEYCODE_NEXT = 2629 | Page Down key **Since**: 22 |
| KEYCODE_PLAYPAUSE = 2630 | Media: Play/Pause key **Since**: 22 Difference between this key and **KEYCODE_MEDIA_PLAY_PAUSE**: **KEYCODE_PLAYPAUSE** is an earlier definition, while **KEYCODE_MEDIA_PLAY_PAUSE** is designed for modern media key devices. |
| KEYCODE_PREVIOUS = 2631 | Page Up key **Since**: 22 |
| KEYCODE_STOPCD = 2632 | Stop CD key **Since**: 22 |
| KEYCODE_CONFIG = 2634 | Configuration key **Since**: 22 |
| KEYCODE_REFRESH = 2635 | Refresh key **Since**: 22 |
| KEYCODE_EXIT = 2636 | Exit key **Since**: 22 |
| KEYCODE_EDIT = 2637 | Edit key **Since**: 22 |
| KEYCODE_SCROLLUP = 2638 | Scroll Up key **Since**: 22 |
| KEYCODE_SCROLLDOWN = 2639 | Scroll Down key **Since**: 22 |
| KEYCODE_NEW = 2640 | New key **Since**: 22 |
| KEYCODE_REDO = 2641 | Redo key **Since**: 22 |
| KEYCODE_CLOSE = 2642 | Close key **Since**: 22 |
| KEYCODE_PLAY = 2643 | Play key **Since**: 22 |
| KEYCODE_BASSBOOST = 2644 | Bass Boost key **Since**: 22 |
| KEYCODE_PRINT = 2645 | Print key **Since**: 22 |
| KEYCODE_CHAT = 2646 | Chat key **Since**: 22 |
| KEYCODE_FINANCE = 2647 | Finance key **Since**: 22 |
| KEYCODE_CANCEL = 2648 | Cancel key **Since**: 22 |
| KEYCODE_KBDILLUM_TOGGLE = 2649 | Keyboard Illumination Toggle key **Since**: 22 |
| KEYCODE_KBDILLUM_DOWN = 2650 | Keyboard Illumination Down key **Since**: 22 |
| KEYCODE_KBDILLUM_UP = 2651 | Keyboard Illumination Up key **Since**: 22 |
| KEYCODE_SEND = 2652 | Send key **Since**: 22 |
| KEYCODE_REPLY = 2653 | Reply key **Since**: 22 |
| KEYCODE_FORWARDMAIL = 2654 | Forward Mail key **Since**: 22 |
| KEYCODE_SAVE = 2655 | Save key **Since**: 22 |
| KEYCODE_DOCUMENTS = 2656 | Documents key **Since**: 22 |
| KEYCODE_VIDEO_NEXT = 2657 | Next Video key **Since**: 22 |
| KEYCODE_VIDEO_PREV = 2658 | Previous Video key **Since**: 22 |
| KEYCODE_BRIGHTNESS_CYCLE = 2659 | Brightness Cycle key **Since**: 22 |
| KEYCODE_BRIGHTNESS_ZERO = 2660 | Brightness Zero key **Since**: 22 |
| KEYCODE_DISPLAY_OFF = 2661 | Display Off Key **Since**: 22 |
| KEYCODE_BTN_MISC = 2662 | Misc Button key **Since**: 22 |
| KEYCODE_GOTO = 2663 | Goto key **Since**: 22 |
| KEYCODE_INFO = 2664 | Info key **Since**: 22 |
| KEYCODE_PROGRAM = 2665 | Program key **Since**: 22 |
| KEYCODE_PVR = 2666 | PVR key **Since**: 22 |
| KEYCODE_SUBTITLE = 2667 | Subtitle key **Since**: 22 |
| KEYCODE_FULL_SCREEN = 2668 | Full Screen key **Since**: 22 |
| KEYCODE_KEYBOARD = 2669 | Keyboard **Since**: 22 |
| KEYCODE_ASPECT_RATIO = 2670 | Aspect Ratio key **Since**: 22 |
| KEYCODE_PC = 2671 | Port Control key **Since**: 22 |
| KEYCODE_TV = 2672 | TV key **Since**: 22 |
| KEYCODE_TV2 = 2673 | TV key 2 **Since**: 22 |
| KEYCODE_VCR = 2674 | VCR key **Since**: 22 |
| KEYCODE_VCR2 = 2675 | VCR key 2 **Since**: 22 |
| KEYCODE_SAT = 2676 | SAT key **Since**: 22 |
| KEYCODE_CD = 2677 | CD key **Since**: 22 |
| KEYCODE_TAPE = 2678 | Tape key **Since**: 22 |
| KEYCODE_TUNER = 2679 | Tuner key **Since**: 22 |
| KEYCODE_PLAYER = 2680 | Player key **Since**: 22 |
| KEYCODE_DVD = 2681 | DVD key **Since**: 22 |
| KEYCODE_AUDIO = 2682 | Audio key **Since**: 22 |
| KEYCODE_VIDEO = 2683 | Video key **Since**: 22 |
| KEYCODE_MEMO = 2684 | Memo key **Since**: 22 |
| KEYCODE_CALENDAR = 2685 | Calendar key **Since**: 22 |
| KEYCODE_RED = 2686 | Red indicator key **Since:** 22 |
| KEYCODE_GREEN = 2687 | Green indicator key **Since:** 22 |
| KEYCODE_YELLOW = 2688 | Yellow indicator key **Since:** 22 |
| KEYCODE_BLUE = 2689 | Blue indicator key **Since:** 22 |
| KEYCODE_CHANNELUP = 2690 | Channel Up key **Since**: 22 |
| KEYCODE_CHANNELDOWN = 2691 | Channel Down key **Since**: 22 |
| KEYCODE_LAST = 2692 | Last key **Since**: 22 |
| KEYCODE_RESTART = 2693 | Restart key **Since**: 22 |
| KEYCODE_SLOW = 2694 | Slow key **Since**: 22 |
| KEYCODE_SHUFFLE = 2695 | Shuffle key **Since**: 22 |
| KEYCODE_VIDEOPHONE = 2696 | Videophone key **Since**: 22 |
| KEYCODE_GAMES = 2697 | Games key **Since**: 22 |
| KEYCODE_ZOOMIN = 2698 | Zoom In key **Since**: 22 |
| KEYCODE_ZOOMOUT = 2699 | Zoom Out key **Since**: 22 |
| KEYCODE_ZOOMRESET = 2700 | Zoom Reset key **Since**: 22 |
| KEYCODE_WORDPROCESSOR = 2701 | Word Processor key **Since**: 22 |
| KEYCODE_EDITOR = 2702 | Editor key **Since**: 22 |
| KEYCODE_SPREADSHEET = 2703 | Spreadsheet key **Since**: 22 |
| KEYCODE_GRAPHICSEDITOR = 2704 | Graphics Editor key **Since**: 22 |
| KEYCODE_PRESENTATION = 2705 | Presentation key **Since**: 22 |
| KEYCODE_DATABASE = 2706 | Database key **Since**: 22 |
| KEYCODE_NEWS = 2707 | News key **Since**: 22 |
| KEYCODE_VOICEMAIL = 2708 | Voicemail key **Since:** 22 |
| KEYCODE_ADDRESSBOOK = 2709 | Address book key **Since:** 22 |
| KEYCODE_MESSENGER = 2710 | Messenger key **Since**: 22 |
| KEYCODE_BRIGHTNESS_TOGGLE = 2711 | Brightness Toggle key **Since**: 22 |
| KEYCODE_SPELLCHECK = 2712 | Spell Check key **Since**: 22 |
| KEYCODE_COFFEE = 2713 | Terminal lock/screen saver key **Since:** 22 |
| KEYCODE_MEDIA_REPEAT = 2714 | Media Repeat key **Since**: 22 |
| KEYCODE_IMAGES = 2715 | Images key **Since**: 22 |
| KEYCODE_BUTTONCONFIG = 2716 | Button Configuration key **Since**: 22 |
| KEYCODE_TASKMANAGER = 2717 | Task manager key **Since:** 22 |
| KEYCODE_JOURNAL = 2718 | Log key **Since**: 22 |
| KEYCODE_CONTROLPANEL = 2719 | Control Panel key **Since**: 22 |
| KEYCODE_APPSELECT = 2720 | App Select key **Since**: 22 |
| KEYCODE_SCREENSAVER = 2721 | Screen Saver key **Since**: 22 |
| KEYCODE_ASSISTANT = 2722 | Assistant key **Since**: 22 |
| KEYCODE_KBD_LAYOUT_NEXT = 2723 | Next Keyboard Layout key **Since**: 22 |
| KEYCODE_BRIGHTNESS_MIN = 2724 | Min Brightness key **Since**: 22 |
| KEYCODE_BRIGHTNESS_MAX = 2725 | Max Brightness key **Since**: 22 |
| KEYCODE_KBDINPUTASSIST_PREV = 2726 | Keyboard Input Assist_Previous, used to view input method input history. **Since:** 22 |
| KEYCODE_KBDINPUTASSIST_NEXT = 2727 | Keyboard Input Assist_Next, used to view input method input extensions. **Since:** 22 |
| KEYCODE_KBDINPUTASSIST_PREVGROUP = 2728 | Keyboard Input Assist_Previous, used to switch to the previous input method in the input group. **Since:** 22 |
| KEYCODE_KBDINPUTASSIST_NEXTGROUP = 2729 | Keyboard Input Assist_Next, used to switch to the next input method in the input group. **Since:** 22 |
| KEYCODE_KBDINPUTASSIST_ACCEPT = 2730 | Keyboard Input-assisted Accept key **Since**: 22 |
| KEYCODE_KBDINPUTASSIST_CANCEL = 2731 | Keyboard Input-assisted Cancel key **Since**: 22 |
| KEYCODE_MOUSE_ASSISTANT = 2732 | Mouse AI Assistant key **Since**: 26.0.0 |
| KEYCODE_MOUSE_INTELLIGENCE_SELECTION = 2733 | Mouse Smart Selection key **Since**: 26.0.0 |
| KEYCODE_AOD_SINGLE_CLICK = 2740 | Phone touchscreen single-click event, used in Always-On Display state. **Since:** 26.0.0 |
| KEYCODE_FRONT = 2800 | Windshield defogger switch key **Since:** 22 |
| KEYCODE_SETUP = 2801 | Setup key **Since**: 22 |
| KEYCODE_WAKEUP = 2802 | Wakeup key **Since**: 22 |
| KEYCODE_SENDFILE = 2803 | Send File key **Since**: 22 |
| KEYCODE_DELETEFILE = 2804 | Delete File key **Since**: 22 |
| KEYCODE_XFER = 2805 | XFER key, which is used to start file transfer **Since**: 22 |
| KEYCODE_PROG1 = 2806 | Program key 1 **Since**: 22 |
| KEYCODE_PROG2 = 2807 | Program key 2 **Since**: 22 |
| KEYCODE_MSDOS = 2808 | DOS key **Since**: 22 |
| KEYCODE_SCREENLOCK = 2809 | Screen Lock key **Since**: 22 |
| KEYCODE_DIRECTION_ROTATE_DISPLAY = 2810 | Directional Rotation Display key **Since**: 22 |
| KEYCODE_CYCLEWINDOWS = 2811 | Window Cycle key **Since**: 22 |
| KEYCODE_COMPUTER = 2812 | Computer key **Since**: 22 |
| KEYCODE_EJECTCLOSECD = 2813 | Eject CD key **Since**: 22 |
| KEYCODE_ISO = 2814 | ISO key **Since**: 22 |
| KEYCODE_MOVE = 2815 | Move key **Since**: 22 |
| KEYCODE_F13 = 2816 | F13 key **Since**: 22 |
| KEYCODE_F14 = 2817 | F14 key **Since**: 22 |
| KEYCODE_F15 = 2818 | F15 key **Since**: 22 |
| KEYCODE_F16 = 2819 | F16 key **Since**: 22 |
| KEYCODE_F17 = 2820 | F17 key **Since**: 22 |
| KEYCODE_F18 = 2821 | F18 key **Since**: 22 |
| KEYCODE_F19 = 2822 | F19 key **Since**: 22 |
| KEYCODE_F20 = 2823 | F20 key **Since**: 22 |
| KEYCODE_F21 = 2824 | F21 key **Since**: 22 |
| KEYCODE_F22 = 2825 | F22 key **Since**: 22 |
| KEYCODE_F23 = 2826 | F23 key **Since**: 22 |
| KEYCODE_F24 = 2827 | F24 key **Since**: 22 |
| KEYCODE_PROG3 = 2828 | Program key 3 **Since**: 22 |
| KEYCODE_PROG4 = 2829 | Program key 4 **Since**: 22 |
| KEYCODE_DASHBOARD = 2830 | Dashboard key. **Since:** 22 |
| KEYCODE_SUSPEND = 2831 | Suspend key **Since**: 22 |
| KEYCODE_HP = 2832 | HP key **Since**: 22 |
| KEYCODE_SOUND = 2833 | Sound key **Since**: 22 |
| KEYCODE_QUESTION = 2834 | Question key **Since**: 22 |
| KEYCODE_CONNECT = 2836 | Connect key **Since**: 22 |
| KEYCODE_SPORT = 2837 | Sport key **Since**: 22 |
| KEYCODE_SHOP = 2838 | Shop key **Since**: 22 |
| KEYCODE_ALTERASE = 2839 | Alternate key **Since**: 22 |
| KEYCODE_SWITCHVIDEOMODE = 2841 | Cycle output between available videos (monitor/LCD/TV output/more) **Since:** 22 |
| KEYCODE_BATTERY = 2842 | Battery key **Since**: 22 |
| KEYCODE_BLUETOOTH = 2843 | Bluetooth key **Since**: 22 |
| KEYCODE_WLAN = 2844 | WLAN key. **Since:** 22 |
| KEYCODE_UWB = 2845 | Ultra-wideband key **Since**: 22 |
| KEYCODE_WWAN_WIMAX = 2846 | Mobile Network Control key **Since**: 22 |
| KEYCODE_RFKILL = 2847 | Key for controlling all wireless devices. **Since:** 22 |
| KEYCODE_CHANNEL = 3001 | Channel key **Since**: 22 |
| KEYCODE_BTN_0 = 3100 | Button '0'. **Since:** 22 |
| KEYCODE_BTN_1 = 3101 | Button '1'. **Since:** 22 |
| KEYCODE_BTN_2 = 3102 | Button '2'. **Since:** 22 |
| KEYCODE_BTN_3 = 3103 | Button '3'. **Since:** 22 |
| KEYCODE_BTN_4 = 3104 | Button '4'. **Since:** 22 |
| KEYCODE_BTN_5 = 3105 | Button '5'. **Since:** 22 |
| KEYCODE_BTN_6 = 3106 | Button '6'. **Since:** 22 |
| KEYCODE_BTN_7 = 3107 | Button '7'. **Since:** 22 |
| KEYCODE_BTN_8 = 3108 | Button '8'. **Since:** 22 |
| KEYCODE_BTN_9 = 3109 | Button '9'. **Since:** 22 |
| KEYCODE_DAGGER_CLICK = 3211 | Single tapping the smart watch's X-TAP sensor **Since**: 22 |
| KEYCODE_DAGGER_DOUBLE_CLICK = 3212 | Double tapping the smart watch's X-TAP sensor **Since**: 22 |
| KEYCODE_DAGGER_LONG_PRESS = 3213 | Long-pressing the smart watch's X-TAP sensor **Since**: 22 |
| KEYCODE_DIV = 3220 | Left button of the smart watch **Since**: 22 |
| KEYCODE_XKEY = 3232 | Custom Shortcut Keys **Since**: 26.0.0 |
| KEYCODE_FINGERPRINT_SLIDE_UP = 3233 | Smart control Key slide-up **Since:** 26.0.0 |
| KEYCODE_FINGERPRINT_SLIDE_DOWN = 3234 | Smart control Key slide-down **Since:** 26.0.0 |
| OH_INPUT_KEYCODE_PTZ_CLICK = 3235 | PTZ mode adjustment key. **Since:** 26.0.1 |
| OH_INPUT_KEYCODE_PTZ_FOCUS_LEFT = 3236 | PTZ focus left adjustment. **Since:** 26.0.1 |
| OH_INPUT_KEYCODE_PTZ_FOCUS_RIGHT = 3237 | PTZ focus right adjustment. **Since:** 26.0.1 |
| OH_INPUT_KEYCODE_PTZ_EXPOSURE_LEFT = 3238 | PTZ exposure left adjustment. **Since:** 26.0.1 |
| OH_INPUT_KEYCODE_PTZ_EXPOSURE_RIGHT = 3239 | PTZ exposure right adjustment. **Since:** 26.0.1 |
| OH_INPUT_KEYCODE_PTZ_SHUTTER_LEFT = 3240 | PTZ shutter speed left adjustment. **Since:** 26.0.1 |
| OH_INPUT_KEYCODE_PTZ_SHUTTER_RIGHT = 3241 | PTZ shutter speed right adjustment. **Since:** 26.0.1 |
| OH_INPUT_KEYCODE_PTZ_APERTURE_LEFT = 3242 | PTZ aperture left adjustment. **Since:** 26.0.1 |
| OH_INPUT_KEYCODE_PTZ_APERTURE_RIGHT = 3243 | PTZ aperture right adjustment. **Since:** 26.0.1 |

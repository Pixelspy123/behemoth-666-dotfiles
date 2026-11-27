return {
    -- Applications
    kbTerminal = "SUPER + T",
    kbBrowser = "SUPER + W",
    kbLauncher = "SUPER + SPACE",
    kbEditor = "SUPER + Return",
    kbFileExplorer = "SUPER + E",

    -- Window state
    kbWindowBorderedFullscreen = "SUPER + D",
    kbWindowFullscreen = "SUPER + F",
    kbToggleWindowFloating = "SUPER + SHIFT + Space",
    kbCloseWindow = "SUPER + Q",

    -- Workspace navigation
    kbNextWs = { "SUPER + mouse_down", "SUPER + Page_Down" },
    kbPrevWs = { "SUPER + mouse_up", "SUPER + Page_Up" },

    -- Adjacent workspace movement
    kbMoveWinToWsNext = {
        "SUPER + ALT + mouse_down",
        "SUPER + ALT + Page_Down",
        "SUPER + ALT + SHIFT + Right",
    },
    kbMoveWinToWsPrev = {
        "SUPER + ALT + mouse_up",
        "SUPER + ALT + Page_Up",
        "SUPER + ALT + SHIFT + Left",
    },

    -- Resize using the old modifier
    kbWindowDecreaseWidth = { "SUPER + Minus", "SUPER + CTRL + Left" },
    kbWindowIncreaseWidth = { "SUPER + Equal", "SUPER + CTRL + Right" },
    kbWindowDecreaseHeight = { "SUPER + SHIFT + Minus", "SUPER + CTRL + Up" },
    kbWindowIncreaseHeight = { "SUPER + SHIFT + Equal", "SUPER + CTRL + Down" },

    -- Special workspace
    kbSpecialWs = "SUPER + S",
    kbMoveWinToWsSpecial = "SUPER + ALT + SHIFT + Z",
    kbMoveWinFromWsSpecial = "CTRL + SUPER + SHIFT + Down",

    -- Utilities
    kbPinWindow = "SUPER + ALT + P",
    kbColorPicker = "SUPER + P",
    kbCommunicationWs = "SUPER + ALT + D",
    kbSession = "SUPER + ALT + C",
    kbShowPanels = "SUPER + SHIFT + W",
}

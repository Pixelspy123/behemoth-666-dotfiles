-- Restored from the old Hyprland configuration

-- Move the active window within the current layout
hl.bind("SUPER + ALT + Left",  hl.dsp.window.move({ direction = "l" }))
hl.bind("SUPER + ALT + Right", hl.dsp.window.move({ direction = "r" }))
hl.bind("SUPER + ALT + Up",    hl.dsp.window.move({ direction = "u" }))
hl.bind("SUPER + ALT + Down",  hl.dsp.window.move({ direction = "d" }))

-- Kill the active window
hl.bind("SUPER + Escape", hl.dsp.exec_cmd("hyprctl kill"))

-- Toggle split layout (restored shortcut)
hl.bind("SUPER + J", hl.dsp.layout("togglesplit"))

-- Toggle the focused window between the special and normal workspace


-- Toggle focused window between special and normal workspace

hl.bind("SUPER + CTRL + X", function()
    local win = hl.get_active_window()
    if not win or not win.workspace then return end

    local workspace = win.workspace.name or ""

    if workspace:match("^special:") then
        hl.dispatch(hl.dsp.window.move({ window = win, workspace = "e+0" }))
    else
        hl.dispatch(hl.dsp.window.move({ window = win, workspace = "special:special" }))
    end
end)

-- Persistent 100 Hz monitor override
hl.monitor({
    output = "HDMI-A-6",
    mode = "1920x1080@100",
    position = "0x0",
    scale = 1,
})

-- Material Bibata cursor fallback
hl.env("HYPRCURSOR_THEME", "Bibata-Material-Grey")
hl.env("HYPRCURSOR_SIZE", "24")

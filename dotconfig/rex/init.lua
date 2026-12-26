-- Pane focus and splits follow the old native Ghostty WASD layout.
rex.bind("cmd+w", "pane.focus.up")
rex.bind("cmd+a", "pane.focus.left")
rex.bind("cmd+s", "pane.focus.down")
rex.bind("cmd+d", "pane.focus.right")

rex.bind("cmd+shift+w", "pane.split.up")
rex.bind("cmd+shift+a", "pane.split.left")
rex.bind("cmd+shift+s", "pane.split.down")
rex.bind("cmd+shift+d", "pane.split.right")

-- Arrow shortcuts: Option focuses, Option+Shift moves, Control resizes.
rex.bind("cmd+alt+up", "pane.focus.up")
rex.bind("cmd+alt+left", "pane.focus.left")
rex.bind("cmd+alt+down", "pane.focus.down")
rex.bind("cmd+alt+right", "pane.focus.right")

rex.bind("cmd+alt+shift+up", "pane.move.up")
rex.bind("cmd+alt+shift+left", "pane.move.left")
rex.bind("cmd+alt+shift+down", "pane.move.down")
rex.bind("cmd+alt+shift+right", "pane.move.right")

rex.bind("cmd+ctrl+up", "pane.resize", { direction = "up" })
rex.bind("cmd+ctrl+left", "pane.resize", { direction = "left" })
rex.bind("cmd+ctrl+down", "pane.resize", { direction = "down" })
rex.bind("cmd+ctrl+right", "pane.resize", { direction = "right" })

rex.bind("cmd+q", "pane.close")
rex.bind("cmd+e", "pane.zoom")
rex.bind("alt+e", "pane.balance")
rex.bind("cmd+ctrl+=", "pane.balance")
rex.bind("cmd+[", "pane.focus_previous")
rex.bind("cmd+]", "pane.focus_next")

rex.bind("cmd+r", "client.tab.rename")
rex.bind("cmd+alt+w", "client.tab.close")
rex.bind("alt+w", "client.scroll.pages", { count = -0.5 })
rex.bind("alt+s", "client.scroll.pages", { count = 0.5 })

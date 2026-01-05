class WmCtrl:
    """No-op stub for window control on Wayland.

    Wayland doesn't have a standardized window management protocol like X11's
    EWMH, so these functions are best-effort no-ops.
    """

    def get_foreground_window(self):
        return None

    def set_foreground_window(self, w):
        pass

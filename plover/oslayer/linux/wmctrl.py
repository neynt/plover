from .display_server import DISPLAY_SERVER

if DISPLAY_SERVER == "x11":
    from .wmctrl_x11 import WmCtrl
else:
    from .wmctrl_stub import WmCtrl

_wmctrl = WmCtrl()

GetForegroundWindow = _wmctrl.get_foreground_window
SetForegroundWindow = _wmctrl.set_foreground_window

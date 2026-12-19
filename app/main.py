# main.py - runs automatically at power-on.
#

import machine
import hw

def _autostart_allowed():
    if hw.skip_autostart_requested():
        print("main.py: app was stopped last time - staying at REPL.")
        print("         machine.reset() or power-cycle to start it again.")
        return False
    print("no autostart_allowed")
    return True

if _autostart_allowed():
    import app_main
    app_main.run()

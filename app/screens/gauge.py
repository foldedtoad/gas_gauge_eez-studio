# screens/watch.py - FoldedToad railroad pocket watch
#
# EEZ screen "Watch", widgets in this order (back to front):
#   img_gauge_dial    gauge_dial.png    X 0,   Y 0
#   img_gauge_needle  gauge_needle.png  X 114, Y 140   pivot 6, 28

import time
import machine
import asyncio
import eezui
from ui import Screen

BEATS_PER_SECOND = 1

PIVOTS = {
    "img_gauge_needle": (9, 102),
}

POLL_MS = 40
DOUBLE_CLICK_MS = 350     # only active while setting, so entering set mode is instant


class GaugeScreen(Screen):
    screen_id = eezui.SCREEN_MAIN

    def __init__(self, app):
        super().__init__(app)
        self._angle = {}
        self._last_s = None
        self._s_tick = 0
        self._pivots_set = False
        self.setting = False
        self.set_gauge_needle = 0

    # ---- hands ----
    def _rotate(self, name, level):
        print("_rotate")
        eezui.set_rotation(name, level)

    def _show(self, level=1000):
        #print("_show")
        self._rotate("img_gauge_needle", level)

    def update(self):
        #print("update")
        self._show()

    # ---- lifecycle ----
    def enter(self):
        print("enter")
        if not self._pivots_set:
            for name, (x, y) in PIVOTS.items():
                eezui.set_pivot(name, x, y)
            self._pivots_set = True
        self.update()

    async def run(self):
        print("gauge.run")
        # Poll quickly so the beat lines up with the RTC's second boundary and
        # the crown feels immediate; hands redraw only when their angle changes.
        while True:
            self.update()
            await asyncio.sleep_ms(POLL_MS)

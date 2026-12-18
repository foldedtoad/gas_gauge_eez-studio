# screens/watch.py - FoldedToad railroad pocket watch
#
# EEZ screen "Watch", widgets in this order (back to front):
#   img_gauge_dial    gauge_dial.png    X 0,   Y 0
#   img_gauge_needle  gauge_needle.png  X 114, Y 140   pivot 12, 96

import time
import machine
import asyncio
import eezui
from ui import Screen


POLL_MS = 40

_PIVOT_X = 12
_PIVOT_Y = 96

PIVOTS = {
    "img_gauge_needle": (_PIVOT_X, _PIVOT_Y),
}

class GaugeScreen(Screen):
    screen_id = eezui.SCREEN_MAIN

    def __init__(self, app):
        super().__init__(app)
        self._pivots_set = False

    # ---- needle ----
    def _rotate(self, name, level):
        #print("_rotate", level)
        eezui.set_rotation(name, int(level))

    def update(self, level):
        self._rotate("img_gauge_needle", level)

    # ---- lifecycle ----
    def enter(self):
        if not self._pivots_set:
            for name, (x, y) in PIVOTS.items():
                #print("pivot: ", name, x, y)
                eezui.set_pivot(name, x, y)
            self._pivots_set = True
        self.update(0)

    async def run(self):
        print("gauge.run")
        while True:
            for i in range(-900, 900, 10):
                self.update(i)
                await asyncio.sleep_ms(POLL_MS)
            for i in range(900, -900, -10):
                self.update(i)
                await asyncio.sleep_ms(POLL_MS)         



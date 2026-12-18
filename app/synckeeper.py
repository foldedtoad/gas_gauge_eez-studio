# synckeeper.py 
#

import machine
import asyncio

RESYNC_S = 3600


class Synckeeper:
    def __init__(self):

"""
    # ---- helpers ----
    def _aligned_copy_blocking(self):

    async def _aligned_copy(self):

    # ---- API ----
    def sync_at_boot(self):

    def save(self, dt):
"""


    async def resync_forever(self):
        while True:
            await asyncio.sleep(RESYNC_S)
            if self.busy():
                continue
            print("RESYNC")

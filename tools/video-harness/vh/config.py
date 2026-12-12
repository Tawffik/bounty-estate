"""Shared layout constants and small helpers for the video harness.

One canvas: 1920x1080 @ 25fps, h264/yuv420p.

  +--------------------------------------------------------------+
  | title strip                                                  |  0..64
  |  +--------------------------+   +-----------------------+    |
  |  |  main pane (browser)     |   |  secondary pane       |    |  84..784
  |  |  1244x700 @ x=24         |   |  (proxy/terminal)     |    |
  |  +--------------------------+   |  604x700 @ x=1292     |    |
  |                                 +-----------------------+    |
  |  caption band (burned in)                                    |  896..1080
  |     caption line 1                                           |
  |     caption line 2                    segment 2/5   t=00:04 |
  +--------------------------------------------------------------+
"""
import socket
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---- canvas ----------------------------------------------------------------
W, H = 1920, 1080
FPS = 25

MARGIN = 24
TITLE_H = 64
PANE_Y = 84
PANE_H = 760
MAIN_X, MAIN_W = 24, 1352          # 16:9
TERM_X, TERM_W = 1400, 496          # 24 + 1352 + 24 + 496 + 24 = 1920

# ---- caption band ----------------------------------------------------------
BAND_Y, BAND_H = 896, 184
CAP_PAD_X = 64                      # keep ink at least this far from the frame edge
CAP_FONT_SIZE = 44                  # px, DejaVu Sans Bold
CAP_FONT_MIN = 38                   # shrink once before giving up
CAP_LINE_H = 56
CAP_Y0 = 912
CAP_MAX_LINES = 2
TS_Y = 1022                         # bottom row: segment label + timestamp
TS_FONT_SIZE = 24
TS_PAD_X = 40

# ---- fonts -----------------------------------------------------------------
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

# ---- colours (ffmpeg hex) --------------------------------------------------
C_CANVAS = "0x0b0e13"
C_TITLE = "0x121821"
C_BAND = "0x05070a"
C_PANE_BORDER = "0x3b4657"
C_TEXT = "0xf2f5f8"
C_MUTED = "0x8b98a8"

# ---- fonts for PIL ---------------------------------------------------------
TERM_W_PX, TERM_H_PX = TERM_W, PANE_H


def free_port() -> int:
    """Ask the OS for an unused localhost port."""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port

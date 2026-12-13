# Copyright (C) 2024-2026 ZhongWen XingYi Braille Core Team

from logHandler import log
import config

def onUninstall():
    if config.conf["braille"]["translationTable"] in ("zzh-tw---ncb_che.ctb", "zzh-tw---char.ctb", "zzh-tw-novois.ctb"):
        log.info("Reset the braille output translation table to zh-tw.ctb.")
        config.conf["braille"]["translationTable"] = "zh-tw.ctb"
        config.conf.save()
    elif config.conf["braille"]["translationTable"] in ("zzh-hk---ncb_che.ctb", "zzh-hk---char.ctb", "zzh-hk-novois.ctb"):
        log.info("Reset the braille output translation table to zh-hk.ctb.")
        config.conf["braille"]["translationTable"] = "zh-hk.ctb"
        config.conf.save()

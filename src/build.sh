#!/bin/sh
# Baut alle Seiten neu. Danach committen und pushen.
cd "$(dirname "$0")" && python3 overview.py && python3 bangkok.py && python3 huahin.py && python3 khaosok.py && python3 krabi.py && python3 lanta.py && python3 res.py && python3 version.py

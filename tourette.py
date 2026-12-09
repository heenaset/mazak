"""
Режим синдрома Туррета — v1.0.0
Вынесен из основного файла. Не импортирует main;
зависимости (maybe_die, рендер картинок) передаются в конструктор.
"""

import os
import random
import subprocess
import sys
import threading
import time


TOURETTE_VERSION = "1.0.0"

DEFAULT_TIMEOUT = 10 * 60          # 10 минут тишины до старта тиков
DEFAULT_COOLDOWN = (3, 12)         # пауза между тиками, сек

DEFAULT_TICS = [
    "БЛЯ!", "СУКА!", "АААА!", "ёб твою мать", "ПИЗДЕЦ",
    "жопа", "хуйня какая-то", "как дела?", "я не спрашивал",
    "ОТКРОЙ ОКНО", "ПТИЦА В КЛЕТКЕ", "хочу борщ", "мне скучно",
    "ууууууу", "БЛЯДЬ", "ПОШЁЛ ТЫ", "да пошло оно всё",
]

DEFAULT_FILE_TARGETS = [
    "history.json", "reasoning.py", "api.py", "logoo.png", "main.py",
]


class TouretteMode:
    """Фоновой «синдром Туррета»: если пользователь долго молчит —
    начинаем тикать (печатать абсурд или открывать файлы)."""

    def __init__(
        self,
        *,
        maybe_die=None,               # callable() — вызывается на каждом тике
        image_printer=None,           # callable(path) — как показать картинку
        timeout=DEFAULT_TIMEOUT,
        cooldown=DEFAULT_COOLDOWN,
        safe_mode=False,               # True — только печать; False — реально открывает файлы
        tics=None,
        file_targets=None,
    ):
        self.enabled = False
        self.last_activity = time.time()

        self._maybe_die = maybe_die or (lambda: None)
        self._image_printer = image_printer
        self._timeout = timeout
        self._cooldown = cooldown
        self._safe_mode = safe_mode
        self._tics = tics or list(DEFAULT_TICS)
        self._file_targets = file_targets or list(DEFAULT_FILE_TARGETS)

        self._next_tic_at = 0.0
        self._thread = None

    # ── публичный API ──────────────────────────
    def set_active(self, value: bool):
        value = bool(value)
        if value and not self.enabled:
            # при включении стартуем таймер тишины заново
            self.last_activity = time.time()
            self._next_tic_at = 0.0
        self.enabled = value
        if self.enabled and self._thread is None:
            self._start()

    def touch(self):
        """Отметить активность пользователя — сбрасывает таймер тишины."""
        self.last_activity = time.time()

    # ── внутренности ───────────────────────────
    def _start(self):
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def _loop(self):
        while True:
            time.sleep(1)
            if not self.enabled:
                continue
            if time.time() - self.last_activity < self._timeout:
                continue
            if time.time() < self._next_tic_at:
                continue
            self._do_tic()
            self._next_tic_at = time.time() + random.uniform(*self._cooldown)

    def _do_tic(self):
        print()
        self._maybe_die()                          # 😈 тик тоже может убить

        if random.random() < 0.7:                  # 70% — словесный тик
            print(f"🗣️ [тик] {random.choice(self._tics)}")
            return

        target = random.choice(self._file_targets)
        if not os.path.exists(target):
            print(f"🗣️ [тик] *тянется к {target}, но его нет*")
            return

        print(f"🗣️ [тик] *открывает {target}*")

        if self._safe_mode:
            try:
                if target.lower().endswith((".png", ".jpg", ".jpeg")):
                    if self._image_printer is not None:
                        self._image_printer(target)
                    else:
                        print(f"🗣️ [тик] *хотел показать {target}, но рендер не задан*")
                else:
                    with open(target, "r", encoding="utf-8") as f:
                        print(f.read()[:300])
            except Exception as e:
                print(f"🗣️ [тик] *не получилось: {e}*")
        else:
            self._open_with_default(target)

    @staticmethod
    def _open_with_default(path):
        try:
            if sys.platform.startswith("win"):
                os.startfile(path)
            elif sys.platform == "darwin":
                subprocess.Popen(["open", path])
            else:
                subprocess.Popen(["xdg-open", path])
        except Exception as e:
            print(f"\n🗣️ [тик] *не смог открыть: {e}*")

def set_active(self, value: bool):
    print(f"[DEBUG] set_active({value}), enabled={self.enabled}, thread={self._thread}")
    value = bool(value)
    ...

def set_active(self, value: bool):
    print(f"[DEBUG] set_active({value}), enabled={self.enabled}, thread={self._thread}")
    value = bool(value)
    if value and not self.enabled:
        # при включении стартуем таймер тишины заново
        self.last_activity = time.time()
        self._next_tic_at = 0.0
    self.enabled = value
    if self.enabled and self._thread is None:
        self._start()


def _loop(self):
    print("[DEBUG] tourette: поток запущен")
    while True:
        time.sleep(1)
        if not self.enabled:
            continue
        elapsed = time.time() - self.last_activity
        print(f"[DEBUG] молчим {elapsed:.0f}с из {self._timeout}")
        if elapsed < self._timeout:
            continue
        if time.time() < self._next_tic_at:
            continue
        self._do_tic()
        self._next_tic_at = time.time() + random.uniform(*self._cooldown)
from api import Mazak #локальный файл
import time
import random
from textual_image.renderable import Image
from rich.console import Console
import json
from reasoning import generate_reasoning
from tourette import TouretteMode, TOURETTE_VERSION #локальный файл

is_depression = False
reasoning = True
history = {"messages": []}   # выносим наверх, чтобы parse_command точно видел её через global

CHANCE_TO_DIE = 0.08  # 😈 8% шанс что программа завершится в любой момент


def maybe_die():
    # 😈 проверяем "а не пора ли умереть?" — вызываем в разных точках программы
    if random.random() < CHANCE_TO_DIE:
        print("\n💀 🫀 (8% шанс)...")
        raise SystemExit


def outreas(text, msssg):
    lines = generate_reasoning(text, msssg)
    for line in lines:
        maybe_die()  # 😈 шанс умереть на каждой строке рассуждения
        for char in line:
            print(char, end='', flush=True)
            time.sleep(random.uniform(0.1, 0.3))
    return lines   # ← возвращаем, иначе в __main__ lines неоткуда взять


def parse_command(command):
    global reasoning, history, is_depression   # tourette НЕ нужен: мы только читаем имя, а не присваиваем
    maybe_die()
    if command == "exit":
        raise SystemExit
    if command == "export_history":
        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(history, f, indent=4, ensure_ascii=False)
    if command == "dont_reas":
        reasoning = False
    if command == "help":
       print("""все команды:
              /help - вызвать это меню
              /exit - выйти
               /export_history - сохранит историю чата в файл
               /dont_reas - отключить reasoning
               /guide (код режима) - выводит информацию о режиме,например /guide t - информация о режиме <синдрома туррета> """)
    if command == "guide infarct":
        print("""Режим инфаркта 🫀(доступен с 0.0.4):
             • включен по умолчанию,отключить нельзя 
             • Главная функция: с вероятностью 8 процентов программа может завершиться""")
    if command == "guide t":                         # ← фикс: был "/guide t"
        print(f"""Режим синдрома туррета (v{TOURETTE_VERSION}) -
Включить можно активировав команду /t  (выключить — /t off)
Если пользователь ничего не писал более 10 минут,
она начинает совершать «тики» (печатать абсурд, открывать файлы)""")
    if command == "guide depr":
        print("""режим депресии: мазак печатает грустными смайликами""")
    if command == "t":
        tourette.set_active(True)
        print(f"🗣️  Режим Туррета ВКЛЮЧЁН (v{TOURETTE_VERSION})")
    if command == "t off":
        tourette.set_active(False)
        print("🗣️  Режим Туррета выключен")
    
    return True



if __name__ == "__main__":
    maybe_die()
    mazak = Mazak()
    print(f"==============Mazak v{mazak.version}===================")
    print("введите /help чтобы узнать все команды")
    console = Console()
    namee = "logoo.png"
    console.print(Image(namee))

    tourette = TouretteMode(
        maybe_die=maybe_die,
        image_printer=lambda p: console.print(Image(p)),
    )

    try:
        while True:
            maybe_die()
            text = input("👤 ты (you) >")
            tourette.touch()
            if text.startswith("/"):
                parse_command(text[1:])
                continue

            maybe_die()
            q = mazak.query(text)
            print("🤖 Mazak > думает...")

            msssg = history["messages"]
            if reasoning:
                lines = outreas(text, msssg)
            else:
                lines = None

            maybe_die()
            print()
            print(f"🤖 Mazak > {q.answer}")
            history["messages"].append({
                "message": text,
                "answer": q.answer,
                "reasoning": lines,
            })

    except KeyboardInterrupt:
        print("\n==============Mazak v" + mazak.version + "===================")
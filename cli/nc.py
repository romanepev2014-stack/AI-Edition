
import os
import sys
import time

VERSION = "0.1.0"

def clear():
    os.system("clear")

def banner():
    print("\033[38;5;45m")
    print("╔══════════════════════════════════════╗")
    print("║            NEUROCORE                 ║")
    print("║       Local Intelligence System      ║")
    print("╚══════════════════════════════════════╝")
    print("\033[0m")
    print(f" NEUROCORE CLI v{VERSION}")
    print(" Напиши /help для списка команд.\n")

def main():
    clear()
    banner()

    while True:
        try:
            question = input("\033[38;5;45m NEUROCORE > \033[0m").strip()

            if not question:
                continue

            if question == "/exit":
                print("NEUROCORE: До встречи!")
                break

            elif question == "/help":
                print("""
Команды:
  /help     Помощь
  /clear    Очистить экран
  /version  Версия
  /exit     Выход
""")

            elif question == "/clear":
                clear()
                banner()

            elif question == "/version":
                print(f"NEUROCORE CLI {VERSION}")

            else:
                print("NEUROCORE: Ядро пока не подключено.")
                print("Запрос принят:", question)

        except KeyboardInterrupt:
            print("\nИспользуй /exit для выхода.")

if __name__ == "__main__":
    main()

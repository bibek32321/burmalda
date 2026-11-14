import colorama
from colorama import Fore, Back, Style
import inspect

colorama.init(autoreset=True)

print("бібіотека колорами")

print("\nголовні елементіки:")

for name in ["Fore", "Back", "Style", "init", "deinit", "reinit"]:
    item = getattr(colorama, name)
    print(name, "-", type(item).__name__)

print("\nприклади:")

print(Fore.RED + "черв. текст")
print(Fore.GREEN + "зел. текст")
print(Back.BLUE + "сіній фон")
print(Style.BRIGHT + "яскравий текст")

print("\nфункції колорами :")

for name, obj in inspect.getmembers(colorama, inspect.isfunction):
    print(name)
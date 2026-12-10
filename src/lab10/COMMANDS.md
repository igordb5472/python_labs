# ЛР10 — команды для запуска и скриншотов

Все команды выполняются из корня репозитория (`python_labs`). Если виртуальное окружение не активировано, вместо `python` используйте `.venv\Scripts\python.exe`.

## 1. Стек и очередь → `images/lab10/structures.png`

```cmd
python -m src.lab10.structures
```

Скриншот всего вывода команды сохранить как `images/lab10/structures.png`.

## 2. Связный список → `images/lab10/linked_list.png`

```cmd
python -m src.lab10.linked_list
```

Скриншот всего вывода команды сохранить как `images/lab10/linked_list.png`.

## 3. `ll_repr` до и после `ll_reverse` → `images/lab10/reverse.png`

Отдельная команда не нужна: в выводе команды из п. 2 уже есть строки

```text
До reverse:    [0] -> [1] -> [99] -> [2] -> [3] -> [4] -> None
После reverse: [4] -> [3] -> [2] -> [99] -> [1] -> [0] -> None
```

Нужно сделать скриншот этого фрагмента (можно повторно запустить команду из п. 2 и снять только эти две строки) и сохранить как `images/lab10/reverse.png`.

## 4. Бенчмарк → `images/lab10/bench.png`

```cmd
python -m src.lab10.bench
```

Скриншот таблицы сохранить как `images/lab10/bench.png`. Команда также перезаписывает `data/lab10/bench.csv`.

## Куда складывать скриншоты

```text
images/lab10/
├─ structures.png    # п. 1
├─ linked_list.png   # п. 2
├─ reverse.png       # п. 3
└─ bench.png         # п. 4
```

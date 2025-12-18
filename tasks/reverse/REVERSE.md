# Категория Reverse :gear:

**Reverse** – задачи на изучение работы программ без исходного кода (*реверс-инжиниринг*).

| Задание :page_facing_up: | Флаг :triangular_flag_on_post: | Автор :santa: |
|:------------------------:|:------------------------------:|:-------------:|
| [Следы интерпретатора](#header) | RTK{st4rt_r3v3rs3_t4sk} | task_solver_228
| [Декомпиляция: уровень новичок](#header1) | RTK{pyth0n_d3c0mp1l3_t4sk} | task_solver_228
| [Секретный чат в бинарнике](#header2) | RTK{s1mpl3_4ss3mbly_t4sk!} | task_solver_228
| [Декомпиляция с доработкой](#header3) | RTK{r3v3rs3_s0f7w4r3_t4sk!!!} | task_solver_228

### [Back :house:](../../README.md)
<br>

## Следы интерпретатора <a id="header"></a>
### Описание :pencil:
>Файл выглядит как обычный .exe, но что‑то подсказывает: внутри живёт Python. Попробуй извлечь артефакты, которые оставляют инструменты сборки. Если найдёшь «распаковщик» для таких файлов — путь к флагу станет очевиден.

### Решение :bulb:
:floppy_disk: [task0.exe](bin/task0.exe)

Дан бинарный файл, который просит ввести пароль. Для того чтобы решить эту задачу, нужно “распаковать” этот бинарный файл при помощи скрипта [pyinstxtractor](https://github.com/extremecoders-re/pyinstxtractor).

![Task Image](../../images/reverse/task.jpg)

![Task-1 Image](../../images/reverse/task-1.jpg)

Появится папка, в которой лежит файл с расширением .pyc (это байт-код самой программы). Далее при помощи hex редактора или обычного блокнота можно просмотреть его содержимое.

![Task-2 Image](../../images/reverse/task-2.jpg)
Пароль :key:: Sup3rP@ssw0rd

![Task-3 Image](../../images/reverse/task-3.jpg)
Флаг :triangular_flag_on_post:: RTK{st4rt_r3v3rs3_t4sk}


## Декомпиляция: уровень новичок <a id="header1"></a>
### Описание :pencil:
>Этот .exe — не чёрный ящик. Твоя задача — вернуть код к читаемому виду. Вспомни, какие инструменты превращают байт‑код обратно в Python‑скрипт. Если правильно применишь декомпилятор, флаг сам себя покажет.

### Решение :bulb:
:floppy_disk: [task1.pyc](bin/task1.pyc)

Дан обычный pyc-файл. В этом файле хранится байт-код, чтобы получить исходный код можно воспользоваться pycdas или pycdc (pycdc – декомпилятор, pycdas – дизассемблер).

![Task1 Image](../../images/reverse/task1.jpg)

![Task1-1 Image](../../images/reverse/task1-1.jpg)

Так же можно сделать это при помощи python.
![Task1-2 Image](../../images/reverse/task1-2.jpg)

Флаг :triangular_flag_on_post:: RTK{pyth0n_d3c0mp1l3_t4sk}


## Секретный чат в бинарнике <a id="header2"></a>
### Описание :pencil:
>Этот .exe говорит только «Hello, World!» — но, кажется, у него есть что добавить. Воспользуйтесь инструментами для просмотра «сырых» строк в бинарниках. Если найдёте что‑то похожее на флаг — вы на правильном пути.

### Решение :bulb:
:floppy_disk: [task2.exe](bin/task2.exe)

В этой задаче программа просто выводит “Hello, World!”. Чтобы получить флаг можно воспользоваться hexedit или командой strings в Linux.

![Task2 Image](../../images/reverse/task2.jpg)

![Task2-1 Image](../../images/reverse/task2-1.jpg)

Флаг :triangular_flag_on_post:: RTK{s1mpl3_4ss3mbly_t4sk!}


## Декомпиляция с доработкой <a id="header3"></a>
### Описание :pencil:
>Перед вами — бинарник, похожий на предыдущие задачи, но с изюминкой: простого декомпилятора тут мало.

### Решение :bulb:
:floppy_disk: [task3.exe](bin/task3.exe)

Данная задача аналогична задаче ["Следы интерпретатора"](#header) и [Декомпиляция: уровень новичок](#header1), но только нужно использовать pycdas. Так же для решения таски нужно будет написать python скрипт.

![Task3 Image](../../images/reverse/task3.jpg)

![Task3-1 Image](../../images/reverse/task3-1.jpg)

![Task3-2 Image](../../images/reverse/task3-2.jpg)

![Task3-3 Image](../../images/reverse/task3-3.jpg)

Cкрипт для решения задачи:

```python
"""Код для дешифровки массива чисел."""

numbers = (
    121856, 115712, 112640, 129024,
    121856, 55296, 117760, 55296,
    121856, 120832, 55296, 92160,
    120832, 54272, 101376, 51200,
    116736, 50176, 121856, 55296,
    92160, 115712, 50176, 120832,
    112640, 36864, 36864, 36864, 122880,
)

flag = ""

for number in numbers:
    flag += chr((number//1024) ^ 5)

print(f"Your flag: {flag}")

```

Флаг :triangular_flag_on_post:: RTK{r3v3rs3_s0f7w4r3_t4sk!!!}
# Категория Crypto :closed_lock_with_key:

**Crypto** – криптография (наука о методах защиты информации через шифрование, делающая данные нечитаемыми для посторонних без специального ключа, обеспечивая их конфиденциальность).

| Задание :page_facing_up: | Флаг :triangular_flag_on_post: | Автор :santa: |
|:------------------------:|:------------------------------:|:-------------:|
| [This BASE](#header) | RTK{b4s364_c4n_h1d3_4nyth1ng} | sardelkabat
| [00110000 00110001](#header1) | RTK{b1n4ry_m4g1c} | sardelkabat
| [Морзянка](#header2) | RTK{JUST_4_D0T_4ND_4_D4SH} | sardelkabat
| [HEXed Reality](#header3) | RTK{h3x_1s_c00l} | sardelkabat
| [Салат Цезарь](#header4) | RTK{s4l4d_0f_l3tt3rs} | sardelkabat
| [La cifra del. Sig. Giovan Battista Bellasо](#header5) | RTK{s1mpl3_v1g3n3r3} | sardelkabat
| [Rivest-Shamir-Adleman](#header6) | RTK{c0mpl3x_4lg0r1thm} | sardelkabat
| [JF](#header7) | RTK{hello_russki} | sardelkabat
| [Python Lite](#header8) | RTK{baby_Crypto_0N_pYtxon} | sardelkabat
| [Немецкий шифр](#header9) | RTK{MINIATURE_TYPEWRITER} | sardelkabat
| [History](#header10) | RTK{make_ur_way} | sardelkabat
| [Rick Roll My Mind](#header11) | RTK{n3v3r_G0nn4_g1vE_u_uP_lccc1v} | sardelkabat

### [Back :house:](../../README.md)
<br>

> [!NOTE]
> Для решения некоторых заданий можно воспользоваться [Cyberchef](https://gchq.github.io/CyberChef).

<br>

## This BASE <a id="header"></a>
### Описание :pencil:
### Решение :bulb:
`UlRLe2I0czM2NF9jNG5faDFkM180bnl0aDFuZ30=`

Данное сообщение зашифровано в base64.

Флаг :triangular_flag_on_post:: RTK{b4s364_c4n_h1d3_4nyth1ng}


## 00110000 00110001 <a id="header1"></a>
### Описание :pencil:
### Решение :bulb:
`01010010 01010100 01001011 01111011 01100010 00110001 01101110 00110100 01110010 01111001 01011111 01101101 00110100 01100111 00110001 01100011 01111101`

Чтобы решить задачу нужно расшировать сообщение из двоичного кода в текст.

Флаг :triangular_flag_on_post:: RTK{b1n4ry_m4g1c}


## Морзянка <a id="header2"></a>
### Описание :pencil:
### Решение :bulb:
`.-. - -.- .--- ..- ... - ..--.- ....- ..--.- -.. ----- - ..--.- ....- -. -.. ..--.- ....- ..--.- -.. ....- ... ....`

Данное сообщение зашифровано азбукой морзе.

Флаг :triangular_flag_on_post:: RTK{JUST_4_D0T_4ND_4_D4SH}


## HEXed Reality <a id="header3"></a>
### Описание :pencil:
### Решение :bulb:
`52 54 4b 7b 68 33 78 5f 31 73 5f 63 30 30 6c 7d`

Данное сообщение представлено в виде hex-строки (шестнадцатеричная строка).

Флаг :triangular_flag_on_post:: RTK{h3x_1s_c00l}


## Салат Цезарь <a id="header4"></a>
### Описание :pencil:
### Решение :bulb:
`GIZ{h4a4s_0u_a3ii3gh}`

Данное сообщение зашифровано шифром ROT13.

![Task Image](../../images/crypto/task.jpg)

Флаг :triangular_flag_on_post:: RTK{s4l4d_0f_l3tt3rs}


## La cifra del. Sig. Giovan Battista Bellasо <a id="header4"></a>
### Описание :pencil:
### Решение :bulb:
`JXM{j1qid3_z1i3e3v3} key: secret`

Данное сообщение зашифровано шифром Виженера.

![Task1 Image](../../images/crypto/task1.jpg)

Флаг :triangular_flag_on_post:: RTK{s1mpl3_v1g3n3r3}


## Rivest-Shamir-Adleman <a id="header6"></a>
### Описание :pencil:
### Решение :bulb:
:page_facing_up: [input.txt](files/RSA.txt)

Тут используется криптографический алгоритм RSA. Для расшифровки нужно написать скрипт на python, которая расшифрует сообщение:
```python
"""Реализация алгоритма RSA."""
c = 12444947718261258028419655317632580823404930904036412217397325482827972851976069980732063892582077674733004949143885612685116591302233254162073172783935595515365329900859487106862812679831336241261014732636306145725470681987276293544720463840351427874775130745554545805865324860859124752927246011817988233642729574544340667178518968708035091312663997467327042456845916360978821746717244082103166461452315936018347012181525548387205220360539518237515168642183451117290672225363186922441684876538818406825607380361831868942715636702201083821596052491355974798832396484419937604213226162042344421868918130666254950948630
p = 146423929325679967234414516065661535398432988327486712481604288369757215448400582246058138688460035567679265454288045792775911753639477143527795656672273757339198226776210937638417180501687573388328006125959409846622961002989528045748215455380950217738825569455021972647193213541414194054707681098886880279189
q = 117626344042623018880809928493341448044070569347923858567825694552068777986697301045527421570515861484656924846266261041191121462604260136283421841958545658822746686692426232076344786781044346352200885035516960546377493907128989277355484866625717482048050872645634619325702255024819092210854806928150606669979
e = 65537

n = p*q
fi = (p-1) * (q-1)
d = pow(e, -1, fi)

c_decoded = pow(c, d, n)
text = c_decoded.to_bytes(
    (c_decoded.bit_length() + 7) // 8,
    byteorder="big",
)

print(text.decode())

```

Флаг :triangular_flag_on_post:: RTK{c0mpl3x_4lg0r1thm}


## JF <a id="header7"></a>
### Описание :pencil:
>Ну тут все и так понятно.. ответ необходимо обернуть во флаг.

### Решение :bulb:
:page_facing_up: [main.txt](files/JF.txt)

В данном файле есть строчка зашифрованная дважды в base64.
![Task2 Image](../../images/crypto/task2.jpg)

И затем получаем обфусцированный JS-код. Для деобфускации кода можно возпользоваться деобфускатором [de4js](https://lelinhtinh.github.io/de4js)

![Task2-1 Image](../../images/crypto/task2-1.jpg)

Флаг :triangular_flag_on_post:: RTK{hello_russki}


## Python Lite <a id="header8"></a>
### Описание :pencil:
>Дали на анализ исходники. Первый файл - шифрует сообщение. Второй - шифротекст, который получился входе шифрования. Помоги расшифровать.

### Решение :bulb:
:open_file_folder: PythonLite\
├── :page_facing_up: [dop.txt](files/PythonLite/dop.txt)\
└── :page_facing_up: [main.py](files/PythonLite/main.py)

```python
"""Код для дешифровки флага."""

enc_flag = "786e1b2b28ad2835b743d835e2ce67b7228cb7e2d5ceba67ec21"

def decryption(hex_data):
    data = bytes.fromhex(hex_data)
    res = []
    for c in data:
        m = (179 * (c - 18)) % 256
        res.append(chr(m))
    return ''.join(res)

if __name__ == "__main__":
    decoded = decryption(enc_flag)
    print(decoded)

```

Флаг :triangular_flag_on_post:: RTK{baby_Crypto_0N_pYtxon}


## Немецкий шифр <a id="header9"></a>
### Описание :pencil:
### Решение :bulb:
`KKUPQ SILAJ RCNPX KMDLU CCGFH WLOVF JLKRG ALDLQ SNSVW HXNHS DPZPU EQKGZ HHKQD BXNBT BMCWK AYLLP PJXBY UWVWL ZWCYK BXMFE VZQLX JQLIP WNXNA DDDQC EEYKH TLHWX ZWXMC VQUBQ PGCWG ITHRB CGBLA FOBPX UNFHF AAFJX QFFSK MRPPX DBHOZ EXMHD AGVBA LTQ`

Данное сообщение зашифровано при помощи шифра Энигма.

![Task3 Image](../../images/crypto/task3.jpg)

Флаг :triangular_flag_on_post:: RTK{MINIATURE_TYPEWRITER}


## History <a id="header10"></a>
### Описание :pencil:
>Наш преподаватель увлекался криптографией ещё тогда, когда шифры передавали по газетам. Он решил перевести всё на современный лад. Справишься?
>main.txt - основной файл с заданием; dop.txt - дополнительный файл к заданию, который необходим для его решения.

### Решение :bulb:
:open_file_folder: history\
├── :page_facing_up: [dop.txt](files/history/dop.txt)\
└── :page_facing_up: [main.txt](files/history/main.txt)

```python
"""Код для решения задачи."""

nums = "1063-2031-18713-63674-1236-77777-51161-6061-132442-127-62219-132442-63682-77777-3333-63674"

with open("main.txt", "r") as main:
    test1 = main.read().replace(" ", "")
    test2 = test1.replace("\n", "")

    with open("text.txt", "w") as text:
        text.write(test2)

result =  ""

lst = nums.split("-")
for i in lst:
    result += test2[int(i)]

print(result)

```

Флаг :triangular_flag_on_post:: RTK{make_ur_way}


## Rick Roll My Mind <a id="header11"></a>
### Описание :pencil:
>Поступил заказ от государственной компании на создание шифровщика для лицензионных ключей. Один гений, из нашего отдела, поручил задание стажёру. Он зашифровал. Так почему же гений? Мы поспорили кто первый разгадает его шифр, если я не сделаю, буду должен 2 деревянных. Поможешь?

### Решение :bulb:
:open_file_folder: RickRollMyMind\
├── :page_facing_up: [dop.txt](files/RickRollMyMind/dop.txt)\
└── :page_facing_up: [main.py](files/RickRollMyMind/main.py)

```python
"""Скрипт для дешифровки флага."""

import random

enc = "nrvGgnv1Tc_1_ucP{vRcKn__ul33E04_"
n = len(enc)

def unshuffle(s, seed):
    random.seed(seed)
    idx = list(range(n))
    random.shuffle(idx)
    res = [''] * n
    for i, j in enumerate(idx):
        res[j] = s[i]
    return ''.join(res)

if __name__ == "__main__":
    for seed in range(501):
        dec = unshuffle(enc, seed)
        if dec.startswith("RTK{"):
            print(dec+"}")

```

Флаг :triangular_flag_on_post:: RTK{n3v3r_G0nn4_g1vE_u_uP_lccc1v}
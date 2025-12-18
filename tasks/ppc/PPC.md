# Категория PPC :computer:

**PPC** – задачи на программирование (professional programming and coding).

| Задание :page_facing_up: | Флаг :triangular_flag_on_post: | Автор :santa: |
|:------------------------:|:------------------------------:|:-------------:|
| [Базабазабаза](#header) | RTK{G0d_D4mn_Th1s_C0de_PYLVL6} | sardelkabat
| [Archive_N](#header1) | RTK{gpt4o_soc2_VV1N} | sardelkabat
| [Archive memory](#header2) | RTK{mem0ry_it_1s_3asy} | sardelkabat
| [Иллюзия порядка](#header3) | RTK{This_15_4_fl4G_PYLVL2} | sardelkabat
| [Кодовый камуфляж](#header4) | RTK{Th4t_w4s_345Y_PYLVL1} | sardelkabat
| [Криптовзгляд](#header5) | RTK{Th1s_w4s_n0t_FuNny_PYLVL5} | sardelkabat
| [Путаница в простом](#header6) | RTK{D34D_C0D3_lmao_PYLVL4} | sardelkabat
| [Шифр Минотавра](#header7) | RTK{Th15_is_n0t_funny_PYLVL3} | sardelkabat

### [Back :house:](../../README.md)
<br>

## Базабазабаза <a id="header"></a>
### Описание :pencil:
### Решение :bulb:
:page_facing_up: [Bazabazabaza.py](files/Bazabazabaza.py)

Дан файл с обфусцированным python-кодом. В коде можно заметить данную строку:
```python
return base64.b64decode ("UlRLe0cwZF9ENG1uX1RoMXNfQzBkZV9QWUxWTDZ9").decode ("utf-8")
```
В данной строке содержится флаг зашифрованный в base64. Расшифровать данный флаг можно при помощи [Cyberchef](https://gchq.github.io/CyberChef) или написать простой скрипт на python:
```python
import base64

print(base64.b64decode("UlRLe0cwZF9ENG1uX1RoMXNfQzBkZV9QWUxWTDZ9").decode ("utf-8"))
```

Флаг :triangular_flag_on_post:: RTK{G0d_D4mn_Th1s_C0de_PYLVL6}

## Archive_N <a id="header1"></a>
### Описание :pencil:
> Я надеюсь ты не будешь использовать скрипт?)))

### Решение :bulb:
:file_folder: [archive_1000.zip](files/archive_1000.zip)

Дан запароленный архив archive_1000.zip. Пароль от архива – число в названии архива.
Для решения данной задачи нужно написать python-скрипт, который будет распаковывать архив:
```python
"""Скрипт для распаковки архива."""

from os import remove

import pyzipper

for num in reversed(range(1, 1001)):
    with pyzipper.AESZipFile(f"archive_{num}.zip") as zipfile:
        zipfile.pwd = bytes(f"{num}", encoding="utf-8")
        zipfile.extractall()
    remove(f"archive_{num}.zip")
    print(f"{abs(num - 1000)} / 999")

```

Флаг :triangular_flag_on_post:: RTK{gpt4o_soc2_VV1N}


## Archive memory <a id="header2"></a>
### Описание :pencil:
>Вес имеет значение

### Решение :bulb:
:file_folder: [archive_10.zip](files/archive_10.zip)

Дан запароленный архив archive_10.zip. Пароль от архива – вес архива.

![Task Image](../../images/ppc/task.jpg)
![Task-1 Image](../../images/ppc/task-1.jpg)

Так нужно распаковать остальные вложенные архивы.

Флаг :triangular_flag_on_post:: RTK{mem0ry_it_1s_3asy}


## Иллюзия порядка <a id="header3"></a>
### Описание :pencil:
### Решение :bulb:
:page_facing_up: [encode.py](files/encode.py)

```python
"""Алгоритм для решения задачи."""

import base64

def decrypt_flag(encrypted_flag, key):
    # Декодируем base64 обратно в байты, затем в строку
    decoded_bytes = base64.b64decode(encrypted_flag)
    encrypted_str = decoded_bytes.decode('utf-8')
    
    decrypted_flag = ""
    for i in range(len(encrypted_str)):
        decrypted_char = chr((ord(encrypted_str[i]) - ord(key[i % len(key)])) % 256)
        decrypted_flag += decrypted_char
    
    return decrypted_flag

# Пример использования (подставьте свои значения)
encrypted_flag = b'wp7CosK3w6bDh8KtwqLDocOFwpbCpsKyfcOOwprDhsKAwpXDi8K7w4zCkcKPwrrCmMOi' # Зашифрованный флаг
key = 'LNlksE9nfeqSIo4Z'  # Ключ

decrypted_flag = decrypt_flag(encrypted_flag, key)
print(f"Расшифрованный флаг: {decrypted_flag}")

```

Флаг :triangular_flag_on_post:: RTK{This_15_4_fl4G_PYLVL2}


## Кодовый камуфляж <a id="header4"></a>
### Описание :pencil:
### Решение :bulb:
:page_facing_up: [Code_camouflage.py](files/Code_camouflage.py)

```python
"""Алгоритм для дешифровки флага."""
encrypted_flag = "][Dt[g;{Px;|P<;:VP_VCYC>r"
key = 15

def decrypt_flag(flag, key):
    ciphertext = ''
    for i in range(len(flag)):
        ciphertext += chr(ord(flag[i]) ^ key)
    return ciphertext

decrypted_flag = decrypt_flag(encrypted_flag, key)
print(f"Flag: {decrypted_flag}")

```

Флаг :triangular_flag_on_post:: RTK{Th4t_w4s_345Y_PYLVL1}


## Криптовзгляд <a id="header5"></a>
### Описание :pencil:
### Решение :bulb:
:page_facing_up: [Cryptoview.py](files/Cryptoview.py)

```python
import zlib
import base64
import re

code = "_ = lambda __ : __import__('zlib').decompress(__import__('base64').b64decode(__[::-1]));exec((_)(b'=4Zqop3f9//ffWuK4H89Mftw2MXkAEDdA1WwmwGV/GGZfzLbPu4mTxUB+6ZS3YTwPi0cPDP5JwKlQEgmAQy3OCMBSrKtSEmYI6G8LEYfj3l/Z+gKKTXQhGSrqfRx/wwoGoo3LME8RropchVrFUA2spwJEIQYEYwKCQdUEAQ0aAyAkChK2GL/qBcJgYG6Hkz4vGXVkWv49AakADam8n4fJbCV/aKwYfvmFHcFZp/XeAr6DI8teg6u5vXwM2YMnOoOPbCltKHORK94i4fbmwZGoJakSOS4GSZhlgicCo+F6AC6vRluivqJmIyoJ9qEnLIbEbGEf/JSwiDBR/Di/7p5F4qHRGx+U1qF7RLWn9QVIke6+sZrn9FZjfmvT/00S/hpWW9pfmzJrBvnNecFAESvBwwUsXe5dJkD54Ftzv+8FB0JBLUf9tL2xYmWv6Q+989mhW38x9rVKzvy1p9CP0cPjnI9Obg+cFdHNMZLeYE78PP1DOhCc6edN6FGnaEwHVbw9U+Z0kr7HRYwc7MJfY857PpIdEI9jkW1xKknJiFld3q164O3SCXcjnBAMbcsYa1IrJncMlIUFHMGlSWjz8I5DCL1Oim9DY2ytQ0DlUJiFKmK5CBD9kSFbpdM3GsvCSxapLNOVvi4tjb3MnEsc2bFITOqaB8e+a3UXB55Az+gRkhRrdHF8nSuL0DR+eQyTnt/rlvUBbmobhPDFX/GxSfWgudZBCUfZhVF9sWY6IXcLCflJz088ewR54DRBnuOurxr5i1Bl5XpZXLCBSJ8wy0SUkinzuTMz3Xt0TfSS0uWIvXIRroR1JfQW+IlzbvxC9Erb5zsi4AzhqAd7UFSexuNCKWSoq91c3DEN5OMeXTIojl18LI9Sb1h9dVF+PFm+UMmVGb2+vIcNZujaGT9jZqQpDQVZtMGyDRiBZrbVk1ZdaXnqPS9IzQ7ehFCFALNyjNiMuTk3YB/2npVojku0qkcpfcPa+MyV4MIdQ3TqExUc+cJM6vtp7ZsDOoGWe+BPzOsQhKKWtaGkCQIZXvgXzYf121s/+U4+lu1v+hb8WX7+QU/nnGFlsf7Q3Kj+4fumX60OBnKxvaOqvoReZoUzfe2MkXzIFoEe2q1/HSJ0fEHkzoHz03+vzURfGlinuXsNfGa5B7RDKlljtYQW+rNWLRKGXEMl/4bxTB3KIb/gWRgVMZ22ID428u6D6u7kGfqq6XSQhjkWrPFPcKL1H892Ia1SfIcS9iJEaDk0H2ExL1vOVbseobHSusul/SFraK+coX0X/drwr3rg9qvhI6v2IebGaDnmJd50gPsYklcxk9e/wpUDcx3VUcGzD3YyuvNxq7TzTfiLU1doUWddLrz7YaiYYD/spPcv85RsU5geYy/190AiC71vpMZ8ImjHJth6pV7M+D45JN2K99DSBhe4G/aoKtyqAABXNhVTQDi2Df9KPgSg4HhgqGF8nweVD64OvYaW9wYQXILQSxBYV2cY3f0aXUhm0WZfoLqiwdqNEFCvaTqC7X2qHG97a6VyfFvyV/AFCgSkhRbmfzwnaQFW/cCyW5rAy2aZvxQ5WEVTl18HwivShrExZif5UD20EeIbD1IEVEF11llS7baOs8tqJdJaTg2jYec+xdI6zHRQBEIN+Iz9bjfC09fF8sVwFi1RmvOMajewYkpqsT5XBU71eP0M/DGABCWYR4v18sQ21F6vAPFPx6FLkCEI5GIrfUtQ1HgMGO80IEMwvdWXFXBOY/ErRy25s9pde4nLg8Ivq6cvw+CMMfilzpCfh8Q3ZuTrLXcemHSxGBoYb3piCJzH9Zv5QUVEHd9vSfkDxkhxL+rI/VFKFuwx0/wAUqqmrOOeCoVjJRqNWtb5ou+SkeNMW1SEJf2HehGSRHY2SM73ZQx92Jzi+6oZ6DYpnFJlGVgeWtjRuPoSVyD2L4+znX/GnKdq31CSV05eSKhaGcT/xLLopUb69UNXDtbI93O3oa+veJG40IQ1dAB4daiqom3hLOicwf/BhmEGlqYRjH38RCIrc/1ULzONlHVxeDw2yGFQubZmxNPXWtwMY29zV+OFwzkbaaYqck5Nc5Vd8KUp6ieLWi+RfneeQ/pov+05ShXa6VjBvDZyQ8GqRuSM4+eH9Siq34sZwNWV5OwtnPz9Txct/mIG8+SgTxGKA3FmVltXH39vfVzd9+QkrJu/BproC/wRCl5xq7NkzaJ3zpFcCSS012FjEnFMx8k08NVx4j623FSY+YN2DbdC1wbwKpI8AnML6r8fn5OqLj7zJYHPaIbUKCQfQsbPUpuK/gtr8XH9DxX2hjKVdncM6ctGOAPd3KU2TpilQ8lr0hXruBw9A/o5U5wna1erXmyTNdm7J2+erwpsK9i5YhkqLfutrl2bhUMf+n4eGt09BtuJjyYasKIrDqfwNPxMikVU7GufKHumQrtaRqYuA525OYVovEG23XgkRIysPp7WoG9tmBuD2fFzn078cvLemkt9OGyvUZuA++pyd95aDUDgjvihqxBlrZ2NEy6lRmL/maWsjhmG3fCwSWtmyTlPOrZ9DHrvhb7tfEzvMjaCc8JTtu8iZvOubfpxz5hmXRmpw8Ck0fLz52wMdQQwB21+BprPJBWgkQFhGMVy2NqWmiBvul6d/+2iqIrGx/kNkkEBEwUKBv16gIGvAlNUayZe3WweeU69tjG496Jysgru5NLVAUa0ZkxHeY+6ojwZ5b41kxgTg0p8NXw+MOiivQyX1bclVaoCkB2uPxk8FV70aeijMUq82dpDJKxaDK0cnoSIDDkZW7KZGAvlMExNFK9QMJphTfQOlsINiHDM5JUwpXIhZ/FHk6cWHW/igX6FhAmEIZdBrqZpCDUO7jJqgzOTTcpokBJ0rgTg0ar7vXmY9W4DkN6gQMijG+nMxRLvuWFCQZ/gs67vO74E8KlR+wY+s3l425KF5VnzcIXTLq21BrH6f13jKxaTvDbT8x2L82Wzp+RiN1pe3kzbQax4lgFkF6mBnjm+1sLEk+0zxdcjne11IBevr5VVALwt0mujvxzrw1tid9N6mj0y9nkNosevUsbwOLIo9zumVBU2fbIO45Lp1yg1oVXxdRDNYrZcE+WrI6rbqu4WlAQxAhXg/fcTu4jK9phz7SbiIMis8ZntqcffCgYRhx7dqV5SU9015AiKAa/O+Klc6bacMdJnsJm4DWiiCHXDc1lvmbGXhe+GR0/RMaPQrpcU+hOEtdSysfZ+z2ZgFutlgfhJD5ZhRsjOeTT1qrEgiCoLK+ZvfZ1GV1TQ7aAAajITheTobt5ykGOwiiSGTjfW3x+3O+DCptbeY2xZ9K1Xn1mZk+2XSuVDa29PsOemT9lfxS+mGgWXwdYtEHHxAK2XOy4axvvsp98x4pLiRfuW6FNLZJSgeY0TExNLLmW0tptxJ29MypVA5HmICGh/1I+3rks7VGoYqQxoCmCBE3R7iFzk635NASaNPihUCAQqCbGsavkWt9//I7vvfu++/78tk/V//33v/fA//168/P8/hCp97PwMCf/BWi7Wi2/6//3yZLX5NPKz+/vPzu2dMv++/3njfbmxp9O17/PfeO+/jErHj0Y+//jnzfWVYEwjCmG04rbz7tvReaOKbBMR7scNeww9kzWE4S79W5+yhMxOcsVNxJe'))"

PATTERN = re.compile(
    r"exec\(\(_\)\(b'([^']+)'\)\)"
)


def decode_once(code: str) -> str:
    match = PATTERN.search(code)
    if not match:
        raise ValueError("Слой обфускации не найден")

    data = match.group(1).encode()   # берём ТОЛЬКО payload
    data = data[::-1]                # reverse
    data = base64.b64decode(data)    # base64
    data = zlib.decompress(data)     # zlib

    return data.decode(errors="ignore")


def decode_multiple(code: str, max_layers: int = 100) -> str:
    current = code
    for i in range(max_layers):
        try:
            current = decode_once(current)
            print(f"[+] Слой {i + 1} снят")
        except ValueError:
            print("[✓] Декодирование завершено")
            break
    return current

if __name__ == "__main__":
    print(decode_multiple(code))

```

Флаг :triangular_flag_on_post:: RTK{Th1s_w4s_n0t_FuNny_PYLVL5}


## Путаница в простом <a id="header6"></a>
### Описание :pencil:
### Решение :bulb:
:page_facing_up: [Confusion_in_the_simple.py](files/Confusion_in_the_simple.py)

```python
import base64

magic = 'ZGVmIGZsYWcocGFzc3dvcmQpOg0KICAgIGlmIHBhc3N3b3JkID09ICJTRGZ2bDE2NlhWe'
love = 'GN2c2QyMzR2IjoNCiAgICAgICAgcmV0dXJuICJ5b3VyIGZsYWcgaXMgUlRLe0QzNERfQz'
god = 'BEM19sbWFvX1BZTFZMNH0iDQogICAgZWxzZToNCiAgICAgICAgcmV0dXJuICJ3cm9uZyB'
destiny = 'wYXNzd29yZCEiDQoNCmlucCA9IGlucHV0ICgiUGFzc3dvcmQ6ICIpDQpwcmludChmbGFnKGlucCkp'

# 1. Склеиваем как есть
full_base64 = magic + love + god + destiny

# 2. Добавляем padding, если нужно
missing_padding = len(full_base64) % 4
if missing_padding:
    full_base64 += '=' * (4 - missing_padding)

# 3. Декодируем
decoded = base64.b64decode(full_base64)

# 4. Переводим в текст
print(decoded.decode('utf-8'))

```

Флаг :triangular_flag_on_post:: RTK{D34D_C0D3_lmao_PYLVL4}


## Шифр Минотавра <a id="header7"></a>
### Описание :pencil:
### Решение :bulb:
:page_facing_up: [encode1.py](files/encode1.py)

```python
import base64

def decrypt_flag(encrypted_flag, key, random_shift):
    # Декодируем base64 обратно в строку
    decoded_bytes = base64.b64decode(encrypted_flag)
    encrypted_str = decoded_bytes.decode('utf-8')
    
    decrypted_flag = ''
    key_length = len(key)
    
    for i, encrypted_char in enumerate(encrypted_str):
        # Вычисляем тот же сдвиг, что использовался при шифровании
        key_char = key[i % key_length]
        shift = (ord(key_char) + random_shift) % 26
        
        # Обратное XOR и вычитание сдвига
        xor_result = ord(encrypted_char) ^ ord(key_char)
        original_ord = xor_result - shift
        
        # Корректируем, если значение вышло за пределы допустимого диапазона
        # Предполагаем, что исходный флаг содержит только печатные символы ASCII
        while original_ord < 32:  # 32 — пробел, начало печатных символов
            original_ord += 128  # Добавляем размер ASCII-таблицы
        
        decrypted_char = chr(original_ord)
        decrypted_flag += decrypted_char
    
    return decrypted_flag

# Пример использования (подставьте свои значения)
encrypted_flag = b'CT0kw5xtSTJeBBrDsAwVAcO3MA0Sw4NBw6oWYTYNNTdQw5w='  # Ваш зашифрованный флаг в виде байтов base64
key = 'TYFH48zftnwkoHsAwmF9za0hUVogTtEb'  # Ваш ключ
random_shift = 5  # Ваш случайный сдвиг

decrypted = decrypt_flag(encrypted_flag, key, random_shift)
print(f"Decrypted flag: {decrypted}")

```

Флаг :triangular_flag_on_post:: RTK{Th15_is_n0t_funny_PYLVL3}
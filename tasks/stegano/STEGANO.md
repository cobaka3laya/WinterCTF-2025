# Категория Stegano :framed_picture:

**Stegano** – стеганография (способ скрытия информации внутри других данных).

| Задание :page_facing_up: | Флаг :triangular_flag_on_post: | Автор :santa: |
|:------------------------:|:------------------------------:|:-------------:|
| [100 pages](#header) | RTK{pdf_u_can_r34d_it?} | sardelkabat
| [Giraffe](#header1) | RTK{hungry_g1r4ff3} | sardelkabat
| [Landscape](#header2) | RTK{m3t4_s3cr3ts_4r3_3v3rywh3r3} | sardelkabat
| [Linux grep](#header3) | RTK{gr3p_r3curs10n} | sardelkabat
| [Color](#header4) | RTK{c0l0r_r3sp0ns3} | sardelkabat
| [Turtle](#header5) | RTK{h1dd3n_turtl3_s0unds} | sardelkabat
| [Smoke On The Water](#header6) | RTK{Fl4g_0n_Th3_W4t3r} | SGT_Dornan
| [Deep Purple Marble](#header7) | RTK{D33p_PuRpL3_0n3_l0v3} | SGT_Dornan

### [Back :house:](../../README.md)
<br>

## 100 pages <a id="header"></a>
### Описание :pencil:
### Решение :bulb:
:page_facing_up: [100_pages.pdf](files/100_pages.pdf)

Дан файл с расширением .pdf. Чтобы не просматривать все 100 страниц, можно нажать сочетание клавиш Ctrl+A, а затем Ctrl+C. Потом можно вставить всё содержимое в какой-нибудь пустой текстовый файл.

![Task Image](../../images/stegano/task.jpg)

![Task Image](../../images/stegano/task-1.jpg)

![Task Image](../../images/stegano/task-2.jpg)

Флаг :triangular_flag_on_post:: RTK{pdf_u_can_r34d_it?}


## Giraffe <a id="header1"></a>
### Описание :pencil:
### Решение :bulb:
:framed_picture: [Giraffe.jpg](files/Giraffe.jpg)

Дана картинка Giraffe.jpg. Чтобы получить флаг нужно воспользоваться утилитой strings (в терминале Linux).

![Task1 Image](../../images/stegano/task1.jpg)

Флаг :triangular_flag_on_post:: RTK{hungry_g1r4ff3}


## Landscape <a id="header2"></a>
### Описание :pencil:
### Решение :bulb:
:framed_picture: [Landscape.jpg](files/Landscape.jpg)

Решается также как и задача ["Giraffe"](#header1).

![Task2 Image](../../images/stegano/task2.jpg)

Флаг :triangular_flag_on_post:: RTK{m3t4_s3cr3ts_4r3_3v3rywh3r3}


## Linux grep <a id="header3"></a>
### Описание :pencil:
>Покажи всем, какой ты молодец.

### Решение :bulb:
:file_folder: [content.zip](files/content.zip)

Дан архив в котором содержится множество файлов и каталогов. Чтобы найти флаг, нужно воспользоваться командой: 
```bash
grep -r [шаблон]
```
(-r – рекурсивный поиск по всем подпапкам)

![Task3 Image](../../images/stegano/task3.jpg)

Флаг :triangular_flag_on_post:: RTK{gr3p_r3curs10n}


## Color <a id="header4"></a>
### Описание :pencil:
>Вроде фото черно-белое, а должно быть красным.

### Решение :bulb:
:framed_picture: [Color.png](files/Color.png)

Дана картинка Color.png. Чтобы найти флаг нужно воспользоваться программой [StegSolve](https://github.com/Giotino/stegsolve).

![Task4 Image](../../images/stegano/task4.jpg)

![Task4-1 Image](../../images/stegano/task4-1.jpg)

Флаг :triangular_flag_on_post:: RTK{c0l0r_r3sp0ns3}


## Turtle <a id="header5"></a>
### Описание :pencil:
### Решение :bulb:
:framed_picture: [Turtle.jpg](files/Turtle.jpg)

Дана картинка Turtle.jpg. Чтобы найти флаг нужно воспользоваться инструментом [binwalk](https://www.kali.org/tools/binwalk). При помощи binwalk нужно извлечь содержимое.

![Task5 Image](../../images/stegano/task5.jpg)

Флаг :triangular_flag_on_post:: RTK{h1dd3n_turtl3_s0unds}


## Smoke On The Water <a id="header6"></a>
### Описание :pencil:
>Марбл скинул на оценку очередную имбу от Deep Purple. Оцени этот ГЛУБОКИЙ ЗВУК

### Решение :bulb:
:musical_note: [smoke_on_the_water.wav](files/smoke_on_the_water.wav)

Дан аудиофайл с расширением .wav. Чтобы получить флаг из этого аудиофайла нужно воспользоваться программой [DeepSound](https://github.com/Jpinsoft/DeepSound).

![Task6 Image](../../images/stegano/task6.jpg)

![Task6-1 Image](../../images/stegano/task6-1.jpg)

Флаг :triangular_flag_on_post:: RTK{Fl4g_0n_Th3_W4t3r}


## Deep Purple Marble <a id="header7"></a>
### Описание :pencil:
>Марбл скинул на оценку новый хит от мегапопулярной в наше время music band! Только с ним что-то не так... Звучит вроде и так, а вроде и не так... 

### Решение :bulb:
:musical_note: [Deep_Purple.mp3](files/Deep_Purple.mp3)

Дан аудиофайл с расширением .mp3. Чтобы извлечь флаг из аудиофайла нужно воспользоваться аудиоредактором [Audacity](https://www.audacityteam.org/).

![Task7 Image](../../images/stegano/task7.jpg)

![Task7 Image](../../images/stegano/task7-1.jpg)

Флаг :triangular_flag_on_post:: RTK{D33p_PuRpL3_0n3_l0v3}
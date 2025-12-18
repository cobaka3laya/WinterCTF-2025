# Категория Web :globe_with_meridians:

**Web** – задачи на веб-уязвимости, такие как SQL injection, XSS и другие.

| Задание :page_facing_up: | Флаг :triangular_flag_on_post: | Автор :santa: |
|:------------------------:|:------------------------------:|:-------------:|
| [Список пользователей](#header) | RTK{Sql_1NjECti0nS__are_c0oL11} | cobaka3laya
| [От себя не убежишь](#header1) | RTK{k1ss_y0urSelf} | cobaka3laya
| [Скрытое за кулисами](#header2) | RTK{HtTpRequests_aNd_c0ok1es_aRe_uSefuL} | cobaka3laya
| [Экзамен по математике](#header3) | RTK{0tseNKaPya@tt} | cobaka3laya

### [Back :house:](../../README.md)

<br>

## Список пользователей <a id="header"></a>
### Описание :pencil:
>Можешь оценить сайт, который я написал? Только не суди строго, я очень плохо знаю SQL и кибербезопасность.

### Решение :bulb:
Задание решается через простейшую SQL инъекцию, достаточно ввести в поле поиска пользователя строку
```sql
' or 1=1 --
```
![Task Image](../../images/web/task.jpg)

Флаг :triangular_flag_on_post:: RTK{Sql_1NjECti0nS__are_c0oL11}


## От себя не убежишь <a id="header1"></a>
### Описание :pencil:
>Press X to win

### Решение :bulb:
Одно из возможных решений - зайти в консоль браузера в режиме разработчика и использовать метод click на кнопке, например прописав:
```javascript
document.getElementById('accept').click()
```

![Task Image 1](../../images/web/task1.jpg)

Флаг :triangular_flag_on_post:: RTK{k1ss_y0urSelf}


## Скрытое за кулисами <a id="header2"></a>
### Описание :pencil:
>Эта пустая страница похоже что-то скрывает.

### Решение :bulb:
Флаг состоит из нескольих частей:
- Первую половину можно найти в заголовках GET запроса, происходящего при открытии/перезагрузки страницы.
- Вторая половина разделена ещё на несколько частей и её можно найти в cookies сайта. Как только пользователь зайдёт в хранилище, он увидит, что присутствует куки с названием "flagpart1", что намекает на то, что есть и другие части, также текст на странице намекает на то, что игроку стоит перезагрузить страницу. Когда игрок перезагрузит страницу он увидит в cookies flagpart2, всего таких кусков среди куков три. Собрав все эти куски из куки и хедеров игрок получит флаг.

![Task Image 2](../../images/web/task2.jpg)

![Task Image 2](../../images/web/task2-1.jpg)

![Task Image 2](../../images/web/task2-2.jpg)

Флаг :triangular_flag_on_post:: RTK{HtTpRequests_aNd_c0ok1es_aRe_uSefuL}


## Экзамен по математике <a id="header3"></a>
### Описание :pencil:
>Не поможешь мне решить важный экзамен по математике взамен на флаг? Для тебя должно быть просто!

### Решение :bulb:
Наиболее эффективное решение - послать POST HTTP запрос по пути /submit_answer с поддельным заданием и его номером. Например для локально работающего сервера:
```bash
curl -X POST -H "Content-Type: application/json" -d '{"problem": "2+2", "answer": "4", "count": 5555}' 77.232.44.12:8001/submit_answer
```

![Task Image 3](../../images/web/task3.jpg)

Флаг :triangular_flag_on_post:: RTK{0tseNKaPya@tt}
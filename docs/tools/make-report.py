#!/usr/bin/env python3
"""Сборка отчёта по лабораторной работе WT-12 в формате DOCX."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from PIL import Image

BASE_DIR = Path(__file__).resolve().parents[2]
SCREENSHOTS = BASE_DIR / "docs" / "screenshots"
REPORT_DIR = BASE_DIR / "docs" / "otchet"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

BODY_WIDTH = Cm(16.5)
GITHUB_URL = "https://github.com/odarya06/wt-lab12-12auth-validation-ostashevskaya"

doc = Document()

# ---------------------------------------------------------------------------
# Параметры страницы и стили
# ---------------------------------------------------------------------------
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.left_margin = Cm(3)
section.right_margin = Cm(1.5)
section.top_margin = Cm(2)
section.bottom_margin = Cm(2)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(14)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.first_line_indent = Cm(1.25)
normal.paragraph_format.space_before = Pt(0)
normal.paragraph_format.space_after = Pt(0)


def add_style(name, font="Times New Roman", size=14, bold=False,
              align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=1.5, first=Cm(1.25),
              before=0, after=0):
    style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.base_style = doc.styles["Normal"]
    style.font.name = font
    style.font.size = Pt(size)
    style.font.bold = bold
    style.element.rPr.rFonts.set(qn("w:eastAsia"), font)
    pf = style.paragraph_format
    pf.alignment = align
    pf.line_spacing = line
    pf.first_line_indent = first
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    return style


heading = add_style("SectionHeading", size=15, bold=True,
                    align=WD_ALIGN_PARAGRAPH.CENTER, first=Cm(0),
                    before=12, after=12)
heading.paragraph_format.keep_with_next = True
heading.paragraph_format.outline_level = 1

caption = add_style("CaptionText", size=12, bold=True,
                    align=WD_ALIGN_PARAGRAPH.CENTER, line=1.0,
                    first=Cm(0), after=12)
caption.paragraph_format.keep_together = True


# ---------------------------------------------------------------------------
# Вспомогательные функции
# ---------------------------------------------------------------------------
def para(text="", lead=None, style=None, bold=None):
    p = doc.add_paragraph(style=style or "Normal")
    if lead:
        r = p.add_run(lead)
        r.bold = True
    if text:
        p.add_run(text)
    if bold is not None:
        for run in p.runs:
            run.bold = bold
    return p


def h(text):
    return doc.add_paragraph(text, style="SectionHeading")


def add_figure(filename, caption_text, width_cm=16.0, max_height_cm=19.0):
    path = SCREENSHOTS / filename
    if not path.exists():
        print("Нет файла:", path)
        return False

    with Image.open(path) as image:
        pixel_width, pixel_height = image.size

    width = Cm(width_cm)
    height = width * pixel_height / pixel_width
    max_height = Cm(max_height_cm)
    if height > max_height:
        # Высокие снимки вписываем по высоте, чтобы не разрывать страницу.
        width = width * max_height / height

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=width)

    cap = doc.add_paragraph(caption_text, style="CaptionText")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return True


def title_line(text, bold=False, size=14):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    return p


def empty_lines(count):
    for _ in range(count):
        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Cm(0)


# ---------------------------------------------------------------------------
# Титульный лист
# ---------------------------------------------------------------------------
title_line("АКАДЕМИЯ УПРАВЛЕНИЯ ПРИ ПРЕЗИДЕНТЕ РЕСПУБЛИКИ БЕЛАРУСЬ", size=12.5)
title_line("Институт управленческих кадров")
title_line("Кафедра управления информационными ресурсами")
title_line("Учебная дисциплина «Web-технологии»")
empty_lines(7)
title_line("ОТЧЁТ", bold=True)
title_line("по лабораторной работе № 12", bold=True)
title_line("«Авторизация и валидация в Razor Pages", bold=True)
title_line("с использованием PostgreSQL»", bold=True)
empty_lines(6)

for label, value in (("Студент УИР-1", "Д. А. Осташевская"),
                     ("Преподаватель", "И. А. Юрча")):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.tab_stops.add_tab_stop(BODY_WIDTH, WD_TAB_ALIGNMENT.RIGHT)
    p.add_run(label + "\t" + value)

empty_lines(5)
title_line("Минск 2026")

doc.add_page_break()

# ---------------------------------------------------------------------------
# Введение
# ---------------------------------------------------------------------------
para(
    lead="Цель работы: ",
    text="изучить основные принципы авторизации и валидации данных в "
         "приложении ASP.NET Core Razor Pages с использованием PostgreSQL "
         "и Entity Framework Core. В ходе работы необходимо добавить "
         "сущность пользователя, сохранить пользователей в PostgreSQL, "
         "реализовать форму входа и выхода, ограничить доступ к отдельной "
         "странице, реализовать серверную проверку введённых данных и "
         "проверить работу приложения по заданным сценариям."
)

para(
    lead="Предметная область: ",
    text="«Складской учёт». За основу взято приложение лабораторной работы "
         "WT-8: каталог товаров с операциями добавления, редактирования и "
         "удаления. Основные сущности — товар (Product) и пользователь "
         "приложения (User)."
)

para(
    lead="Исходные данные: ",
    text="копия приложения WT-8, подключённая к существующей базе данных "
         "PostgreSQL wt_lab8. Таблица Products и её данные сохраняются, "
         "добавляется таблица Users. Приложение создано на ASP.NET Core 8 "
         "с использованием Razor Pages, Entity Framework Core и Npgsql."
)

# ---------------------------------------------------------------------------
# 1. Исходное приложение
# ---------------------------------------------------------------------------
h("1. Исходное приложение и структура проекта")

para("Проект WT-8 скопирован в каталог wt-lab12-12auth-validation-ostashevskaya, "
     "пространства имён и имя сборки заменены на WT-12. Использованные версии "
     "программного обеспечения показаны на рисунке 1. Сборка выполняется "
     "командой dotnet build, для работы с миграциями используется инструмент "
     "dotnet-ef.")
add_figure("term-01-versions.png",
           "Рисунок 1 – Версии .NET, EF Core и PostgreSQL", width_cm=16.0)

para("Структура проекта после добавления модели пользователя, страниц входа "
     "и профиля показана на рисунке 2. Каталог Data содержит контекст базы "
     "данных, Models — модели Product и User, Pages — страницы Razor, "
     "Migrations — миграции Entity Framework Core.")
add_figure("term-02-structure.png",
           "Рисунок 2 – Структура проекта", width_cm=16.0)

para("Исходное приложение сохранило работоспособность: главная страница "
     "показывает сводную статистику по складу (рисунок 3), страница товаров — "
     "каталог с карточками и таблицей (рисунок 4). Эти страницы доступны без "
     "авторизации, как и в лабораторной работе WT-8.")
add_figure("ui-01-home.png", "Рисунок 3 – Главная страница приложения",
           width_cm=13.0)
add_figure("ui-02-products.png", "Рисунок 4 – Каталог товаров",
           width_cm=13.0)

# ---------------------------------------------------------------------------
# 2. Пользователь и база данных
# ---------------------------------------------------------------------------
h("2. Модель пользователя и таблица Users")

para("В каталоге Models создан класс User (рисунок 5). Модель содержит "
     "идентификатор, логин и пароль. Для логина и пароля заданы атрибуты "
     "[Required] и [StringLength]: длина логина ограничена 50 символами, "
     "пароля — от 4 до 100 символов. Пароль хранится в открытом виде только "
     "в учебных целях; в промышленном приложении необходимо использовать "
     "хеширование и ASP.NET Core Identity.")
add_figure("code-01-user.png", "Рисунок 5 – Модель User",
           width_cm=16.0)

para("В контекст базы данных AppDbContext добавлено свойство DbSet<User> "
     "(рисунок 6). Благодаря этому Entity Framework Core включает таблицу "
     "Users в модель и создаёт для неё миграцию. Существующая конфигурация "
     "товаров и начальные данные Products не изменялись.")
add_figure("code-02-context.png", "Рисунок 6 – AppDbContext с DbSet<User>",
           width_cm=16.0)

para("Миграция AddUsers создана командой dotnet ef migrations add AddUsers "
     "и применена командой dotnet ef database update. Код миграции показан на "
     "рисунке 7: создаётся таблица Users с полями Id, Login и Password. "
     "Список миграций и результат применения к базе данных приведены на "
     "рисунке 8.")
add_figure("code-03-migration.png", "Рисунок 7 – Миграция AddUsers",
           width_cm=16.0)
add_figure("term-04-migrations.png",
           "Рисунок 8 – Применение миграции к PostgreSQL", width_cm=16.0)

para("Структура таблицы Users и тестовая учётная запись student / 1234, "
     "добавленная непосредственно в PostgreSQL, показаны на рисунке 9. "
     "Таблица содержит три поля; первичный ключ Id генерируется автоматически.")
add_figure("term-05-db.png", "Рисунок 9 – Таблица Users в PostgreSQL",
           width_cm=16.0)

# ---------------------------------------------------------------------------
# 3. Страница входа
# ---------------------------------------------------------------------------
h("3. Страница авторизации")

para("Страница входа создана в файлах Pages/Login.cshtml и "
     "Pages/Login.cshtml.cs. Разметка формы приведена на рисунке 10: "
     "используются tag-хелперы asp-for, asp-validation-for и "
     "asp-validation-summary=\"All\", поэтому сообщения валидации выводятся "
     "как для конкретных полей, так и общим списком.")
add_figure("code-04-login-view.png", "Рисунок 10 – Страница Login.cshtml",
           width_cm=16.0)

para("Внешний вид страницы /Login показан на рисунке 11. Форма содержит поля "
     "«Логин» и «Пароль», кнопку «Войти» и подсказку с тестовой учётной "
     "записью.")
add_figure("ui-03-login.png", "Рисунок 11 – Страница входа /Login",
           width_cm=14.5)

para("Модель страницы LoginModel приведена на рисунке 12. В методе "
     "OnPostAsync сначала выполняется проверка ModelState.IsValid, и только "
     "после неё — запрос к таблице Users через FirstOrDefaultAsync. Если "
     "пользователь не найден, добавляется сообщение «Неверный логин или "
     "пароль». При успешной проверке логин сохраняется в Session, после чего "
     "выполняется переход на страницу товаров.")
add_figure("code-05-login-model.png", "Рисунок 12 – Модель LoginModel",
           width_cm=16.0)

# ---------------------------------------------------------------------------
# 4. Session
# ---------------------------------------------------------------------------
h("4. Подключение Session")

para("Для хранения признака авторизации между запросами подключён Session. "
     "В Program.cs зарегистрирован сервис Session с временем жизни 30 минут "
     "(рисунок 13).")
add_figure("code-06-session.png", "Рисунок 13 – Регистрация Session",
           width_cm=16.0)

para("В конвейере обработки запросов middleware UseSession добавлен после "
     "UseRouting и перед UseAuthorization и MapRazorPages (рисунок 14). Такой "
     "порядок необходим, чтобы сессия была доступна страницам приложения.")
add_figure("code-07-middleware.png", "Рисунок 14 – Подключение UseSession",
           width_cm=16.0)

# ---------------------------------------------------------------------------
# 5. Защищённая страница
# ---------------------------------------------------------------------------
h("5. Защищённая страница Profile и навигация")

para("Защищённая страница создана в файлах Pages/Profile.cshtml и "
     "Pages/Profile.cshtml.cs. Разметка страницы показана на рисунке 15: "
     "выводятся логин пользователя и кнопка «Выйти».")
add_figure("code-08-profile-view.png", "Рисунок 15 – Страница Profile.cshtml",
           width_cm=16.0)

para("В модели ProfileModel (рисунок 16) метод OnGet читает значение "
     "UserLogin из Session. Если значения нет, выполняется перенаправление "
     "на страницу входа. Метод OnPost очищает сессию и также возвращает "
     "пользователя на /Login.")
add_figure("code-09-profile-model.png", "Рисунок 16 – Модель ProfileModel",
           width_cm=16.0)

para("В общий макет Pages/Shared/_Layout.cshtml добавлены ссылки «Войти» и "
     "«Личный кабинет» (рисунок 17), поэтому страницы авторизации доступны "
     "из главного меню.")
add_figure("code-10-layout.png", "Рисунок 17 – Навигация в общем макете",
           width_cm=16.0)

# ---------------------------------------------------------------------------
# 6. Валидация
# ---------------------------------------------------------------------------
h("6. Серверная валидация")

para("Валидация выполняется на сервере до обращения к базе данных. В "
     "LoginModel для логина заданы атрибуты [Required] и [StringLength] с "
     "минимумом 3 и максимумом 50 символов, для пароля — [Required] и "
     "[StringLength] с минимумом 4 и максимумом 100 символов (рисунок 12). "
     "Проверка ModelState.IsValid в начале OnPostAsync исключает запрос к "
     "PostgreSQL, если данные формы некорректны.")

para("Сценарий 1: пустая форма. После нажатия кнопки «Войти» выводятся "
     "сообщения «Введите логин» и «Введите пароль» (рисунок 18).")
add_figure("ui-04-empty-form.png", "Рисунок 18 – Проверка пустой формы",
           width_cm=14.5)

para("Сценарий 2 и 3: слишком короткие логин и пароль. При значениях ab и 123 "
     "появляются сообщения о допустимой длине (рисунок 19).")
add_figure("ui-05-short-credentials.png",
           "Рисунок 19 – Проверка длины логина и пароля", width_cm=14.5)

para("Сценарий 4: неверные учётные данные. При логине student и пароле 9999 "
     "выводится сообщение «Неверный логин или пароль» (рисунок 20).")
add_figure("ui-06-wrong-password.png",
           "Рисунок 20 – Неверный пароль", width_cm=14.5)

para("Результаты проверки валидации в терминале приведены на рисунке 21: "
     "все сообщения найдены в ответе сервера, то есть проверка выполняется "
     "именно на стороне приложения.")
add_figure("term-07-scenarios-validation.png",
           "Рисунок 21 – Результаты проверки валидации", width_cm=16.0)

# ---------------------------------------------------------------------------
# 7. Авторизация
# ---------------------------------------------------------------------------
h("7. Проверка входа, выхода и защиты страницы")

para("Сценарий 5: успешная авторизация. При логине student и пароле 1234 "
     "приложение сохраняет логин в Session и перенаправляет пользователя на "
     "страницу товаров. После перехода на /Profile отображается личный "
     "кабинет с логином пользователя (рисунок 22).")
add_figure("ui-07-profile.png", "Рисунок 22 – Личный кабинет пользователя",
           width_cm=14.5)

para("Сценарий 6: выход. После нажатия кнопки «Выйти» сессия очищается и "
     "пользователь возвращается на страницу входа (рисунок 23).")
add_figure("ui-08-after-logout.png",
           "Рисунок 23 – Возврат на страницу входа после выхода",
           width_cm=14.5)

para("Дополнительная проверка: попытка открыть защищённую страницу без авторизации. "
     "Обращение к /Profile перенаправляется на /Login (рисунок 24). "
     "Серверный ответ с кодом 302 и заголовком Location: /Login показан на "
     "рисунке 25.")
add_figure("ui-09-profile-redirect.png",
           "Рисунок 24 – Перенаправление на страницу входа", width_cm=14.5)
add_figure("term-09-redirect.png",
           "Рисунок 25 – Ответ HTTP 302 для /Profile", width_cm=16.0)

para("Результаты автоматической проверки сценариев авторизации приведены на "
     "рисунке 26: успешный вход возвращает код 302 на /Products, страница "
     "/Profile доступна после входа, а после выхода и без авторизации "
     "перенаправляет на /Login.")
add_figure("term-08-scenarios-auth.png",
           "Рисунок 26 – Результаты проверки авторизации", width_cm=16.0)

# ---------------------------------------------------------------------------
# 8. Сборка и запуск
# ---------------------------------------------------------------------------
h("8. Сборка и запуск приложения")

para("Проект собирается командой dotnet build без ошибок и предупреждений "
     "(рисунок 27).")
add_figure("term-03-build.png", "Рисунок 27 – Сборка проекта",
           width_cm=16.0)

para("Приложение запущено командой dotnet run. В журнале видно, что миграции "
     "уже применены, а сервер Kestrel слушает порт 5200 (рисунок 28).")
add_figure("term-06-run.png", "Рисунок 28 – Запуск приложения",
           width_cm=16.0)

# ---------------------------------------------------------------------------
# 9. GitHub
# ---------------------------------------------------------------------------
h("9. Публикация проекта в GitHub")

para("Проект инициализирован как Git-репозиторий, изменения закоммичены и "
     "отправлены в удалённый репозиторий GitHub. Адрес удалённого "
     "репозитория и история коммитов показаны на рисунке 29.")
add_figure("term-10-git.png", "Рисунок 29 – Git-репозиторий",
           width_cm=16.0)

para("Ссылка на репозиторий: " + GITHUB_URL)

# ---------------------------------------------------------------------------
# Вывод
# ---------------------------------------------------------------------------
h("Вывод")

para("В ходе лабораторной работы приложение WT-8 дополнено авторизацией и "
     "серверной валидацией. Создана модель User, в AppDbContext добавлен "
     "DbSet<User>, миграция AddUsers применена к существующей базе данных "
     "PostgreSQL wt_lab8. Пользователи хранятся в таблице Users; для проверки "
     "создана учётная запись student / 1234.")

para("Реализованы страница входа, сохранение логина в Session, защищённая "
     "страница Profile с проверкой доступа и выход с очисткой сессии. "
     "Валидация логина и пароля выполняется на сервере до обращения к базе "
     "данных с помощью атрибутов [Required] и [StringLength] и проверки "
     "ModelState.IsValid. Все шесть сценариев проверены: пустая форма, короткий "
     "логин, короткий пароль, неверные данные, успешный вход и выход. "
     "Дополнительно проверено перенаправление при открытии /Profile без "
     "авторизации. Проект собирается без ошибок и "
     "опубликован в GitHub.")

output = REPORT_DIR / "wt-lab12-ostashevskaya.docx"
doc.save(output)
print("Отчёт сохранён:", output)

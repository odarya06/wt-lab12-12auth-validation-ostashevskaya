# WT-12. Авторизация и валидация в Razor Pages

Учебное приложение «Складской учёт» на ASP.NET Core 8 (Razor Pages) с
авторизацией, серверной валидацией и хранением данных в PostgreSQL через
Entity Framework Core. Проект является копией приложения WT-8, дополненной
моделью пользователя, страницей входа, сессией и защищённой страницей профиля.

## Возможности

- вход по логину и паролю (`/Login`);
- хранение пользователей в таблице `Users` PostgreSQL;
- серверная валидация формы (`[Required]`, `[StringLength]`, `ModelState`);
- сохранение состояния входа в Session;
- защищённая страница `/Profile` с перенаправлением на `/Login`;
- выход из системы с очисткой сессии;
- CRUD товаров из лабораторной работы WT-8;
- миграции EF Core, включая `AddUsers`.

## Требования

- .NET SDK 8.0;
- PostgreSQL 16;
- `dotnet-ef` 8.0.

## Настройка

Скопировать пример строки подключения и указать параметры своей базы:

```bash
cp appsettings.Development.json.example appsettings.Development.json
```

Применить миграции и создать тестового пользователя:

```bash
dotnet ef database update
psql -U postgres -d wt_lab8 -c "INSERT INTO \"Users\" (\"Login\", \"Password\") VALUES ('student', '1234');"
```

## Запуск

```bash
dotnet run
```

Приложение откроется по адресу <http://localhost:5007> (или на порту из
переменной окружения `PORT`).

Тестовая учётная запись: `student` / `1234`.

## Маршруты

| Метод | URL | Назначение |
| --- | --- | --- |
| GET | `/` | главная страница |
| GET | `/Products` | каталог товаров |
| GET | `/Login` | страница входа |
| POST | `/Login` | проверка логина и пароля |
| GET | `/Profile` | защищённая страница (только после входа) |
| POST | `/Profile` | выход из системы |

## Структура

```text
wt-lab12-12auth-validation-ostashevskaya/
├── Data/AppDbContext.cs
├── Migrations/
├── Models/
│   ├── Product.cs
│   └── User.cs
├── Pages/
│   ├── Login.cshtml
│   ├── Login.cshtml.cs
│   ├── Profile.cshtml
│   ├── Profile.cshtml.cs
│   ├── Products/
│   └── Shared/_Layout.cshtml
├── Program.cs
├── appsettings.json
└── wt-lab12-12auth-validation-ostashevskaya.csproj
```

## Безопасность

Пароль хранится в открытом виде только для учебного примера. В промышленной
эксплуатации необходимо использовать хеширование паролей и ASP.NET Core
Identity.

## Материалы проверки

- `docs/screenshots/` — скриншоты интерфейса, кода и терминала;
- `docs/terminal/` — сохранённый вывод команд;
- `docs/otchet/wt-lab12-ostashevskaya.docx` — отчёт;
- `docs/otchet/wt-lab12-ostashevskaya.pdf` — PDF-версия отчёта;
- `docs/tools/` — генераторы скриншотов и отчёта.

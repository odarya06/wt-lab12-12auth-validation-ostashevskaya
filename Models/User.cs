using System.ComponentModel.DataAnnotations;

namespace wt_lab12_12auth_validation_ostashevskaya.Models;

/// <summary>
/// Пользователь приложения. В учебных целях пароль хранится в базе данных
/// в открытом виде; в промышленной эксплуатации необходимо использовать
/// хеширование и ASP.NET Core Identity.
/// </summary>
public class User
{
    public int Id { get; set; }

    [Required(ErrorMessage = "Введите логин")]
    [StringLength(50, ErrorMessage = "Логин — не более 50 символов")]
    [Display(Name = "Логин")]
    public string Login { get; set; } = string.Empty;

    [Required(ErrorMessage = "Введите пароль")]
    [StringLength(100, MinimumLength = 4, ErrorMessage = "Пароль — от 4 до 100 символов")]
    [Display(Name = "Пароль")]
    public string Password { get; set; } = string.Empty;
}

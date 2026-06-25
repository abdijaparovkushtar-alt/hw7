from django.db import models



class Settings(models.Model):
    title = models.CharField(max_length=100,verbose_name = "Название сайта")
    description = models.TextField(verbose_name = "Описание сайта")
    logo = models.ImageField(upload_to='logo/',verbose_name = "Логотип")
    phone = models.CharField(max_length=20,verbose_name = "Телефон")
    email = models.EmailField(verbose_name = "Email")

    instagram = models.URLField(verbose_name = "Instagram", blank=True,null = True)
    telegram = models.URLField(verbose_name = "Telegram", blank=True,null = True)
    whatsapp = models.URLField(verbose_name = "WhatsApp", blank=True,null = True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Настройка сайта"
        verbose_name_plural = "Настройки сайта"

class Stat(models.Model):
    number = models.CharField(max_length=20,verbose_name = "Число")
    label = models.CharField(max_length=100,verbose_name = "Подпись")
    order = models.PositiveIntegerField(default=0,verbose_name = "Порядок")

    def __str__(self):
        return f"{self.number} — {self.label}"

    class Meta:
        verbose_name = "Статистика"
        verbose_name_plural = "Статистика"
        ordering = ['order','id']

class FeatureSection(models.Model):
    eyebrow = models.CharField(max_length=100,verbose_name = "Надпись (eyebrow)")
    title = models.CharField(max_length=255,verbose_name = "Заголовок")
    image = models.ImageField(upload_to='features/',verbose_name = "Изображение")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Блок «Почему мы»"
        verbose_name_plural = "Блок «Почему мы»"

class Feature(models.Model):
    icon = models.CharField(max_length=10,verbose_name = "Иконка")
    title = models.CharField(max_length=100,verbose_name = "Заголовок")
    description = models.TextField(verbose_name = "Описание")
    order = models.PositiveIntegerField(default=0,verbose_name = "Порядок")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Преимущество"
        verbose_name_plural = "Преимущества"
        ordering = ['order','id']

class SLide(models.Model):
    subtitle = models.CharField(max_length=255,verbose_name = "Подзаголовок")
    title = models.CharField(max_length=255,verbose_name = "Заголовок")
    description = models.TextField(verbose_name = "Описание")
    image = models.ImageField(upload_to='slides/',verbose_name = "Изображение")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Слайд"
        verbose_name_plural = "Слайды"


class HeroSection(models.Model):
    badge = models.CharField(max_length=100, verbose_name="Бейдж", default="Летаем по 120 направлениям")
    title = models.CharField(max_length=255, verbose_name="Заголовок", default="Открой небо вместе со SkyLine")
    description = models.TextField(verbose_name="Описание", default="Комфортные перелёты, безупречный сервис и лучшие цены на билеты.")
    image = models.ImageField(upload_to='hero/', verbose_name="Фоновое изображение")
    button_text_1 = models.CharField(max_length=100, verbose_name="Текст первой кнопки", default="Найти рейс")
    button_text_2 = models.CharField(max_length=100, verbose_name="Текст второй кнопки", default="О компании")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Первый экран (Hero)"
        verbose_name_plural = "Первый экран (Hero)"


class AboutSection(models.Model):
    page_title = models.CharField(max_length=255, verbose_name="Заголовок страницы", default="Мы соединяем людей и города")
    page_description = models.TextField(verbose_name="Описание страницы", default="SkyLine — это команда профессионалов, влюблённых в небо.")
    intro_eyebrow = models.CharField(max_length=100, verbose_name="Надпись над заголовком", default="Наша история")
    intro_title = models.CharField(max_length=255, verbose_name="Заголовок интро", default="Путь длиною в 15 лет")
    intro_text_1 = models.TextField(verbose_name="Текст абзаца 1", default="Всё началось с одного самолёта...")
    intro_text_2 = models.TextField(verbose_name="Текст абзаца 2", default="Мы инвестируем в технологии...")
    intro_image = models.ImageField(upload_to='about/', verbose_name="Изображение истории")

    def __str__(self):
        return self.page_title

    class Meta:
        verbose_name = "О нас — Основное"
        verbose_name_plural = "О нас — Основное"


class AboutValue(models.Model):
    icon = models.CharField(max_length=10, verbose_name="Иконка (emoji)")
    title = models.CharField(max_length=100, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Описание")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "О нас — Ценность"
        verbose_name_plural = "О нас — Ценности"
        ordering = ['order', 'id']


class TeamMember(models.Model):
    name = models.CharField(max_length=100, verbose_name="ФИО")
    role = models.CharField(max_length=100, verbose_name="Должность")
    image = models.ImageField(upload_to='team/', verbose_name="Фотография")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    def __str__(self):
        return f"{self.name} — {self.role}"

    class Meta:
        verbose_name = "О нас — Член команды"
        verbose_name_plural = "О нас — Команда"
        ordering = ['order', 'id']


class HowToOrderSection(models.Model):
    eyebrow = models.CharField(max_length=100, verbose_name="Надпись над заголовком", default="Как заказать")
    title = models.CharField(max_length=255, verbose_name="Заголовок секции", default="Простые шаги для покупки билета")
    description = models.TextField(verbose_name="Подзаголовок секции", default="Процесс заказа авиабилетов на нашем сайте займет не более 5 минут.")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Как заказать — Настройки секции"
        verbose_name_plural = "Как заказать — Настройки секции"


class HowToOrderStep(models.Model):
    icon = models.CharField(max_length=10, verbose_name="Иконка (цифра/emoji)")
    title = models.CharField(max_length=100, verbose_name="Название шага")
    description = models.TextField(verbose_name="Описание шага")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    def __str__(self):
        return f"Шаг {self.order}: {self.title}"

    class Meta:
        verbose_name = "Как заказать — Шаг"
        verbose_name_plural = "Как заказать — Шаги"
        ordering = ['order', 'id']


class ContactInfo(models.Model):
    page_title = models.CharField(max_length=255, verbose_name="Заголовок страницы", default="Мы всегда на связи")
    page_description = models.TextField(verbose_name="Описание страницы", default="Остались вопросы? Напишите нам или позвоните — поддержка работает 24/7.")
    phone_title = models.CharField(max_length=100, verbose_name="Заголовок телефона", default="Телефон")
    phone_number = models.CharField(max_length=50, verbose_name="Номер телефона", default="+7 800 123-45-67")
    phone_sub = models.CharField(max_length=255, verbose_name="Подпись телефона", default="Звонок бесплатный по всей стране")
    email_title = models.CharField(max_length=100, verbose_name="Заголовок Email", default="Email")
    email_address = models.EmailField(verbose_name="Email адрес", default="hello@skyline.aero")
    email_sub = models.CharField(max_length=255, verbose_name="Подпись Email", default="Ответим в течение часа")
    office_title = models.CharField(max_length=100, verbose_name="Заголовок офиса", default="Офис")
    office_address = models.CharField(max_length=255, verbose_name="Адрес офиса", default="Бишкек, проспект Манаса 40")
    office_sub = models.CharField(max_length=255, verbose_name="Подпись офиса", default="Пн–Вс, 09:00 – 21:00")
    map_iframe = models.TextField(verbose_name="Iframe код карты", help_text="Вставьте iframe-код карты Google Maps или Yandex Maps полностью.")
    form_title = models.CharField(max_length=100, verbose_name="Заголовок формы", default="Напишите нам")

    def __str__(self):
        return "Информация на странице Контакты"

    class Meta:
        verbose_name = "Контакты — Инфо страницы"
        verbose_name_plural = "Контакты — Инфо страницы"


class ContactMessage(models.Model):
    name = models.CharField(max_length=150, verbose_name="Имя отправителя")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=50, verbose_name="Телефон", blank=True, null=True)
    message = models.TextField(verbose_name="Сообщение")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата отправки")

    def __str__(self):
        return f"Сообщение от {self.name} ({self.email}) — {self.created_at.strftime('%d.%m.%Y %H:%M')}"

    class Meta:
        verbose_name = "Сообщение обратной связи"
        verbose_name_plural = "Сообщения обратной связи"
        ordering = ['-created_at']


class FooterSettings(models.Model):
    logo_icon = models.CharField(max_length=10, verbose_name="Иконка логотипа", default="✈")
    logo_text = models.CharField(max_length=100, verbose_name="Текст логотипа", default="SkyLine")
    description = models.TextField(verbose_name="Описание в подвале", default="Авиакомпания нового поколения. Летаем туда, где вас ждут.")
    phone = models.CharField(max_length=50, verbose_name="Телефон в подвале", default="+7 800 123-45-67")
    email = models.EmailField(verbose_name="Email в подвале", default="hello@skyline.aero")
    address = models.CharField(max_length=255, verbose_name="Адрес в подвале", default="Бишкек, проспект Манаса 40")
    copyright_text = models.CharField(max_length=255, verbose_name="Текст копирайта", default="© 2026 SkyLine. Все права защищены.")

    def __str__(self):
        return "Настройки подвала"

    class Meta:
        verbose_name = "Подвал"
        verbose_name_plural = "Подвал"


class Destination(models.Model):
    title = models.CharField(max_length=100, verbose_name="Направление")
    price = models.CharField(max_length=50, verbose_name="Цена", default="от 10 000 ₽")
    description = models.TextField(verbose_name="Описание направления")
    image = models.ImageField(upload_to='destinations/', verbose_name="Изображение")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Направление (Популярный маршрут)"
        verbose_name_plural = "Направления (Популярные маршруты)"
        ordering = ['order', 'id']

class TicketSearch(models.Model):
    origin = models.CharField(max_length=100, verbose_name="Откуда")
    destination = models.CharField(max_length=100, verbose_name="Куда")
    date = models.DateField(verbose_name="Дата")
    passengers = models.PositiveIntegerField(verbose_name="Пассажиры")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата поиска")

    def __str__(self):
        return f"{self.origin} -> {self.destination} ({self.date})"

    class Meta:
        verbose_name = "Поиск билета"
        verbose_name_plural = "Поиски билетов"
        ordering = ['-created_at']

class Subscriber(models.Model):
    email = models.EmailField(unique=True, verbose_name="Email")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата подписки")

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = "Подписчик"
        verbose_name_plural = "Подписчики"
        ordering = ['-created_at']


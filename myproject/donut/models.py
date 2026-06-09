from django.db import models

MAX_DLIN = 255


class category(models.Model):
    name = models.CharField(max_length=MAX_DLIN, verbose_name='Наиминование')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'категории'


class collection(models.Model):
    name = models.CharField(max_length=MAX_DLIN, verbose_name='Наиминование')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    photo = models.ImageField(upload_to='image/collections/', null=True, blank=True, verbose_name='изображение')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'набор'
        verbose_name_plural = 'наборы'


class shop(models.Model):
    name = models.CharField(max_length=MAX_DLIN, verbose_name='Наиминование')
    address = models.CharField(max_length=MAX_DLIN, verbose_name='адрес')
    phone = models.CharField(max_length=MAX_DLIN, verbose_name='телефон')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    photo = models.ImageField(upload_to='image/shops/', null=True, blank=True, verbose_name='изображение')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'магазин'
        verbose_name_plural = 'магазины'


class supplier(models.Model):
    name = models.CharField(max_length=MAX_DLIN, verbose_name='Наиминование')
    phone = models.CharField(max_length=MAX_DLIN, verbose_name='телефон')
    email = models.EmailField(verbose_name='email')
    address = models.CharField(max_length=MAX_DLIN, verbose_name='адрес')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'поставщик'
        verbose_name_plural = 'поставщики'


class ingredient(models.Model):
    name = models.CharField(max_length=MAX_DLIN, verbose_name='Наиминование')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    is_allergen = models.BooleanField(default=False, verbose_name='аллерген')
    supplier = models.ForeignKey(supplier, on_delete=models.PROTECT, verbose_name='Поставщик')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'ингредиент'
        verbose_name_plural = 'ингредиенты'


class donut(models.Model):
    name = models.CharField(max_length=MAX_DLIN, verbose_name='Наиминование')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    price = models.FloatField(verbose_name='цена')
    weight = models.PositiveIntegerField(default=80, verbose_name='вес (г)')
    glaze = models.CharField(max_length=MAX_DLIN, verbose_name='глазурь / начинка')
    photo = models.ImageField(upload_to='image/donuts/', null=True, blank=True, verbose_name='изображение')
    create_data = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления на сайт')
    if_exist = models.BooleanField(default=True, verbose_name='Доступ к заказу')
    category = models.ForeignKey(category, on_delete=models.PROTECT, verbose_name='Категория')
    collection = models.ManyToManyField(collection, verbose_name='Набор', blank=True)

    def __str__(self):
        return f"{self.name} ({self.price} руб.)"

    class Meta:
        verbose_name = 'пончик'
        verbose_name_plural = 'пончики'


class promotion(models.Model):
    name = models.CharField(max_length=MAX_DLIN, verbose_name='Наиминование')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    discount = models.PositiveIntegerField(verbose_name='скидка %')
    start_date = models.DateField(verbose_name='дата начала')
    end_date = models.DateField(verbose_name='дата окончания')
    donut = models.ForeignKey(donut, on_delete=models.CASCADE, null=True, blank=True, verbose_name='Пончик')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'акция'
        verbose_name_plural = 'акции'


class review(models.Model):
    author_name = models.CharField(max_length=MAX_DLIN, verbose_name='автор')
    text = models.TextField(verbose_name='текст отзыва')
    rating = models.PositiveIntegerField(default=5, verbose_name='оценка')
    create_data = models.DateTimeField(auto_now_add=True, verbose_name='дата')
    donut = models.ForeignKey(donut, on_delete=models.CASCADE, verbose_name='Пончик')

    def __str__(self):
        return f"{self.author_name} — {self.donut.name}"

    class Meta:
        verbose_name = 'отзыв'
        verbose_name_plural = 'отзывы'

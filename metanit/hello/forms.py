from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django import forms

RATING_TUPLE = (
    (0, 0),
    (1, 1),
    (2, 2),
    (3, 3),
    (4, 4),
    (5, 5),
)

# TYPE_SELECT = (
#     ('0', '0'),
#     ('1', '1'),
#     ('2', '2'),
#     ('3', '3'),
#     ('4', '4'),
#     ('5', '5'),
# )


class SignUpForm(UserCreationForm):
    email = forms.EmailField(max_length=254, help_text='Обязательное поле. Введите действующий email.')

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Имя пользователя')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)


class CommentForm(forms.Form):
    """ Форма для создания комментариев """
    username = forms.CharField(label='Имя пользователя', max_length=100)
    tittle = forms.CharField(label='Заголовок', max_length=100)
    description = forms.CharField(label='Комментарий (до 1000 символов)', widget=forms.Textarea, max_length=1000)
    rating = forms.IntegerField(label='Поставьте оценку!',
                                     widget=forms.RadioSelect(choices=RATING_TUPLE))

    # rating = forms.IntegerField(label='Рейтинг')

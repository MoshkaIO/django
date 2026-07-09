from django.shortcuts import render
from .scr_module import md_work, md_work_2
from .scr_module import text_finder
from .models_module import manufacturer_pv_work, comment_work
from django.http import JsonResponse, HttpResponseRedirect
from django.http import HttpResponse

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import SignUpForm, LoginForm, CommentForm


from .models import Manufacturer, Pv


###########

# https://www.geeksforgeeks.org/python/user-authentication-system-using-django/

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

###########

def index(request):
    header = "Главная"
    title = "Главная"
    text_block_list = text_finder.get_text_main_page()
    context = {"header": header, "title": title, "text_block_list": text_block_list}
    return render(request, "home_page.html", context=context)

def contacts(request):
    """ Страница с контактами"""
    if request.method =="POST":
        ready_form = CommentForm(request.POST)
        if ready_form.is_valid():
            username = request.POST.get("username")
            tittle = request.POST.get("tittle")
            description = request.POST.get("description")
            rating = request.POST.get("rating")
            comment = comment_work.create_comment({"username": username, "tittle": tittle,
                                                   "description":description,"rating":rating})
            # return HttpResponse(f"{username} | {tittle} | {description} | {rating}")
            return success(request=request, message="Комментарий оставлен", link="success/")
        else:
            return HttpResponse("Invalid data")
    else:
        header = "Контакты"
        title = "Контакты"
        text_block_list = text_finder.get_text_contact_page()

        comment_form = CommentForm()
        comment_list = comment_work.find_all_comments()
        context = {"header": header, "title": title, "text_block_list": text_block_list, "comment_form": comment_form,
                   "comment_list": comment_list}
        return render(request, "contact_page.html", context=context)

def success(request, message, link):
    context = {"header": "Успешно!", "title": "Успешно!", "message_block":
        {"message": message, "link":link}}
    return render(request, "success_page.html", context=context)

def pv_json(request):
    """ Просто страница с фуловым JSON"""
    return JsonResponse(md_work_2.get_full_json_dict(), json_dumps_params={'ensure_ascii': False})

def manufacturer_markdown(request, pv_manufacturer:str):
    """Возвращает информацию о производителе в виде markdown"""
    return HttpResponse(md_work_2.get_manufacturer_markdown(pv_manufacturer))


def pv_manufacturer_page_name(request, pv_manufacturer_name):
    """ Страница с информацией о производителе (все его pv). Используются шаблоны"""

    manufacturer_model = manufacturer_pv_work.find_manufacturer(pv_manufacturer_name)
    pv_list = manufacturer_pv_work.find_manufacturer_pv_list(pv_manufacturer_name)
    manufacturer_pv_name_list = manufacturer_pv_work.make_manufacturers_pv_struct()

    context = {"header": manufacturer_model.name, "title": manufacturer_model.name, "pv_info_list": pv_list,
               "manufacturer_info_list":manufacturer_pv_name_list}

    return render(request, "pv_list_page.html", context=context)


def pv_page_name(request, pv_manufacturer_name, pv_name):
    """  Страница с информацией информации о pv. Используются шаблоны"""
    pv_model = manufacturer_pv_work.find_pv_with_manufacturer(pv_manufacturer_name, pv_name)
    context = {"header": pv_name, "title": pv_name, "pv_info": pv_model}
    return render(request, "pv_page.html", context=context)


def manufacturer_link_page(request):
    manufacturer_pv_name_list = manufacturer_pv_work.make_manufacturers_pv_struct()
    context = {"header": "Производители pv", "title": "Производители pv",
               "manufacturer_info_list": manufacturer_pv_name_list}
    return render(request, "manufacturer_list_page.html", context=context)


def pv_page_name_debug(request, pv_maker):
    """ Проверка извлечения информации о pv. Просто шаблоны"""
    header = "Double Tree"
    header = pv_maker
    pv_search_result = md_work_2.get_info_md_filename(header)
    context = {"context": {"header": header, "title": header, "pv_info_list": pv_search_result}}
    return render(request, "empty.html", context=context)


def pv_info_extract_test(request):
    """ Проверка извлечения информации о pv. Просто текст"""
    header = "Double Tree"
    header = "Double Tree debug"
    pv_search_result = md_work.get_info_md_filename(header)
    context = {"context": {"header": header, "title": header, "pv_info_list": pv_search_result}}

    return render(request, "empty.html", context=context)


def pv_page_template_test(request):
    """ Проверка работы шаблонов. Используется заготовленный контекст"""
    context = {"header": "Название производителя pv", "title": "Название производителя pv",
               "pv_info_list": [
                   {"header": "Название вида pv",
                    "description": "Описание вида pv\nНесколько строк",
                    "rating": "Чел1: 10/10 \n Чел2: 0/10",
                    "image": "images/trollface.jpg"}]}
    return render(request, "pv_list_page.html", context=context)


# def signup_view(request):
#     if request.method == 'POST':
#         form = SignUpForm(request.POST)
#         if form.is_valid():
#             user = form.save()          # Сохраняем нового пользователя
#             login(request, user)        # Выполняем вход
#             return redirect("")     # Перенаправляем на главную страницу
#     else:
#         form = SignUpForm()
#     return render(request, 'signup.html', {'form': form})

# def login_view(request):
#     form = LoginForm(data=request.POST or None)
#     if request.method == 'POST':
#         if form.is_valid():
#             username = form.cleaned_data['username']
#             password = form.cleaned_data['password']
#             user = authenticate(username=username, password=password) # Проверяем учетные данные
#             if user is not None:
#                 login(request, user)     # Выполняем вход
#                 return redirect("")  # Перенаправляем на главную страницу
#     return render(request, 'login.html', {'form': form})

def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check if a user with the provided username exists
        if not User.objects.filter(username=username).exists():
            # Display an error message if the username does not exist
            messages.error(request, 'Invalid Username')
            return redirect('/login/')

        user = authenticate(username=username, password=password)

        if user is None:
            # Display an error message if authentication fails (invalid password)
            messages.error(request, "Invalid Password")
            return redirect('/login/')
        else:
            login(request, user)
            return redirect('/home/')

    return render(request, 'login.html')


# Define a view function for the registration page
def register_page(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check if a user with the provided username already exists
        user = User.objects.filter(username=username)

        if user.exists():
            # Display an information message if the username is taken
            messages.info(request, "Username already taken!")
            return redirect('/register/')

        # Create a new User object with the provided information
        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username
        )

        # Set the user's password and save the user object
        user.set_password(password)
        user.save()

        # Display an information message indicating successful account creation
        messages.info(request, "Account created Successfully!")
        return redirect('/register/')

    return render(request, 'register.html')
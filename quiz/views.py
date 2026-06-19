from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import *
from .forms import *


# =========================
# REGISTER
# =========================

def signupPage(request):

    form_data = SignupForm()

    if request.method == "POST":

        form_data = SignupForm(request.POST)

        if form_data.is_valid():

            username = form_data.cleaned_data['username']
            email = form_data.cleaned_data['email']
            password = form_data.cleaned_data['password']
            confirm_password = form_data.cleaned_data['confirm_password']
            role = form_data.cleaned_data['role']

            if password == confirm_password:

                if User.objects.filter(username=username).exists():

                    messages.error(request, "Username already exists")

                else:

                    user = User.objects.create_user(
                        username=username,
                        email=email,
                        password=password
                    )

                    if role == 'admin':
                        user.is_staff = True

                    user.save()

                    return redirect('login')

            else:
                messages.error(request, "Password not matched")

    return render(request, 'master/form.html', {
        'form_data': form_data,
        'title': 'Signup',
        'btn': 'Signup',
        'page': 'signup'
    })


# =========================
# LOGIN
# =========================

def loginPage(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            login(request, user)

            if request.user.is_staff:
                return redirect('adminDashboard')

            else:
                return redirect('userDashboard')

        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


# =========================
# LOGOUT
# =========================

@login_required
def logoutPage(request):

    logout(request)

    return redirect('login')


# =========================
# ADMIN DASHBOARD
# =========================

@login_required
def adminDashboard(request):

    if not request.user.is_staff:
        return redirect('userDashboard')

    quiz_count = Quiz.objects.count()
 
    question_count = Question.objects.count()

    participant_count = User.objects.count()

    quizzes = Quiz.objects.all()

    return render(request, 'admin/dashboard.html', {
        'quiz_count': quiz_count,
        'question_count': question_count,
        'participant_count': participant_count,
        'quizzes': quizzes
    })


# =========================
# USER DASHBOARD
# =========================

@login_required
def userDashboard(request):

    quizzes = Quiz.objects.all()

    return render(request, 'user/dashboard.html', {
        'quizzes': quizzes
    })


# =========================
# ADD QUIZ
# =========================

@login_required
def addQuizPage(request):

    if not request.user.is_staff:
        return redirect('userDashboard')

    form_data = QuizForm()

    if request.method == "POST":

        form_data = QuizForm(request.POST)

        if form_data.is_valid():

            form_data.save()

            return redirect('quizList')

    return render(request, 'master/form.html', {
        'form_data': form_data,
        'title': 'Add Quiz',
        'btn': 'Add'
    })


# =========================
# QUIZ LIST
# =========================

@login_required
def quizListPage(request):

    if not request.user.is_staff:
        return redirect('userDashboard')

    data = Quiz.objects.all()

    return render(request, 'admin/quiz_list.html', {
        'data': data
    })


# =========================
# EDIT QUIZ
# =========================

@login_required
def editQuizPage(request, id):

    if not request.user.is_staff:
        return redirect('userDashboard')

    data = Quiz.objects.get(id=id)

    form_data = QuizForm(instance=data)

    if request.method == "POST":

        form_data = QuizForm(
            request.POST,
            instance=data
        )

        if form_data.is_valid():

            form_data.save()

            return redirect('quizList')

    return render(request, 'master/form.html', {
        'form_data': form_data,
        'title': 'Edit Quiz',
        'btn': 'Update'
    })


# =========================
# DELETE QUIZ
# =========================

@login_required
def deleteQuizPage(request, id):

    if not request.user.is_staff:
        return redirect('userDashboard')

    data = Quiz.objects.get(id=id)

    data.delete()

    return redirect('quizList')


# =========================
# ADD QUESTION
# =========================

@login_required
def addQuestionPage(request, id):

    if not request.user.is_staff:
        return redirect('userDashboard')

    quiz = Quiz.objects.get(id=id)

    form_data = QuestionForm()

    if request.method == "POST":

        form_data = QuestionForm(request.POST)

        if form_data.is_valid():

            data = form_data.save(commit=False)

            data.quiz = quiz

            data.save()

            return redirect('questionList', id=quiz.id)

    return render(request, 'master/form.html', {
        'form_data': form_data,
        'title': 'Add Question',
        'btn': 'Add'
    })


# =========================
# QUESTION LIST
# =========================

@login_required
def questionListPage(request, id):

    if not request.user.is_staff:
        return redirect('userDashboard')

    quiz = Quiz.objects.get(id=id)

    data = Question.objects.filter(quiz=quiz)

    return render(request, 'admin/question_list.html', {
        'data': data,
        'quiz': quiz
    })


# =========================
# DELETE QUESTION
# =========================

@login_required
def deleteQuestionPage(request, id):

    if not request.user.is_staff:
        return redirect('userDashboard')

    data = Question.objects.get(id=id)

    quiz_id = data.quiz.id

    data.delete()

    return redirect('questionList', id=quiz_id)


# =========================
# ADD OPTION
# =========================

@login_required
def addOptionPage(request, id):

    if not request.user.is_staff:
        return redirect('userDashboard')

    question = Question.objects.get(id=id)

    form_data = OptionForm()

    if request.method == "POST":

        form_data = OptionForm(request.POST)

        if form_data.is_valid():

            data = form_data.save(commit=False)

            data.question = question

            data.save()

            return redirect('optionList', id=question.id)

    return render(request, 'master/form.html', {
        'form_data': form_data,
        'title': 'Add Option',
        'btn': 'Add'
    })


# =========================
# OPTION LIST
# =========================

@login_required
def optionListPage(request, id):

    if not request.user.is_staff:
        return redirect('userDashboard')

    question = Question.objects.get(id=id)

    data = Option.objects.filter(question=question)

    return render(request, 'admin/option_list.html', {
        'data': data,
        'question': question
    })


# =========================
# DELETE OPTION
# =========================

@login_required
def deleteOptionPage(request, id):

    if not request.user.is_staff:
        return redirect('userDashboard')

    data = Option.objects.get(id=id)

    question_id = data.question.id

    data.delete()

    return redirect('optionList', id=question_id)


# =========================
# QUIZ PAGE
# =========================

@login_required
def quizPage(request, id):

    quiz = Quiz.objects.get(id=id)

    questions = Question.objects.filter(quiz=quiz)

    already = Result.objects.filter(
        user=request.user,
        quiz=quiz
    ).exists()

    if already:
        return redirect('leaderboard', id=id)

    if request.method == "POST":

        score = 0

        for question in questions:

            selected = request.POST.get(str(question.id))

            if selected:

                option = Option.objects.get(id=selected)

                if option.is_correct:
                    score += 1

        Result.objects.create(
            user=request.user,
            quiz=quiz,
            score=score
        )

        return redirect('result', id=id)

    return render(request, 'user/quiz.html', {
        'quiz': quiz,
        'questions': questions
    })


# =========================
# RESULT PAGE
# =========================

@login_required
def resultPage(request, id):

    quiz = Quiz.objects.get(id=id)

    result = Result.objects.get(
        user=request.user,
        quiz=quiz
    )

    return render(request, 'user/result.html', {
        'result': result
    })


# =========================
# LEADERBOARD
# =========================

@login_required
def leaderboardPage(request, id):

    quiz = Quiz.objects.get(id=id)

    results = Result.objects.filter(
        quiz=quiz
    ).order_by('-score')

    return render(request, 'user/leaderboard.html', {
        'results': results,
        'quiz': quiz
    })

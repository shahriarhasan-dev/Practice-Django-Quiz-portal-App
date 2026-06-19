from django.urls import path
from . import views

urlpatterns = [
    path('', views.loginPage, name='login'),
    path('signup/', views.signupPage, name='signup'),
    path('logout/', views.logoutPage, name='logout'),

    path('admin-dashboard/', views.adminDashboard, name='adminDashboard'),
    path('user-dashboard/', views.userDashboard, name='userDashboard'),

    path('add-quiz/', views.addQuizPage, name='addQuiz'),
    path('quiz-list/', views.quizListPage, name='quizList'),
    path('edit-quiz/<int:id>/', views.editQuizPage, name='editQuiz'),
    path('delete-quiz/<int:id>/', views.deleteQuizPage, name='deleteQuiz'),

    path('add-question/<int:id>/', views.addQuestionPage, name='addQuestion'),
    path('question-list/<int:id>/', views.questionListPage, name='questionList'),
    path('delete-question/<int:id>/', views.deleteQuestionPage, name='deleteQuestion'),

    path('add-option/<int:id>/', views.addOptionPage, name='addOption'),
    path('option-list/<int:id>/', views.optionListPage, name='optionList'),
    path('delete-option/<int:id>/', views.deleteOptionPage, name='deleteOption'),

    path('quiz/<int:id>/', views.quizPage, name='quiz'),
    path('result/<int:id>/', views.resultPage, name='result'),
    path('leaderboard/<int:id>/', views.leaderboardPage, name='leaderboard'),
]

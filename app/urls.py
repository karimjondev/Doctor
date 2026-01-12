from django.urls import path
from .import views 

urlpatterns = [
    path("", views.home, name="home"),
    path("detail/<int:article_id>/", views.detail, name="detail_page"),
    path("chart/", views.chart, name="chart"),
    path("data/", views.data, name="data"),
    path("chat/", views.chat, name="chat"),
    path("portfolio/", views.portfolio, name="portfolio"),
    path("blog/", views.blog, name="blog"),
    path("calendar/", views.calendar, name="calendar"),
    path("email-inbox/", views.emailinbox, name="emailinbox"),
    path("email-compose/", views.emailcompose, name="emailcompose"),
    path("email-read/", views.emailread, name="emailread"),
    path("basic-form/", views.basicform, name="basicform"),
    path("datatables/", views.datatables, name="datatables"),
    path("chart-amchart/", views.chartamchart, name="chartamchart"),
    path("chart-apexchart/", views.chartapexchart, name="chartapexchart"),
    path("auth-login/", views.authlogin, name="authlogin"),
    path("auth-register/", views.authregister, name="authregister"),
    path("auth-forgot-password/", views.authforgotpassword, name="authforgotpassword"),
    path("auth-reset-password/", views.authresetpassword, name="authresetpassword"),
]

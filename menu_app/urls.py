from django.urls import path

from menu_app import views

urlpatterns = [
path('Menu_add',views.Menu_add,name='Menu_add'),
path('View_menu',views.View_menu,name='View_menu'),
path("Delete_data/<int:id>", views.delete_data, name='Delete_data'),
path("update_data/<int:id>", views.update_data, name='update_data'),
path('index',views.index,name='index'),
path('Dashboard',views.Dashboard,name='Dashboard')

]
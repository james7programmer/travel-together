from django.urls import path
from . import views
urlpatterns = [
    path("",views.group_list,name="group_list"),
    path("create/",views.create_group,name="create_group"),
    path("<int:pk>/",views.group_detail,name="group_detail"),
    path("<int:pk>/join/",views.join_group,name="join_group"),
    path("<int:pk>/requests/",views.manage_requests,name="manage_requests"),
    path("<int:pk>/requests/<int:member_id>/",views.update_membership,name="update_membership"),
]

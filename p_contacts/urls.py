from django.urls import path,include
from . import views
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'contacts',views.ContactViewSet)
router.register(r'users', views.UserViewset)

urlpatterns = [
    path('',views.contacts_view,name="contacts"),

    path('remove/<int:contact_id>', views.remove_contact, name="delete_contact"),
    path('remove/email/<int:contact_id>',views.remove_email,name="delete_contact_email"),
    path('remove/phone/<int:contact_id>/<int:phone_id>/', views.remove_phone, name="delete_contact_phone"),
    path('remove/country/<int:contact_id>/<int:country_id>/', views.remove_country, name="delete_contact_county"),
    path('remove/city/<int:contact_id>/<int:city_id>/', views.remove_city, name="delete_contact_city"),
    path('remove/address/<int:contact_id>/<int:address_id>/', views.remove_address, name="delete_contact_address"),

    path('add-contact/',views.add_contact_view,name='add_contact'),
    path('add/phone/<int:contact_id>/', views.add_phone, name="add_contact_phone"),
    path('add/country/<int:contact_id>/', views.add_country, name="add_contact_country"),
    path('add/city/<int:contact_id>/', views.add_city, name="add_contact_city"),
    path('add/address/<int:contact_id>/', views.add_address, name="add_contact_address"),

    path('modify/<int:contact_id>/',views.modify_contact_view,name="modify_contact"),
    path('modify/name/<int:contact_id>/', views.modify_contact_name, name="modify_contact_name"),
    path('modify/email/<int:contact_id>/', views.modify_contact_email, name="modify_contact_email"),
    path('modify/phone/<int:contact_id>/<int:phone_id>', views.modify_contact_phone, name="modify_contact_phone"),
    path('modify/country/<int:contact_id>/<int:country_id>', views.modify_contact_country, name="modify_contact_country"),
    path('modify/city/<int:contact_id>/<int:city_id>', views.modify_contact_city, name="modify_contact_city"),
    path('modify/address/<int:contact_id>/<int:address_id>', views.modify_contact_address, name="modify_contact_address"),
    path('modify/avatar/<int:contact_id>/', views.modify_contact_avatar, name="modify_contact_avatar"),

    path('search/by-info/',views.search_by_info,name='search_by_info'),
    path('search/by-date/', views.search_date, name='search_date'),

    path('api/',include(router.urls)),
    # path('api-auth/',include('rest_framework.urls',namespace='rest_framework'))

    # path('api/contacts/',views.contact_api_list),
    # path('api/contacts/<int:id>/',views.contact_api_detail)

    # path('api/contacts/',views.ContactApiList.as_view()),
    # path('api/contacts/<int:id>/',views.ContactApiDetail.as_view())
]

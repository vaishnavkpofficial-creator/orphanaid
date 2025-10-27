"""orphanaid URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('loginget/',views.loginget),
    path('logout_get/',views.logout_get),

    path('changepassword_get/',views.changepassword_get),
    path('changepassword_post/',views.changepassword_post),

    path('index/',views.index),
    path('adminhome/',views.adminhome),
    path('loginpost/',views.loginpost),



    path('addorphanage/',views.addorphanage),
    path('addorphanage_post/',views.addorphanage_post),
    path('vieworphanages/',views.vieworphanages),
    path('orphanagehome/',views.orphanagehome),
    path('editorphanage/<id>',views.editorphanage),
    path('editorphanage_post/',views.editorphanage_post),
    path('deleteorphange/<id>',views.deleteorphange),
    path('viewmembersadmin/',views.viewmembersadmin),

 # --------------------------------------------------------------------------------------------

    path('addmembersget/',views.addmembersget),
    path('addmembers_post/',views.addmembers_post),
    path('viewmembers/',views.viewmembers),
    path('editomembers/<id>',views.editomembers),
    path('editmembers_post/',views.editmembers_post),
    path('deletemembers/<id>',views.deletemembers),
    path('viewprofile/',views.viewprofile),
    path('categoriesget/',views.categoriesget),
    path('categories_post/',views.categories_post),
    path('viewcategories/',views.viewcategories),
    path('deletecategories/<id>',views.deletecategories),
    path('editcategory/<id>',views.editcategory),
    path('editcategories_post/',views.editcategories_post),

    # -------------------------------------------------------------------------------------------
    path('donorhome/', views.donorhome),
    path('donor_registration/', views.donor_registration),
    path('donor_view_profile/', views.donor_view_profile),
    path('donor_registration_post/', views.donor_registration_post),
    path('view_donors/', views.view_donors),
    path('approvedonors/<id>', views.approvedonors),
    path('rejecteddonors/<id>', views.rejecteddonors),
    path('approved_donors_get/', views.approved_donors_get),
    path('rejected_donors_get/', views.rejected_donors_get),
    path('donorvieworphanages/', views.donorvieworphanages),
    path('donorviewprofile/', views.donorviewprofile),
    path('donor_view_members/<id>', views.donor_view_members),
    path('editdonor/<id>', views.editdonor),
    path('donor_editprofile_post/', views.donor_editprofile_post),
    path('view_categories/', views.view_categories),
    path('donate_categoriesget/', views.donate_categoriesget),
    path('donate_categories_post/', views.donate_categories_post),
    path('donor_view_request/', views.donor_view_request),
    path('orphanage_view_request/', views.orphanage_view_request),
    path('approverequest/<id>', views.approverequest),
    path('rejectedrequest/<id>', views.rejectedrequest),
    path('approved_request_get/', views.approved_request_get),
    path('rejected_request_get/', views.rejected_request_get),
    path('orphanage_complaint/', views.orphanage_complaint),
    path('complaint_post/', views.complaint_post),
    path('admin_view_complaint/', views.admin_view_complaint),
    path('admin_reply_complaint_get/<id>', views.admin_reply_complaint_get),
    path('admin_reply_complaint_post/', views.admin_reply_complaint_post),
    path('orphanage_view_reply/', views.orphanage_view_reply),
    path('orphanage_send_feedback_get/', views.orphanage_send_feedback_get),
    path('orphanage_send_feedback_post/', views.orphanage_send_feedback_post),
    path('admin_view_feedback/', views.admin_view_feedback),
    path('forgottpassword/', views.forgottpassword),
    path('forgottpassword_post/', views.forgottpassword_post),
    path('index_get/', views.index_get),
    path('index2_get/', views.index2_get),
    path('view_reports/', views.view_reports),

]

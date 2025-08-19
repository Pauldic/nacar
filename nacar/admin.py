# nacar/admin.py
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.utils.translation import gettext_lazy as _
from common.djangoapps.student.roles import CourseCreatorRole

User = get_user_model()

def assign_course_creator(modeladmin, request, queryset):
    """Give selected users the global Studio course-creation permission."""
    role = CourseCreatorRole()
    role.add_users(list(queryset))  # idempotent
    modeladmin.message_user(
        request,
        _("Assigned Course Creator to %(count)d user(s).") % {"count": queryset.count()},
        level="success",
    )

assign_course_creator.short_description = _("Assign Course Creator")

# Replace the default User admin to add our action
try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    actions = (assign_course_creator,) + tuple(getattr(DjangoUserAdmin, "actions", []) or ())

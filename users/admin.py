from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role')


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ('project', 'freelancer', 'proposed_budget', 'proposed_deadline')


@admin.register(Project)
class ProjectAdmin(TranslationAdmin):
    list_display = ('title', 'name', 'status', 'client')

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    list_display = ('category_name',)


@admin.register(Skill)
class SkillAdmin(TranslationAdmin):
    list_display = ('skill_name',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('project', 'reviewer', 'target', 'rating', 'created_at')

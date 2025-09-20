from modeltranslation.translator import TranslationOptions, register
from .models import Category, Project, Skill, Review


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(Project)
class ProjectTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)


@register(Skill)
class SkillTranslationOptions(TranslationOptions):
    fields = ('skill_name',)

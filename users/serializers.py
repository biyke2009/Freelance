from rest_framework import serializers
from .models import *

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = '__all__'

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields='__all__'

class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields=['id','username','first_name',
                'last_name','email','role','bio',
                'avatar','skills','social_links']

class UserDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = [
            'first_name', 'last_name',
            'id', 'username', 'email',
            'role', 'bio', 'avatar',
            'skills', 'social_links',
        ]
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProjectListSerializer(serializers.ModelSerializer):
    client = UserSimpleSerializer(read_only=True)
    category = CategorySerializer(read_only=True)

    class Meta:
        model=Project
        fields=['id', 'project_name', 'budget', 'status', 'category', 'client']

class ProjectDetailSerializer(serializers.Serializer):
    client = UserSimpleSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    skills_required = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [ 'id', 'project_name', 'description', 'budget','deadline', 'status', 'category',
                   'skills_required', 'client','created_at',]


class OfferSerializer(serializers.ModelSerializer):
    freelancer = UserSimpleSerializer(read_only=True)

    class Meta:
        model=Offer
        fields='__all__'

class ReviewSerializer(serializers.ModelSerializer):
    reviewer = UserSimpleSerializer(read_only=True)
    target = UserSimpleSerializer(read_only=True)

    class Meta:
        model=Review
        fields='__all__'
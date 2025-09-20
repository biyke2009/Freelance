from django.db import models
from django.contrib.auth.models import AbstractUser


class Skill(models.Model):
    skill_name = models.CharField(max_length=255)

    def __str__(self):
        return self.skill_name

class UserProfile (AbstractUser):

    ROLE_CHOICES=(' admin','Admin',
                  ' client','Client',
                  'freelancer','Freelance'),
    role = models.CharField(max_length=100)
    bio=models.TextField(blank=True,null=True)
    avatar=models.ImageField(upload_to='avatars/',blank=True,null=True)
    skills=models.ManyToManyField('Skill',blank=True)
    social_links=models.JSONField(blank=True,null=True)


    def __str__(self):
        return f'{self.username}'

class Category(models.Model):
    category_name=models.CharField(max_length=100,unique=True)

    def __str__(self):
        return self.category_name

class Project(models.Model):
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    name= models.CharField(max_length=100)
    title=models.CharField(max_length=100,unique=True)
    description=models.TextField()
    budget=models.DateTimeField()
    deadline=models.DateField()
    category= models.ForeignKey('Category',on_delete=models.CASCADE,related_name='category')
    skills_required= models.ManyToManyField('Skill', blank=True, related_name='project')
    client = models.ForeignKey('users.UserProfile', on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)

    status= models.CharField(max_length=100,choices=STATUS_CHOICES,default='open')

    def __str__(self):
        return f'{self.title}-{self.status}-{self.name}'

class Offer(models.Model):
    project=models.ForeignKey('Project',on_delete=models.CASCADE,related_name='project_name')
    freelancer=models.ForeignKey('UserProfile',on_delete=models.CASCADE,related_name='user')
    message=models.TextField(blank=True)
    proposed_budget=models.DecimalField(max_digits=10,decimal_places=2)
    proposed_deadline=models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def  __str__(self):
        return f'{self.freelancer}-{self.project}'

class Review(models.Model):
    project=models.ForeignKey('Project',on_delete=models.CASCADE,related_name='reviews')
    reviewer=models.ForeignKey('UserProfile',on_delete=models.CASCADE,related_name='review_written')
    target=models.ForeignKey('UserProfile',on_delete=models.CASCADE,related_name='review_recevied')
    rating=models.PositiveSmallIntegerField()
    comment=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.comment



from django.contrib import admin
from .models import (
    UserProfile,
    Category,
    Task,
    Achievement,
    UserAchievement,
    Reward
)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "level", "xp", "coins", "created_at")
    search_fields = ("user__username",)
    list_filter = ("level",)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "color", "created_at")
    search_fields = ("name", "user__username")

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "user",
        "category",
        "difficulty",
        "status",
        "xp_reward",
        "deadline"
    )
    list_filter = ("status", "difficulty", "category")
    search_fields = ("title", "description", "user__username")
    ordering = ("-created_at",)


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "code",
        "condition_type",
        "condition_value",
        "xp_reward",
        "coins_reward"
    )
    search_fields = ("title", "code")


@admin.register(UserAchievement)
class UserAchievementAdmin(admin.ModelAdmin):
    list_display = ("user", "achievement", "unlocked_at")
    list_filter = ("achievement",)
    search_fields = ("user__username", "achievement__title")


@admin.register(Reward)
class RewardAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "price", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "user__username")
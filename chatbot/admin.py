from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import FAQ, ChatHistory


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'category')
    list_filter = ('category',)
    search_fields = ('question', 'answer', 'keywords')


@admin.register(ChatHistory)
class ChatHistoryAdmin(admin.ModelAdmin):
    list_display = ('user_message', 'created_at')
    search_fields = ('user_message',)
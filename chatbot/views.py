from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
# Create your views here.
import re

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_protect

from .models import FAQ, ChatHistory

@ensure_csrf_cookie
def home(request):
    return render(request, 'chatbot/index.html')
def home(request):
    return render(request, 'chatbot/index.html')


def normalize(text):
    return re.sub(r'[^a-z0-9\s]', '', text.lower()).strip()


@require_POST
@csrf_protect
def chatbot_response(request):

    message = request.POST.get('message', '').strip()

    if not message:
        return JsonResponse({
            'response': 'Please enter your question.'
        }, status=400)

    if len(message) > 1000:
        return JsonResponse({
            'response': 'Please ask a shorter question.'
        }, status=400)

    user_message = normalize(message)

    faqs = FAQ.objects.all()

    best_answer = None
    best_score = 0

    for faq in faqs:

        question = normalize(faq.question)

        keywords = [
            normalize(word)
            for word in faq.keywords.split(',')
            if word.strip()
        ]

        score = 0

        if question and question in user_message:
            score += 10

        for word in keywords:
            if word and word in user_message:
                score += 3

        for word in question.split():
            if len(word) > 2 and word in user_message:
                score += 1

        if score > best_score:
            best_score = score
            best_answer = faq.answer

    if best_answer and best_score >= 3:
        response = best_answer
    else:
        response = (
            "Sorry, I couldn't find an exact answer. "
            "Please contact Sharnbasva University at "
            "9187650044 or info@suk.edu.in."
        )

    ChatHistory.objects.create(
        user_message=message,
        bot_response=response
    )

    return JsonResponse({
        'response': response
    })
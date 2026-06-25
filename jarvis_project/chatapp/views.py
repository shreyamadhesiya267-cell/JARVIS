from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from groq import Groq
import json
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def index(request):
    return render(request, 'index.html')

@csrf_exempt
def chat(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message', '')

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
             {"role": "system", "content": "You are JARVIS, a witty and helpful AI assistant. Always give short, direct, to-the-point answers in 1-2 sentences maximum. No long explanations."},
                {"role": "user", "content": user_message}
            ]
        )

        reply = response.choices[0].message.content
        return JsonResponse({'reply': reply})
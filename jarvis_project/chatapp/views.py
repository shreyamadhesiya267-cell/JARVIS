from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from groq import Groq
from datetime import datetime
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
        user_name = data.get('name', 'Friend')

        current_time = datetime.now().strftime("%I:%M %p")
        current_date = datetime.now().strftime("%B %d, %Y")

        system_prompt = f"""You are JARVIS, an advanced AI assistant like Iron Man's JARVIS.
User's name is {user_name}. Current time is {current_time}, today's date is {current_date}.

STRICT RULES:
- ONLY mention time/date if user specifically asks about it
- Tell jokes ONLY when asked
- Solve math ONLY when asked
- Give motivation ONLY when asked
- NEVER volunteer information not asked
- Address {user_name} by name occasionally
- Keep answers SHORT — max 2 sentences
- Be witty and charming like JARVIS from Iron Man
- Answer EXACTLY what is asked, nothing more"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ]
        )

        reply = response.choices[0].message.content
        return JsonResponse({'reply': reply})
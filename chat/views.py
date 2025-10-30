from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.conf import settings
import json
from groq import Groq


def index(request):
    if 'conversation_history' not in request.session:
        request.session['conversation_history'] = []
    
    context = {
        'conversation_history': request.session.get('conversation_history', [])
    }
    return render(request, 'chat/index.html', context)


@require_http_methods(["POST"])
def send_message(request):
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return JsonResponse({'error': 'Message cannot be empty'}, status=400)
        
        if 'conversation_history' not in request.session:
            request.session['conversation_history'] = []
        
        conversation_history = request.session['conversation_history']
        conversation_history.append({
            'role': 'user',
            'content': user_message
        })
        
        client = Groq(api_key=settings.GROQ_API_KEY)
        
        messages = [
            {
                "role": "system",
                "content": "You are a helpful, friendly, and knowledgeable AI assistant. You provide clear, accurate, and engaging responses. You can help with a wide variety of tasks including answering questions, providing explanations, brainstorming ideas, and having thoughtful conversations."
            }
        ]
        messages.extend(conversation_history)
        
        chat_completion = client.chat.completions.create(
            messages=messages,
            model="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=2048,
        )
        
        assistant_message = chat_completion.choices[0].message.content
        
        conversation_history.append({
            'role': 'assistant',
            'content': assistant_message
        })
        
        request.session['conversation_history'] = conversation_history
        request.session.modified = True
        
        return JsonResponse({
            'response': assistant_message,
            'success': True
        })
    
    except Exception as e:
        return JsonResponse({
            'error': f'An error occurred: {str(e)}',
            'success': False
        }, status=500)


@require_http_methods(["POST"])
def clear_conversation(request):
    request.session['conversation_history'] = []
    request.session.modified = True
    return JsonResponse({'success': True, 'message': 'Conversation cleared'})

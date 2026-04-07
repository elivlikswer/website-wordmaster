from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
import json
from .models import UserProgress, WordCard

@login_required
@require_POST
@csrf_exempt
def mark_word(request):
    data = json.loads(request.body)
    word_card_id = data.get('word_card_id')
    is_known = data.get('is_known', False)
    try:
        word_card = WordCard.objects.get(id=word_card_id)
        progress, created = UserProgress.objects.get_or_create(
            user=request.user,
            word_card=word_card
        )
        progress.is_known = is_known
        progress.save()
        return JsonResponse({'status': 'ok'})
    except WordCard.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Word not found'}, status=404)
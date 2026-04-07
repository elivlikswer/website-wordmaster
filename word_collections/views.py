import json
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.serializers.json import DjangoJSONEncoder
from .models import Collection
from word_cards.models import WordCard, UserProgress


def welcome(request):
    """Приветственная страница для неавторизованных"""
    return render(request, 'word_collections/welcome.html')


@login_required
def collections_list(request):
    """Главная страница: список коллекций, релевантных интересам пользователя"""
    user_interests = request.user.profile.interests.all()

    collections = Collection.objects.filter(
        cards__interests__in=user_interests
    ).distinct()

    return render(request, 'word_collections/collections_list.html', {
        'collections': collections
    })


@login_required
def collection_detail(request, collection_id):
    """
    Страница тренировки для конкретной коллекции.
    Показывает только карточки, соответствующие интересам пользователя,
    и исключает уже выученные слова.
    """
    collection = get_object_or_404(Collection, id=collection_id)


    user_interests = request.user.profile.interests.all()


    all_cards = WordCard.objects.filter(
        collection=collection,
        interests__in=user_interests
    ).distinct()

    known_ids = UserProgress.objects.filter(
        user=request.user,
        is_known=True
    ).values_list('word_card_id', flat=True)


    cards = all_cards.exclude(id__in=known_ids)


    cards_json = json.dumps(
        list(cards.values('id', 'word', 'translation', 'context')),
        cls=DjangoJSONEncoder
    )

    return render(request, 'word_collections/collection_detail.html', {
        'collection': collection,
        'cards': cards,
        'cards_json': cards_json,
    })
from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseForbidden
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
import json

from .models import Livro, UserBook


def swipe(request):
	livros = Livro.objects.all()
	return render(request, 'books/swipe.html', {'livros': livros})


from django.contrib.auth.decorators import login_required


@login_required
def my_books(request):
	# Get all user-book relations for this user
	user_books = UserBook.objects.filter(user=request.user).select_related('livro')

	liked = [ub.livro for ub in user_books if ub.liked]
	saved = [ub.livro for ub in user_books if ub.saved and not ub.liked]

	context = {
		'liked': liked,
		'saved': saved,
		'total_evaluated': user_books.count(),
	}
	return render(request, 'books/my_books.html', context)


def detail(request, pk):
	context = {'pk': pk}
	return render(request, 'books/detail.html', context)


@login_required
def recommend(request):
	from collections import Counter

	liked_qs = UserBook.objects.filter(user=request.user, liked=True).select_related('livro')
	categories = [ub.livro.categoria for ub in liked_qs if ub.livro.categoria]

	excluded_ids = UserBook.objects.filter(user=request.user).values_list('livro_id', flat=True)

	if categories:
		most_common = Counter(categories).most_common(1)[0][0]
		candidate = Livro.objects.filter(categoria=most_common).exclude(pk__in=excluded_ids).first()
		if candidate:
			return render(request, 'books/recommend.html', {'livro': candidate})

	candidate = Livro.objects.exclude(pk__in=excluded_ids).first()
	if candidate:
		return render(request, 'books/recommend.html', {'livro': candidate})

	# If we reach this point the user has evaluated (liked/disliked) all books.
	# Fallback: recommend the most recently liked book (if any) so the user still
	# sees a meaningful suggestion instead of an empty page.
	liked_latest = UserBook.objects.filter(user=request.user, liked=True).select_related('livro').order_by('-created_at').first()
	if liked_latest:
		return render(request, 'books/recommend.html', {
			'livro': liked_latest.livro,
			'message': 'Você já avaliou todos os livros. Aqui está um dos que você gostou.'
		})

	# No liked books either — show a friendly message suggesting more activity.
	return render(request, 'books/recommend.html', {
		'livro': None,
		'message': 'Nenhuma recomendação disponível no momento. Experimente curtir mais livros para receber recomendações.'
	})


@login_required
@require_POST
def choice(request):
	try:
		data = json.loads(request.body.decode('utf-8'))
	except Exception:
		return HttpResponseBadRequest('Invalid JSON')

	livro_id = data.get('livro_id')
	action = data.get('action')
	if not livro_id or action not in ('like', 'dislike', 'save'):
		return HttpResponseBadRequest('Missing or invalid parameters')

	livro = get_object_or_404(Livro, pk=livro_id)

	liked = (action == 'like')
	saved = (action == 'save')

	obj, created = UserBook.objects.update_or_create(
		user=request.user,
		livro=livro,
		defaults={'liked': liked, 'saved': saved}
	)

	return JsonResponse({'status': 'ok', 'liked': obj.liked, 'saved': obj.saved})

from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model, authenticate, login
from django.contrib import messages

User = get_user_model()


def home(request):
	return render(request, 'home.html')


def about(request):
	return render(request, 'about.html')


def terms(request):
	return render(request, 'terms.html')


def privacy(request):
	return render(request, 'privacy.html')


def account(request):
	return render(request, 'account.html')


def signup(request):
	"""Handle user registration with automatic login on success."""
	if request.method == 'POST':
		username = request.POST.get('username', '').strip()
		email = request.POST.get('email', '').strip()
		password = request.POST.get('password', '').strip()
		password_confirm = request.POST.get('password_confirm', '').strip()

		# Validations
		errors = []
		if not username:
			errors.append('Usuário é obrigatório.')
		elif len(username) < 3:
			errors.append('Usuário deve ter pelo menos 3 caracteres.')
		elif User.objects.filter(username=username).exists():
			errors.append('Este usuário já está registrado.')

		if not email:
			errors.append('Email é obrigatório.')
		elif User.objects.filter(email=email).exists():
			errors.append('Este email já está registrado.')

		if not password:
			errors.append('Senha é obrigatória.')
		elif len(password) < 6:
			errors.append('Senha deve ter pelo menos 6 caracteres.')
		elif password != password_confirm:
			errors.append('As senhas não coincidem.')

		if errors:
			for error in errors:
				messages.error(request, error)
			return render(request, 'signup.html', {'username': username, 'email': email})

		# Create user
		try:
			user = User.objects.create_user(username=username, email=email, password=password)
			# Auto login after signup
			authenticated_user = authenticate(request, username=username, password=password)
			if authenticated_user:
				login(request, authenticated_user)
				messages.success(request, f'Bem-vindo, {username}! Você foi automaticamente logado.')
				return redirect('home')
			else:
				messages.info(request, 'Cadastro realizado com sucesso. Por favor, faça login.')
				return redirect('login')
		except Exception as e:
			messages.error(request, f'Erro ao criar usuário: {str(e)}')
			return render(request, 'signup.html', {'username': username, 'email': email})

	return render(request, 'signup.html')

from django.contrib import admin
from .models import Livro


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
	list_display = ('titulo', 'autor', 'ano_publicacao', 'categoria')
	search_fields = ('titulo', 'autor', 'categoria')
	readonly_fields = ('titulo', 'autor', 'ano_publicacao', 'categoria')

	def has_add_permission(self, request):
		# This model maps to an external table (managed=False). Prevent adding via admin.
		return False

	def has_delete_permission(self, request, obj=None):
		# Prevent deletion from admin for unmanaged table.
		return False

from .models import UserBook


@admin.register(UserBook)
class UserBookAdmin(admin.ModelAdmin):
	list_display = ('user', 'livro', 'liked', 'saved', 'created_at')
	list_filter = ('liked', 'saved')
	search_fields = ('user__username', 'livro__titulo')
	readonly_fields = ('created_at',)
	raw_id_fields = ('user', 'livro')

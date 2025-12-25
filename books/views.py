from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from supabase import create_client, Client
import os

supabase = create_client(
    os.getenv('SUPABASE_URL'),
    os.getenv('SUPABASE_ANON_KEY')
)

def index(request):
    return render(request, 'books/index.html')

@csrf_exempt
@require_http_methods(["GET"])
def get_books(request):
    try:
        response = supabase.table('books').select('*').order('created_at', desc=True).execute()
        return JsonResponse({'success': True, 'books': response.data})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def create_book(request):
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        pages = data.get('pages', 0)
        
        if not name:
            return JsonResponse({'success': False, 'error': 'Book name is required'}, status=400)
        
        if not pages or int(pages) <= 0:
            return JsonResponse({'success': False, 'error': 'Valid page count is required'}, status=400)
        
        response = supabase.table('books').insert([{'name': name, 'pages': int(pages)}]).execute()
        
        if response.data:
            return JsonResponse({
                'success': True, 
                'message': 'Book added successfully!',
                'book': response.data[0]
            })
        else:
            return JsonResponse({'success': False, 'error': 'Failed to create book'}, status=500)
            
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["PUT"])
def update_book(request, book_id):
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        pages = data.get('pages', 0)
        
        if not name:
            return JsonResponse({'success': False, 'error': 'Book name is required'}, status=400)
        
        if not pages or int(pages) <= 0:
            return JsonResponse({'success': False, 'error': 'Valid page count is required'}, status=400)
        
        response = supabase.table('books').update({
            'name': name,
            'pages': int(pages)
        }).eq('id', book_id).execute()
        
        if response.data:
            return JsonResponse({
                'success': True, 
                'message': 'Book updated successfully!',
                'book': response.data[0]
            })
        else:
            return JsonResponse({'success': False, 'error': 'Book not found'}, status=404)
            
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_book(request, book_id):
    try:
        response = supabase.table('books').delete().eq('id', book_id).execute()
        
        if response.data:
            return JsonResponse({
                'success': True, 
                'message': 'Book deleted successfully!'
            })
        else:
            return JsonResponse({'success': False, 'error': 'Book not found'}, status=404)
            
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)
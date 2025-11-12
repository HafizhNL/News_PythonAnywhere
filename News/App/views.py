from django.shortcuts import render
from rest_framework import viewsets, filters
from .models import Berita, Komentar
from .serializer import Berita_Serializer, Komentar_Serializer
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("Welcome to the News App")

class Komentar_ViewSet(viewsets.ModelViewSet):
    serializer_class = Komentar_Serializer

    def get_queryset(self):
        """Return comments optionally filtered by berita id via ?berita=<id>.

        This lets the frontend request only the comments for a specific article:
        /api/komentar/?berita=123
        """
        qs = Komentar.objects.all().order_by('tanggal_komentar')
        berita_id = self.request.query_params.get('berita', None)
        if berita_id:
            try:
                berita_id = int(berita_id)
                qs = qs.filter(berita__id=berita_id)
            except (TypeError, ValueError):
                return Komentar.objects.none()
        return qs


class Berita_ViewSet(viewsets.ModelViewSet):
    queryset = Berita.objects.all()
    serializer_class = Berita_Serializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['judul', 'isi_berita']

def Berita_ListView(request):
    return render(request, 'dashboard.html')

def Berita_DetailView(request, berita_id):
    berita = Berita.objects.get(id=berita_id)
    komentar = Komentar.objects.filter(berita=berita)
    context = {
        'berita': berita,
        'komentar': komentar
    }
    return render(request, 'berita_detail.html', context)

    










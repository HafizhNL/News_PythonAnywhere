from rest_framework import serializers
from .models import Berita, Komentar

class Berita_Serializer(serializers.ModelSerializer):
    class Meta:
        model = Berita
        fields = ['id', 'judul', 'tanggal_berita', 'isi_berita', 'gambar']


class Komentar_Serializer(serializers.ModelSerializer):
    berita = Berita_Serializer(read_only=True)
    berita_id = serializers.PrimaryKeyRelatedField(queryset=Berita.objects.all(), write_only=True, source='berita')

    class Meta:
        model = Komentar
        fields = ['id', 'berita', 'berita_id', 'nama', 'tanggal_komentar', 'isi_komentar']
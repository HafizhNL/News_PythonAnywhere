from django.db import models

# Create your models here.
class Berita(models.Model):
    judul = models.CharField(max_length=200)
    tanggal_berita = models.DateField(auto_now_add=True)
    isi_berita = models.TextField()
    gambar = models.ImageField(upload_to='images/', null=True, blank=True)

    def __str__(self):
        return self.judul

class Komentar(models.Model):
    berita = models.ForeignKey(Berita, on_delete=models.CASCADE, related_name='komentar')
    nama = models.CharField(max_length=100)
    tanggal_komentar = models.DateTimeField(auto_now_add=True)
    isi_komentar = models.TextField()

    def __str__(self):
        return f'Komentar oleh {self.nama} pada {self.berita.judul}'



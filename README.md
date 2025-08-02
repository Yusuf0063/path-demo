# SimpleFileViewer - Path Traversal Zafiyeti Örneği

## Uygulama Hakkında

SimpleFileViewer, kullanıcıların kütüphanedeki e-kitapları görüntülemesine olanak tanıyan bir web uygulamasıdır. Ancak, zafiyetli modda çalıştırıldığında Path Traversal zafiyetine sahiptir.

## Path Traversal Zafiyeti

Path Traversal, bir uygulamanın kullanıcı girdisini yeterince doğrulamaması nedeniyle, saldırganın dosya sisteminde istenmeyen dosyalara erişmesine olanak tanır. Bu uygulamada, zafiyetli modda dosya adı doğrudan `os.path.join` ile birleştirilir ve kontrol edilmez.

### İstismar Örneği

1. Uygulamayı çalıştırın: `python app.py`
2. Tarayıcıda `http://localhost:5000` adresine gidin.
3. Formda, "Zafiyetli Mod" seçiliyken aşağıdaki gibi bir dosya adı girin:
4. Sunucu, Linux sistemlerinde `/etc/passwd` dosyasını döndürebilir (eğer erişim yetkisi varsa).

### Güvenli Mod

Güvenli modda, uygulama:

- Dosya adında `../` veya mutlak yolları engeller.
- Dosyanın yalnızca `books/` dizininde olduğunu doğrular.

## Güvenlik Önerileri

- Kullanıcı girdisini doğrulayın.
- Dosya yollarını mutlak yola çevirin ve yalnızca izin verilen dizinlerde çalıştığından emin olun.
- Hassas dosyalara erişimi kısıtlayın.

## Test Adımları

1. `books/` dizininde `sample_book.pdf` oluşturun.
2. Uygulamayı çalıştırın: `python app.py`
3. Tarayıcıda formu kullanarak:

- Normal bir dosya adı girin: `sample_book.pdf`
- Zafiyetli modda istismar deneyin: `../../etc/passwd`
- Güvenli modda aynı istismarı deneyin ve engellendiğini görün.

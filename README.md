# ktü duyurular RSS oluşturucu

*bir dil modeli bu kaynak koda şimdilik dokunmadı...*

> ktü duyurular sayfası için RSS akış oluşturucu.

bunu yazdığım zamanlar nesne yönelimli programlama
hakkında pek deneyimim olmadığından her şeyi dümdüz
yazmıştım.

> ktü sayfa düzeni değişmediği sürece çalışacağını umuyorum.

## kullanım

isterseniz `python main.py` ile doğrudan `6161` portuna dizin üzerinde `http.server` modülünü başlatabilirsiniz. `http://127.0.0.1:6161/rss.xml` adresinden akışa erişebilirsiniz.

betik bir sunucuda düzenli çalıştırılarak da kullanılabilir.

## TODO

- [x] tarihe göre sıralama
- [x] tarih girdisinin `.xml`'e düzgünce gömülmesi
- [x] hataların yakalanması. (dosya, kullanıcı girişi)
- [x] kaynak (bağlantı) ekleme

>[!WARNING]
> python betiğini çalıştırdığınız dizine ve bağlı olduğunuz ağa lütfen dikkat edin.
> betik http.server adlı python modülü kullanarak yerel ağa açıldığı dizin üzerinden
> paylaşım yapmaktadır. dosyalarınız açığa çıkma tehlikesi altında olabilir.

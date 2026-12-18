#            DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE
#                    Version 2, December 2004
#
# Copyleft (ↄ) 2025 ahmet emin <miv403@duck.com>
#
# Everyone is permitted to copy and distribute verbatim or modified
# copies of this license document, and changing it is allowed as long
# as the name is changed.
#
#            DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE
#   TERMS AND CONDITIONS FOR COPYING, DISTRIBUTION AND MODIFICATION
#
#  0. You just DO WHAT THE FUCK YOU WANT TO.

from ktuRSS import KtuRSS

urlList = ["https://www.ktu.edu.tr/tr/duyurular",
           "https://ktu.edu.tr/bilgisayar/duyurular",
           "https://ktu.edu.tr/eee/duyurular",
           "https://ktu.edu.tr/endustri/duyurular",
           "https://ktu.edu.tr/harita/duyurular",
           "https://ktu.edu.tr/insaat/duyurular",
           "https://ktu.edu.tr/makina/duyurular",
           "https://ktu.edu.tr/yazilim/duyurular",
           "https://ktu.edu.tr/yapayzeka/duyurular",
           ]
baseURL = 'https://ktu.edu.tr'

def main():
    for p in range(len(urlList)):
        print(f"[{p}] > {urlList[p]}")
    print(f"[9] > Diğer")
    print(f"ana makine konumu: {baseURL}")
    option = int(input("kaynak seçin: "))

    if option == 9:
        url = baseURL+ "/" + input("Bölüm adını girin: ") + "/duyurular"
    else:
        url = urlList[option]

    ktuRSS = KtuRSS(url)

    ktuRSS.start()
    ktuRSS.serve()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Çıkılıyor...")



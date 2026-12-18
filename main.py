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


from bs4 import BeautifulSoup
from datetime import date, datetime, time, timedelta, timezone
import xmltodict
import requests
import subprocess

# datetimeNowFormatted = datetime.now().strftime("%Y-%m-%d %H:%M")
#
# <lastBuildDate>Sat, 13 Dec 2003 18:30:02 GMT</lastBuildDate>
datetimeNowFormatted = datetime.now().strftime("%a %d %b %Y %H:%M:%S GMT")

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

AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

class KtuRSS:
    def __init__(self, url) -> None:
        self.url      = url
        self.baseURL  = baseURL

        try:
            self.fileName = self.pageDownload(url=self.url)
        except Exception as e:
            print("girdiğiniz bolum/sayfa adı hatalı.")
            print(f"{e}")
            print("örn. muhendislik, maden, jeofizik")

        self.pageSoup = self.makeSoup(fileName=self.fileName)


    def scrapePage(self):
        linkClass          = "col-12 col-sm-12 col-md-12 col-lg-4 d1 rounded"
        aC_col12           = self.scrapeTagClass('a', linkClass) #LINKS
        hrefList           = self.listMake(aC_col12,'href')

        h3C_dh3            = self.scrapeTagClass('h3', 'dh3') #DAY
        dayList            = self.listMake(h3C_dh3)

        pC_dp1             = self.scrapeTagClass('p', 'dp1') #MONTH
        monthList          = self.listMake(pC_dp1, convertMonths=True)

        pC_dh3             = self.scrapeTagClass('p', 'dh3') #YEAR
        yearList           = self.listMake(pC_dh3)

        divC_dp2           = self.scrapeTagClass('div', 'dp2') #CONTEXT
        contextList        = self.listMake(divC_dp2,'context')

        pC_dp3             = self.scrapeTagClass('p', 'dp3') #DEPARTMENT
        departmentList     = self.listMake(pC_dp3) 

        ######################  database #######################
        ######################   build   #######################

        self.database = self.dictBuild(contextList=contextList,
                                       hrefList=hrefList,
                                       departmentList=departmentList,
                                       yearList=yearList,
                                       monthList=monthList,
                                       dayList=dayList)

    def start(self):
        self.scrapePage()

        ######################  output ##########################
        ######################  phase  ##########################

        self.outputBuild()
        self.serve()

    def serve(self):

        ###################### to the net ######################

        # python http.server modülü çalıştırılıyor.

        print(f"\n\t{self.url}\n\tsayfası kazınıyor.")
        print("\n\thttp://0.0.0.0:6161/rss.xml\n\tşu an ^^^ üzerinden erişilebilir\n\n")
        subprocess.run(["python", "-m","http.server","6161"]) 

        ########################################################

    def pageDownload(self, url):
        temp = url.split('/')
        fileName = f"{temp[2]}-{temp[3]}.html"
        response = requests.get(url)
        html_content = response.text
        with open(fileName, "wb") as file:
            file.write(html_content.encode("utf-8"))
        file.close()
        return fileName

    def makeSoup(self, fileName):
        with open(fileName,'r', encoding='utf-8') as file:
            output = BeautifulSoup(file, 'html.parser')
        file.close()
        return output

    def listMake(self, listIn, case=None, convertMonths=False):

        # alınan soup nesneleri bir liste biçiminde olduğundan
        # her listeden gerekli veriyi .get ya da .get_text
        # yardımıyla çıkarıp ilgili listeye iliştiriyoruz.

        outputList = []

        if case == 'href':
            for item in listIn:
                outputList.append(item.get('href'))

        elif case == 'context':
            for item in listIn:
                context = item.get_text()
                context = context.split("\n")
                context = context[0]
                outputList.append(context)

        elif convertMonths: # aylar listesi verilmişse
            # output sayacı artırılarak her bir aya uygun olan
            # sayısal karşılık bulunuyor.
            for item in listIn:
                monthName = item.get_text().strip()
                output = 1
                for i in AYLAR:
                    # aslen ayları sayısal karşılıklarına çeviriyor.
                    if monthName == i:
                        break
                    else:
                        output += 1
                if output < 10:
                    output = '0' + str(output)
                outputList.append(output)

        else:
            for item in listIn:
                outputList.append(item.get_text())
        return outputList

    def dictBuild(self,
                  contextList=[],
                  hrefList=[],
                  departmentList=[],
                  yearList=[],
                  monthList=[],
                  dayList=[]):

        # xmltodict adlı kütüphanenin anlayabileceği biçime getirmek için
        # tüm çıkarılan veriler sözlük biçimine getirildikten sonra
        # database listesine iliştiriliyor.

        output = []
        length = len(contextList)
        self.itemCount = length # debug

        for index in range(length):

            year        = int(yearList[index])
            month       = int(monthList[index])
            day         = int(dayList[index])
            iso_time    = "14:30:00"
            gmt_plus_3  = timezone(timedelta(hours=3))
            parsed_time = time.fromisoformat(iso_time)
            pubDate = datetime.combine(
                date(year, month, day),
                parsed_time,
                tzinfo=gmt_plus_3,
            ).strftime("%a %d %b %Y %H:%M:%S GMT")

            item = { 'item': {
                    #'id': index, #id
                    'title': contextList[index], #context
                    'link': f"{self.baseURL}{hrefList[index]}", #link
                  # 'pubDate': f'{yearList[index]}-{monthList[index]}-{dayList[index]}', #date
                    'pubDate': f'{pubDate}', #date
                    'description': departmentList[index], #department
                    }
            }
            output.append(item)
        return output

    def outputBuild(self):

        # burada yapılanı anlatması zor.
        # xmltodict her zaman başa startOfFile'a benzer
        # bir satır koyuyor. ama bizim ihtiyacımız olan başka bir şey.
        # bundan dolayı xmltodict ile gerekli biçimlendirme
        # yapıldıktan sonra istemediğimiz satırı çıkarıp istediğimizi ekliyoruz.
        # bir çözüm bulamadığımdan böyle kullanmak zorunda kaldım.
        # rss çıktı için gerekli kütüphaneyi bulana kadar böyle.

        # nedense bazı haberlerin başlığında yeni satır `\n` karakteri kullanılmış.
        # bu da aşağıdaki döngünün işleri bozmasına neden oluyor.
        # bundan ötürü dp2 ile ilgili döngüye de benzer bir değişiklik yaptım.

        # sample rss 2.0 feed.xml
        # https://gist.github.com/ToddG/1974651
        #
        # <title>KTÜ Duyurular</title>
        # <description>KTÜ Duyurular Akışı</description>
        # <link>https://ktu.edu.tr</link>
        # <lastBuildDate>Sat, 13 Dec 2003 18:30:02 GMT</lastBuildDate>
        # <managingEditor>johndoe@example.com (John Doe)</managingEditor>

        output      = open('rss.xml', 'w', encoding='utf-8')
        startOfFile = '<?xml version="1.0" encoding="UTF-8" ?><rss version="2.0"><channel>'
        metaData    = f'<title>KTÜ Duyurular</title><description>KTÜ Duyurular Akışı</description><lastBuildDate>{datetimeNowFormatted}</lastBuildDate>'
        endOfFile   = '</channel></rss>'
        itemCount   = 18

        output.write(startOfFile)
        output.write(metaData)

        for index in range(itemCount):
            item         = self.database[index]
            outputString = xmltodict.unparse(item)
            outputString = outputString.split("\n")
            outputString.pop(0)
            outputString = outputString[0]
            output.write(outputString)

        output.write(endOfFile)
        output.close()

    def scrapeTagClass(self, tag, class_):
        output = []
        output = self.pageSoup.find_all(tag,class_=class_)
        return output

########################################################
########################################################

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

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Çıkılıyor...")



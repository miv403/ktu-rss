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
import xmltodict
import requests
import subprocess

class KtuRSS:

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

    def listMake(self, listIn, case=None, convert=None):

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
        elif convert != None:
            for item in pC_dp1:
                monthName = item.get_text()
                output = 1
                for i in convert:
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

    def databaseBuild(self, length=0,
                    baseURL="",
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
        for index in range(length):
            item = { 'item': {
                    #'id': index, #id
                    'title': contextList[index], #context
                    'link': f"{baseURL}{hrefList[index]}", #link
                    'description': departmentList[index], #department
                    'lastBuildDate': f'{yearList[index]}-{monthList[index]}-{dayList[index]}' #date
                    }
            }
            output.append(item)
        return output

    def outputBuild(self, output, startOfFile, endOfFile, itemCount):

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

        output.write(startOfFile)

        for index in range(itemCount):
            item = database[index]
            outputString = xmltodict.unparse(item)
            outputString = outputString.split("\n")
            outputString.pop(0)
            outputString = outputString[0]
            output.write(outputString)

        output.write(endOfFile)
        output.close()
    def scraper(self, soup0,tag,class_):
        output = []
        output = soup0.find_all(tag,class_=class_)
        return output

########################################################
########################################################

ktuRSS = KtuRSS()

urlList = ["https://www.ktu.edu.tr/tr/duyurular", "https://ktu.edu.tr/bilgisayar/duyurular"] 
baseURL = 'https://ktu.edu.tr'
for p in range(len(urlList)):
    print(f"[{p}] > {urlList[p]}")
print(f"ana makine konumu: {baseURL}")
option = int(input("kaynak seçin: "))

url = urlList[option]
fileName = ktuRSS.pageDownload(url=url)
duyurularSoup = ktuRSS.makeSoup(fileName=fileName)    

linkClass          =  "col-12 col-sm-12 col-md-12 col-lg-4 d1 rounded"
aC_col12           = ktuRSS.scraper(duyurularSoup, 'a', linkClass) #LINKS
h3C_dh3            = ktuRSS.scraper(duyurularSoup, 'h3', 'dh3') #DAY
pC_dp1             = ktuRSS.scraper(duyurularSoup, 'p',  'dp1') #MONTH
pC_dh3             = ktuRSS.scraper(duyurularSoup, 'p', 'dh3') #YEAR
divC_dp2           = ktuRSS.scraper(duyurularSoup, 'div', 'dp2') #CONTEXT
pC_dp3             = ktuRSS.scraper(duyurularSoup, 'p', 'dp3') #DEPARTMENT

hrefList           = ktuRSS.listMake(aC_col12,'href')
len_hrefList       = len(hrefList)

contextList        = ktuRSS.listMake(divC_dp2,'context')
len_contextList    = len(contextList)

departmentList     = ktuRSS.listMake(pC_dp3) 
len_departmentList = len(departmentList)

dayList            = ktuRSS.listMake(h3C_dh3)
len_dayList        = len(dayList)

yearList           = ktuRSS.listMake(pC_dh3)
len_yearList       = len(yearList)

aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
    # türkçe ay adlarını sayısal biçime getirmek için liste
monthList = ktuRSS.listMake(pC_dp1,convert=aylar)
len_monthList = len(monthList)

######################  database #######################
######################   build   #######################

database = ktuRSS.databaseBuild(len_contextList,
                                baseURL=baseURL,
                                contextList=contextList,
                                hrefList=hrefList,
                                departmentList=departmentList,
                                yearList=yearList,
                                monthList=monthList,
                                dayList=dayList)

######################  output ##########################
######################  phase  ##########################

output = open('rss.xml', 'w', encoding='utf-8')
startOfFile = '<?xml version="1.0" encoding="UTF-8" ?><rss version="2.0"><channel>'
endOfFile = '</channel></rss>'
itemCount = 5

ktuRSS.outputBuild(output=output,
                   startOfFile=startOfFile,
                   endOfFile=endOfFile,
                   itemCount=itemCount)

###################### to the net ######################

# python http.server modülü çalıştırılıyor.

print(f"\n\t{url}\n\tsayfası kazınıyor.")
print("\n\thttp://0.0.0.0:6161/rss.xml\n\tşu an ^^^ üzerinden erişilebilir\n\n")

try:
    subprocess.run(["python", "-m","http.server","6161"]) 
except KeyboardInterrupt:
    print("Çıkılıyor...")

########################################################

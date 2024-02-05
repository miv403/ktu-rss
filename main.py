from bs4 import BeautifulSoup
import xmltodict
import requests
import subprocess

def pageDownload(url):
    temp = url.split('/')
    fileName = f"{temp[2]}-{temp[3]}.html"
    response = requests.get(url)
    html_content = response.text
    with open(fileName, "wb") as file:
        file.write(html_content.encode("utf-8"))
    file.close()
    return fileName
    
def makeSoup(fileName):
    with open(fileName,'r', encoding='utf-8') as file:
        output = BeautifulSoup(file, 'html.parser')
    file.close()
    return output

#    duyurularPage = open("downloaded_page.html","r",encoding="utf-8")
#    duyurularSoup = BeautifulSoup(duyurularPage, 'html.parser')
#    duyurularPage.close()

url = "https://ktu.edu.tr/bilgisayar/duyurular"
fileName = pageDownload(url=url)
duyurularSoup = makeSoup(fileName=fileName)    

# alınacak verilerin duyurularSoup nesnesinden çekilmesi

aC_col12 = duyurularSoup.find_all("a", class_="col-12 col-sm-12 col-md-12 col-lg-4 d1 rounded") #LINKS
h3C_dh3 = duyurularSoup.find_all('h3', class_='dh3') #DAY
pC_dp1 = duyurularSoup.find_all('p', class_='dp1') #MONTH
pC_dh3 = duyurularSoup.find_all('p', class_='dh3') #YEAR
divC_dp2 = duyurularSoup.find_all('div', class_='dp2') #CONTEXT
pC_dp3 = duyurularSoup.find_all('p', class_='dp3') #DEPARTMENT

########################################################

def listMake(listIn, case=None, convert=None):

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

def databaseBuild(length=0,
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


def outputBuild(output, startOfFile, endOfFile, itemCount):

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

########################################################

"""
hrefList = []
for item in aC_col12:
    hrefList.append(item.get('href'))
"""


"""
contextList = []
for dp2 in divC_dp2:
    context = dp2.get_text()
    context = context.split("\n")
    context = context[0]
    contextList.append(context)
"""
#!!!!!!!!!!!!! YENİ
hrefList = listMake(aC_col12,'href')
len_hrefList = len(hrefList)

#!!!!!!!!!!!!! YENİ
contextList = listMake(divC_dp2,'context')
len_contextList = len(contextList)

departmentList = listMake(pC_dp3) 
len_departmentList = len(departmentList)

dayList= listMake(h3C_dh3)
len_dayList = len(dayList)

yearList = listMake(pC_dh3)
len_yearList = len(yearList)

#!!!!!!!!!!!!! YENİ
aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
    # türkçe ay adlarını sayısal biçime getirmek için liste
monthList = listMake(pC_dp1,convert=aylar)
len_monthList = len(monthList)

"""
monthList = []
for month in pC_dp1:
    monthName = month.get_text()
    monthNumber = 1
    for tr in aylar:
        #ayları sayısal karşılıklarına çeviriyor.
        if monthName == tr:
            break
        else:
            monthNumber += 1
    if monthNumber < 10:
        monthNumber = '0' + str(monthNumber)
    monthList.append(monthNumber)
"""


################ HATA AYIKLAMA #########################

print(f"hrefList: {len_hrefList}\n"
      +f"contextList: {len_contextList}\n"
      +f"departmentList: {len_departmentList}\n"
      +f"daylist: {len_dayList}\n"
      +f"monthList:{len_monthList}\n"
      +f"yearList: {len_yearList}\n")
# her listenin uzunluğunun eşit olduğundan emin olmak adına
# bir hata ayıklama çıkışı koydum.
########################################################


####################### database #######################
######################   build   #######################

baseURL = 'https://ktu.edu.tr' 
# sitedeki yollar göreli olduğundan bunu iliştirmek gerekli.

database = databaseBuild(len_contextList, baseURL=baseURL, contextList=contextList, hrefList=hrefList, departmentList=departmentList, yearList=yearList, monthList=monthList, dayList=dayList)

print(database[0])

####################### output ##########################
######################  phase  ##########################

output = open('output.xml', 'w', encoding='utf-8')
startOfFile = '<?xml version="1.0" encoding="UTF-8" ?><rss version="2.0"><channel>'
endOfFile = '</channel></rss>'
itemCount = 5

outputBuild(output=output,startOfFile=startOfFile, endOfFile=endOfFile, itemCount=itemCount)

########################################################

# python http.server modülü çalıştırılıyor.

subprocess.run(["python", "-m","http.server","3131"]) 

########################################################

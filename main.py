from bs4 import BeautifulSoup
import xmltodict
import requests
import subprocess

url = "https://ktu.edu.tr/bilgisayar/duyurular"
response = requests.get(url)
html_content = response.text
with open("downloaded_page.html", "wb") as file:
    file.write(html_content.encode("utf-8"))
file.close()
duyurularPage = open("downloaded_page.html","r",encoding="utf-8")
duyurularSoup = BeautifulSoup(duyurularPage, 'html.parser')
duyurularPage.close()

# a class='col-12 col-sm-12 col-md-12 col-lg-4 d1 rounded' LINKS
    # h3 class='dh3'                               DAY
        # p class='dp1'                            MONTH
            # p class='dh3'                        YEAR
                # div class='dp2'                  CONTEXT
                    # div class='dp3'              DEPARTMENT


# alınacak verilerin duyurularSoup nesnesinden çekilmesi

item_a = duyurularSoup.find_all("a", class_="col-12 col-sm-12 col-md-12 col-lg-4 d1 rounded") #LINKS
h3C_dh3 = duyurularSoup.find_all('h3', class_='dh3') #DAY
pC_dp1 = duyurularSoup.find_all('p', class_='dp1') #MONTH
pC_dh3 = duyurularSoup.find_all('p', class_='dh3') #YEAR
divC_dp2 = duyurularSoup.find_all('div', class_='dp2') #CONTEXT
pC_dp3 = duyurularSoup.find_all('p', class_='dp3') #DEPARTMENT

####

# alınan soup nesneleri bir liste biçiminde olduğundan
# her listeden gerekli veriyi .get ya da .get_text
# yardımıyla çıkarıp ilgili listeye iliştiriyoruz.

hrefList = []
for href in item_a:
    hrefList.append(href.get('href'))
len_hrefList = len(hrefList)

contextList = []
for dp2 in divC_dp2:
    context = dp2.get_text()
    context = context.split("\n")
    context = context[0]
    contextList.append(context)

len_contextList = len(contextList)

departmentList = []
for dp3 in pC_dp3:
    departmentList.append(dp3.get_text())
len_departmentList = len(departmentList)

dayList=[]
for day in h3C_dh3:
    dayList.append(day.get_text())
len_dayList = len(dayList)

aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

# türkçe ay adlarını sayısal biçime getirmek için liste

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
len_monthList = len(monthList)

yearList = []
for year in pC_dh3:
    yearList.append(year.get_text())
len_yearList = len(yearList)

# her listenin uzunluğunun eşit olduğundan emin olmak adına
# bir hata ayıklama çıkışı koydum.

print(f"hrefList: {len_hrefList}\n"
      +f"contextList: {len_contextList}\n"
      +f"departmentList: {len_departmentList}\n"
      +f"daylist: {len_dayList}\n"
      +f"monthList:{len_monthList}\n"
      +f"yearList: {len_yearList}\n")

####

# xmltodict adlı kütüphanenin anlayabileceği biçime getirmek için
# tüm çıkarılan veriler sözlük biçimine getirildikten sonra
# database listesine iliştiriliyor.

baseURL = 'https://ktu.edu.tr' # sitedeki yollar göreli olduğundan bunu iliştirmek gerekli.
database = []
for i in range(len(contextList)):
    item = { 'item': {
            #'id': i, #id
            'title': contextList[i], #context
            'link': baseURL + hrefList[i],
            'description': departmentList[i], #department
            'lastBuildDate': f'{yearList[i]}-{monthList[i]}-{dayList[i]}' #date
            }
    }
    database.append(item)

####

# burada yapılanı anlatması zor.
# xmltodict her zaman başa startOfFile'a benzer
# bir satır koyuyor. ama bizim ihtiyacımız olan başka
# bundan dolayı döngüder xmltodict ile gerekli biçimlendirme
# yapıldıktan sonra istemediğimiz satırı çıkarıp istediğimizi ekliyoruz.
# bir çözüm bulamadığımdan böyle kullanmak zorunda kaldım.

# nedense bazı haberlerin başlığında yeni satır `\n` karakteri kullanılmış.
# bu da aşağıdaki döngünün işleri bozmasına neden oluyor.
# bundan ötürü dp2 ile ilgili döngüye de benzer bir değişiklik yaptım.

output = open('output.xml', 'w', encoding='utf-8')

startOfFile = '<?xml version="1.0" encoding="UTF-8" ?><rss version="2.0"><channel>'
output.write(startOfFile)

news_number = 5
for i in range(news_number):
    item = database[i]
    outputString = xmltodict.unparse(item)
    outputString = outputString.split("\n")
    outputString.pop(0)
    outputString = outputString[0]
    output.write(outputString)

endOfFile = '</channel></rss>'
output.write(endOfFile)
output.close()

####

# python http.server modülü çalıştırılıyor.

subprocess.run(["python", "-m","http.server","3131"]) 

"""
employee={'employee': {'name': 'John Doe', 
                       'age': '35', 
                       'job': {'title': 'Software Engineer', 'department': 'IT', 'years_of_experience': '10'}, 
                       'address': {'street': '123 Main St.', 'city': 'San Francisco', 'state': 'CA', 'zip': '94102'}, 
                       }}
file=open("employee.xml","w")
xmltodict.unparse(employee,file)
file.close()
"""    

"""    
for item in database:
    title = '<title>' + item['context'] +  '</title>\n'
    link = '<link>' + baseURL +item['link'] + '</link>\n'
    description = '<description>' + item['department'] + '</description>\n'
    date = '<lastBuildDate>' + item['date'] + '</lastBuildDate>\n'
    item = '<item>'+title+link+description+date+'</item>\n'
    output.write(item)


"""    

"""
 <?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">

<channel>
  <title>W3Schools Home Page</title>
  <link>https://www.w3schools.com</link>
  <description>Free web building tutorials</description>
  <item>
    <title>RSS Tutorial</title>
    <link>https://www.w3schools.com/xml/xml_rss.asp</link>
    <description>New RSS tutorial on W3Schools</description>
    <lastBuildDate>Thu, 27 Apr 2006</lastBuildDate>
  </item>
  <item>
    <title>XML Tutorial</title>
    <link>https://www.w3schools.com/xml</link>
    <description>New XML tutorial on W3Schools</description>
  </item>
</channel>

</rss>
"""

# sample output

## html items to scrap

```Python
# a class='col-12 col-sm-12 col-md-12 col-lg-4 d1 rounded' LINKS
    # h3 class='dh3'                               DAY
        # p class='dp1'                            MONTH
            # p class='dh3'                        YEAR
                # div class='dp2'                  CONTEXT
                    # div class='dp3'              DEPARTMENT
```

## xmltodict.unparse kullanımı

```Python

employee={'employee': {'name': 'John Doe', 
                       'age': '35', 
                       'job': {'title': 'Software Engineer', 'department': 'IT', 'years_of_experience': '10'}, 
                       'address': {'street': '123 Main St.', 'city': 'San Francisco', 'state': 'CA', 'zip': '94102'}, 
                       }}
file=open("employee.xml","w")
xmltodict.unparse(employee,file)
file.close()
```

## örnek xml rss

```XML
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
```

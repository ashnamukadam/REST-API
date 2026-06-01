import requests

xml_data = """
<employee>
    <id>2</id>
    <name>John</name>
    <department>ML</department>
</employee>
"""

response = requests.post(
    "http://127.0.0.1:5000/employees",
    data=xml_data,
    headers={"Content-Type": "application/xml"}
)

print(response.text)
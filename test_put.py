import requests

xml_data = """
<employee>
    <name>John Updated</name>
    <department>Data Science</department>
</employee>
"""

response = requests.put(
    "http://127.0.0.1:5000/employees/2",
    data=xml_data,
    headers={"Content-Type": "application/xml"}
)

print(response.text)
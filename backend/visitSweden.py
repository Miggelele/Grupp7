import requests

response = requests.get("https://data.visitsweden.com/store/search?type=solr&query=public:true+AND+rdfType:http%5C%3A%2F%2Fschema.org%2FEvent&limit=5&rdfFormat=application/ld+json")

print(response.status_code)
print(response.json())

print()
from elasticsearch import Elasticsearch, helpers
import getpass # to get the password from the user
import warnings # to ignore https self signed cert warnings
warnings.filterwarnings('ignore')

# The address of the elasticsearch database to connect to

# Prompt the user for the username and Password
# username = input("Username:")
# password = getpass.getpass("Password:")

es = Elasticsearch(
    ["https://127.0.0.1:9200"],
    http_auth=('elastic', 'tqE2aMFWJWxZ3*h1mtQ9'),
    verify_certs=False # self signed certificates
)

print(es.ping())

# es.indices.create(index="tutoriall-1666")

indices = es.cat.indices(format="json")
for index in indices:
    print(index["index"])
import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.server_api import ServerApi

# Lexo .env
load_dotenv()

# Merr URI nga .env
uri = os.getenv("MONGODB_URI")

# Kontrollo nëse u lexua
if uri is None:
    print("❌ Gabim: MONGODB_URI nuk u gjet në .env")
    exit()

# Krijo lidhjen me MongoDB
client = MongoClient(uri, server_api=ServerApi("1"))

# Testo lidhjen
try:
    client.admin.command("ping")
    print("✅ Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print("❌ Gabim gjatë lidhjes:")
    print(e)
import configparser
from urllib.parse import quote_plus

config = configparser.ConfigParser()
config.read("config.ini")

DB_CONFIG = config["database"]

encoded_password = quote_plus(DB_CONFIG["password"])


DATABASE_URL = f"postgresql://{DB_CONFIG['user']}:{encoded_password}@" \
               f"{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['dbname']}"
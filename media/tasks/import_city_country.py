from os import path as opath
import pandas as pd
from p_contacts.models import City, Country

path = opath.join('media', 'world.csv')
df = pd.read_csv(path)

for _, row in df.iterrows():

    country, created = Country.objects.get_or_create(name=row["country"], code=row["iso3"])


    city, city_created = City.objects.get_or_create(name=row["city"], country=country)


    if not city_created:

        print(f"City {row['city']} in country {row['country']} already exists.")

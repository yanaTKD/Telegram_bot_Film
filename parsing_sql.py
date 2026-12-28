from kinopoisk_api import KP
import sqlite3

kinopoisk = KP(token='b20aec59-6aad-4136-adc0-917e3b7a3a16')

for i in range(1324, 50000):
    tenet = kinopoisk.get_film(i)

    print(tenet.ru_name, tenet.name, tenet.tagline, tenet.imdb_rate, tenet.fil_or_serial, tenet.year, tenet.premiere,
          tenet.genres, tenet.description, tenet.poster, tenet.countries, tenet.age_rating, tenet.kp_url, tenet.kp_rate,
          tenet.dlin, tenet.seasons)
    base = sqlite3.connect('db_for_bot.db')
    cur = base.cursor()
    user = (i, tenet.ru_name, tenet.name, tenet.tagline, tenet.imdb_rate, tenet.fil_or_serial,  tenet.year, tenet.premiere,
          tenet.genres, tenet.description, tenet.poster, tenet.countries, tenet.age_rating, tenet.kp_url, tenet.kp_rate,
          tenet.dlin, tenet.seasons)
    cur.execute("INSERT INTO table_for_bot VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);", user)


    base.commit()
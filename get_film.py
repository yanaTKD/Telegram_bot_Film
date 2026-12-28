import sqlite3


def receipt_film(zhanr, zapros):
    con = sqlite3.connect("db_for_bot.db")
    cur = con.cursor()
    result = cur.execute("""SELECT * FROM table_for_bot""").fetchall()

    for elem in result:
        if zhanr in elem[8]:
            if elem[1] is None:
                answer = [elem[2], elem[9], elem[10]]
            else:
                answer = [elem[1], elem[9], elem[10]]
            print(answer)
            return (answer)

    con.close()


def receipt_rate(zhanr, zapros):
    con = sqlite3.connect("db_for_bot.db")
    cur = con.cursor()
    result = cur.execute("""SELECT * FROM table_for_bot""").fetchall()

    for elem in result:
        if zhanr in elem[8]:
            if zapros == '< 4':
                if float(elem[4]) < 4:
                    answer = [elem[2], elem[9], elem[10]]
                    print(elem)
                    return answer
            elif int(zapros[0]) <= float(elem[4]) <= int(zapros[2:]):
                answer = [elem[2], elem[9], elem[10]]
                print(elem)
                return answer
    con.close()


def countries(zhanr, country):
    con = sqlite3.connect("db_for_bot.db")
    cur = con.cursor()
    result = cur.execute("""SELECT * FROM table_for_bot""").fetchall()

    for elem in result:
        if zhanr in elem[8]:
            if country in list(elem[11]):
                answer = [elem[10], elem[2], elem[9]]
                return answer
    con.close()


def year_film(zhanr, year):
    con = sqlite3.connect("db_for_bot.db")
    cur = con.cursor()
    result = cur.execute("""SELECT * FROM table_for_bot""").fetchall()

    for elem in result:
        if zhanr in elem[8]:
            if int(year) == int(elem[6]):
                if elem[1] is None:
                    answer = [elem[2], elem[9], elem[10]]
                else:
                    answer = [elem[1], elem[9], elem[10]]
            print(answer)
            return (answer)

    con.close()
class Db():
    def conn(self):
        import sqlite3
        con = sqlite3.connect('../real.db')
        print('Connected to database')
        return con
    def create_table (self):
        try:
            connect = self.conn()
            cur = connect.cursor()
            cur.execute('create table city (user_name text, password text , id text , course text)')
            print('Table created successfully')
        except Exception as e:
            print(e)
        finally:
            connect.close()

    def insert(self, v1, v2, v3,v4):
        try:
            connect = self.conn()
            cur = connect.cursor()
            cur.execute('insert into city (user_name , password , id , course )  values(?, ?, ?, ?)', (v1, v2, v3,v4))
            connect.commit()
            print('Inserted successfully')
        except Exception as e:
            print(e)
        finally:
            connect.close()

    def chek_user (self,v1,v2,v3):
        try:
            connect = self.conn()
            cur = connect.cursor()
            cur.execute('select * from city')
            data = cur.fetchall()
            n=0
            b=0
            while n <len(data):
                if data[n][0] == v1:
                    if data[n][1] == v2:
                        if data[n][2] == v3:
                            b=3
                        else:
                            b=2
                    else:
                        b=1
                else:
                    b=0

                n+=1
        except Exception as e:
            print(e)

        finally:
                connect.close()

        return b



Db().create_table()


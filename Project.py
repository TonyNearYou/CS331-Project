import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@",
    database="SmartHomeHub"
)

cursor = conn.cursor()
#Returns a valid ID for adding to tables
def IDTrack(table, id_part):
    cursor.execute(f"SELECT COALESCE(MAX({id_part}), 0) + 1 FROM {table};")
    return cursor.fetchone()[0]

#Handles Device and Event Menu
def DevAndEv():
    ans = int(input("\nSelect From the following menu:\n" 
                + "1. Query\n2. Add\n3. Update\n"
                + "4. Remove\n5. Show Status\n6. Show Events\n"))
    if(ans == 1):
        temp = input("Enter the Device ID (hit enter for all): ")
        if (temp == ""):
            query = "SELECT DEVNAME, DID, HID, CATEGORY, STATUS FROM DEVICE;"
            cursor.execute(query)
        else:
            query = "SELECT DEVNAME, DID, HID, CATEGORY, STATUS FROM DEVICE WHERE DID = %s;"
            cursor.execute(query, (int(temp), ))
        
        for row in cursor:
            print(row)
    elif(ans == 2):
        name = input("Enter the name: ")
        catagory = input("Enter the Catagory: ")
        hid = int(input("Enter the Hub ID: "))
        stat = int(input("Enter the status(0 for off, 1 for on): "))
        if (stat == 0):
            stat = False
        else:
            stat = True
        query = "INSERT INTO DEVICE(DEVNAME,CATEGORY, HID, DID, STATUS) VALUES(%s, %s, %s, %s, %s)"
        nextid = IDTrack("DEVICE", "DID")
        cursor.execute(query, (name, catagory, hid, nextid, stat))
        conn.commit()
        print("Added!")
        choice = int(input("Is the device a: \n1. Camera\n2. Lock\n3. Thermostat\n4. none\n"))
        if(choice < 4):
            if (choice == 3):
                min = int(input("Enter min temp:"))
                max = int(input("Enter max temp: "))
                cursor.execute("INSERT INTO THERMOSTAT(THID, MINTEMP, MAXTEMP) VALUE(%s, %s, %s);", (nextid,min, max))
            elif (choice == 2):
                type = input("Enter Lock type: ")
                battery = int(input("Enter Battery Level Percentage: "))
                cursor.execute("INSERT INTO S_LOCK(SLID, LOCKTYPE, BATTERYLEVEL) VALUE(%s, %s, %s);", (nextid, type,battery))
            elif (choice == 1):
                res = input("Enter the Resolution: ")
                view = input("Enter the View Field: ")
                cursor.execute("INSERT INTO S_CAMERA(SCID, RESOLUTION, VIEWFIELD) VALUE(%s, %s, %s);", (nextid, res, view))
            conn.commit()
            print("Added!")
    elif(ans == 3):
        did = input("Enter the Device ID you want to update: ") 
        hid = input("Enter the HID(enter to leave as is): ") or None
        stat = int(input("Enter the status (0 for off, 1 for on, enter to leave as is): ")) or None
        catagory = input("Enter the Catagory(enter to leave as is): ") or None
        name = input("Enter name for device(enter to leave as is): ") or None
        if (stat == 0):
            stat = False;
        else:
            stat = True;
        query = "UPDATE DEVICE SET HID = COALESCE(%s, HID), STATUS = COALESCE(%s, STATUS), CATEGORY = COALESCE(%s, CATEGORY), DEVNAME = COALESCE(%s, DEVNAME) WHERE DID = %s"
        cursor.execute(query, (hid, stat, catagory, name, did))
        conn.commit()
        print("Updated!")
    elif(ans == 4):
        did = int(input("Enter the device ID to remove: "))
        cursor.execute("DELETE FROM DEVICE WHERE DID = %s", (did,))
        conn.commit()
        print("Deleted!")
    elif (ans == 5):
        temp = input("Enter Device ID (hit Enter for all): ")
        if (temp == ""):
                query = """
                    SELECT D.DID, D.DEVNAME, D.STATUS, D.CATEGORY, H.LOCATION, H.DATE
                    FROM DEVICE as D, HUB as H
                    WHERE D.HID = H.HID;
                """
                cursor.execute(query)
        else:
            query = """
                SELECT D.DID, D.DEVNAME, D.STATUS, D.CATEGORY, H.LOCATION, H.DATE
                FROM DEVICE as D, HUB as H
                WHERE DID = %s AND D.HID = H.HID;
            """
            cursor.execute(query, (int(temp),))

        for did, name, status, cate, loc, date in cursor.fetchall():
            if(status):
                status = "Online"
            else:
                status = "Offline"
            print(f"Device: {did} | {name} | Status: {status} | Category: {cate} | Hub Location: {loc} | Hub Date: {date}")
    elif (ans == 6):
        temp = input("Enter a device ID(press enter for all): ")
        if (temp == ""):
            query = """
                SELECT D.DID, E.EID, E.TIMESTAMP, E.DESCRIPTION
                FROM DEVICE AS D, EVENT AS E
                WHERE D.DID = E.DID
                ORDER BY D.DID
            """
            cursor.execute(query)
        else:
            query = """
                SELECT D.DID, E.EID, E.TIMESTAMP, E.DESCRIPTION
                FROM DEVICE AS D, EVENT AS E
                WHERE D.DID = E.DID AND D.DID = %s
                ORDER BY D.DID
            """
            cursor.execute(query, (int(temp),))

        for did, eid, time, desc in cursor.fetchall():
            print(f"Device: {did} | Event #: {eid} | {time} | {desc}")

#Handles Rule and automation Menu
def RuleAndAuto():
    ans = int(input("\nSelect From the following menu:\n" 
                + "1. Query\n2. Add\n3. Update\n"
                + "4. Remove\n5. Manage Triggers and Actions\n6. Find Rules\n"))
    if(ans == 1):
        temp = input("Enter the Rule ID (hit enter for all): ")
        if (temp == ""):
            query = "SELECT RID, RNAME, HID FROM RULE;"
            cursor.execute(query)
        else:
            query = "SELECT RID, RNAME, HID FROM RULE WHERE RID = %s;"
            cursor.execute(query, (int(temp), ))
        
        for row in cursor:
            print(row)
    elif(ans == 2):
        name = input("Enter the name: ")
        hid = int(input("Enter the Hub ID: "))
        query = "INSERT INTO RULE(RID, RNAME, HID) VALUES(%s, %s, %s)"
        rid = IDTrack("RULE", "RID")
        cursor.execute(query, (rid, name, hid))
        conn.commit()
        print("Added!")
    elif(ans == 3):
        rid = int(input("Enter the Rule ID: "))
        hid = input("Enter the Hub ID(enter to leave as is): ") or None
        name = input("Enter the name(enter to leave as is): ") or None
        query = "UPDATE RULE SET HID = COALESCE(%s, HID), RNAME = COALESCE(%s, RNAME) WHERE RID = %s"
        cursor.execute(query, (hid,name,rid))
        conn.commit()
        print("Updated!")
    elif(ans == 4):
        rid = int(input("Enter the Rule ID to remove: "))
        cursor.execute("DELETE FROM RULE WHERE RID = %s", (rid,))
        conn.commit()
        print("Deleted!")
    elif(ans == 5):
        rid = int(input("Enter the Rule ID: "))
        query = """SELECT T.COND, T.DID, T.TID FROM IS_ACTIVATED_BY AS A, TRIG AS T WHERE A.RID = %s AND A.TID = T.TID"""
        cursor.execute(query, (rid, ))
        print("Triggers: ")
        for (condition, tid, did1) in cursor.fetchall():
            print(f"{did1} | {tid} | {condition}")
        query = """SELECT A.ACTIONTYPE, A.DID, A.AID FROM ACTION AS A, EXECUTES AS E WHERE E.RID = %s AND A.AID = E.AID"""
        cursor.execute(query, (rid, ))
        print("Actions: ")
        for (type, aid, did1) in cursor.fetchall():
            print(f"{did1} | {aid} | {type}")
        temp = int(input("\nSelect From the following menu:\n" 
                + "1. Add Trigger/Action\n2. Update Trigger/Action\n3. Delete Trigger/Action\n4. None\n"))
        if(temp == 1):
            ans = input("Would you like to add a Trigger (y/n): ")
            if (ans == "y"):
                cond = input("Enter the condition: ")
                did = int(input("Enter the device ID: "))
                tid = IDTrack("TRIG", "TID")
                query = """INSERT INTO TRIG(TID, COND, DID) VALUE(%s, %s, %s)"""
                cursor.execute(query, (tid, cond, did))
                conn.commit()

                cursor.execute("INSERT INTO IS_ACTIVATED_BY(RID, TID) VALUE(%s, %s)", (rid, tid))
                conn.commit()
                print("Added!")
            ans = input("Would you like to add an Action (y/n): ")
            if (ans == "y"):
                action = input("Enter the action: ")
                did = int(input("Enter the device ID: "))
                aid = IDTrack("ACTION", "AID")
                query = """INSERT INTO ACTION(AID, ACTIONTYPE, DID) VALUE(%s, %s, %s)"""
                cursor.execute(query, (aid, action, did))
                conn.commit()

                cursor.execute("INSERT INTO EXECUTES(AID, RID) VALUE(%s, %s)", (aid, rid))
                conn.commit()
                print("Added!")
        elif(temp == 2):
            ans = input("Would you like to modify a Trigger (y/n): ")
            if (ans == "y"):
                tid = int(input("Enter a trigger ID: "))
                cond = input("Enter the condition(): ") or None
                did = input("Enter the device ID: ") or None
                query = "UPDATE TRIG SET COND = COALESCE(%s, COND), DID = COALESCE(%s, DID) WHERE TID = %s"
                cursor.execute(query, (cond, int(did), tid))
                conn.commit()
                print("Updated!")

            ans = input("Would you like to modify an Action (y/n): ")
            if (ans == "y"):
                aid = int(input("Enter an Action ID: "))
                action = input("Enter the action: ") or None
                did = input("Enter the device ID: ") or None
                query = "UPDATE ACTION SET ACTIONTYPE = COALESCE(%s, ACTIONTYPE), DID = COALESCE(%s, DID) WHERE AID = %s"
                cursor.execute(query, (action, int(did), aid))
                conn.commit()
                print("Updated!")
        elif(temp == 3):
            ans = input("Would you like to delete a trigger: ")
            if (ans == "y"):
                tid = int(input("Enter the Trigger ID: "))
                cursor.execute("DELETE FROM TRIG WHERE TID = %s", (tid, ))
                conn.commit()
                print("Deleted!")
            ans = input("Would you like to delete an Action: ")
            if (ans == "y"):
                aid = int(input("Enter the Action ID: "))
                cursor.execute("DELETE FROM ACTION WHERE AID = %s", (aid, ))
                conn.commit()
                print("Deleted!")
    elif(ans == 6):
        cid = int(input("Enter the Customer ID: "))
        query = """SELECT C.CID, R.RNAME
        FROM CUSTOMER as C, HUB AS H, RULE as R
        WHERE C.CID = H.CID AND R.HID = H.HID AND C.CID = %s"""
        cursor.execute(query, (cid, ))
        for (cid1, name) in cursor.fetchall():
            print(f"{cid1} | {name}")

#Handles Customer and subscription Menu
def CustAndSub():
    ans = int(input("\nSelect From the following menu:\n" 
                + "1. Query\n2. Add\n3. Update\n"
                + "4. Remove\n5. Show Status\n6. Manage Plan\n"))
    if(ans == 1):
        temp = input("Enter the Customer ID (hit enter for all): ")
        if (temp == ""):
            query = "SELECT CNAME, ADDRESS, EMAIL FROM CUSTOMER;"
            cursor.execute(query)
        else:
            query = "SELECT CNAME, ADDRESS, EMAIL FROM CUSTOMER WHERE CID = %s;"
            cursor.execute(query, (int(temp), ))
        
        for (name, add, mail) in cursor.fetchall():
            print(f"{name} | {add} | {mail}")
    elif(ans == 2):
        name = input("Enter the name: ")
        add = input("Enter the Address: ")
        mail = input("Enter the Email: ")
        active = input("Is the customer Active (y/n): ")
        if (active == "n"):
            active = False
        else:
            active = True
        cid = IDTrack("CUSTOMER", "CID")
        cursor.execute("INSERT INTO CUSTOMER(CID, CNAME, ADDRESS, EMAIL, ACTIVE) VALUE(%s, %s, %s, %s , %s)", (cid, name, add, mail, active))
        conn.commit()
        print("Added!")
    elif(ans == 3):
        cid = int(input("Enter the Customer ID: "))
        name = input("Enter the Name(enter to leave as is): ") or None
        add = input("Enter the Address(enter to leave as is): ") or None
        mail = input("Enter the Email(enter to leave as is): ") or None
        active = input("Enter the state(T for Active, F for Unactive, enter to leave as is): ") or None
        if(active == "F"):
            active = False
        else:
            active = True
        query = "UPDATE CUSTOMER SET CNAME = COALESCE(%s, CNAME), ADDRESS = COALESCE(%s, ADDRESS), EMAIL = COALESCE(%s, EMAIL), ACTIVE = COALESCE(%s, ACTIVE) WHERE CID = %s"
        cursor.execute(query, (name, add, mail, active, cid))
        conn.commit()
        print("Updated!")
    elif(ans == 4):
        cid = int(input("Enter the Customer ID: "))
        cursor.execute("DELETE FROM CUSTOMER WHERE CID = %s", (cid, ))
        conn.commit()
        print("Deleted!")
    elif(ans == 5):
        temp = input("Enter the Customer ID (hit enter for all): ")
        if (temp == ""):
            query = "SELECT CNAME, ACTIVE FROM CUSTOMER;"
            cursor.execute(query)
        else:
            query = "SELECT CNAME, ACTIVE FROM CUSTOMER WHERE CID = %s;"
            cursor.execute(query, (int(temp), ))
        for (name, act) in cursor:
            if (act):
                act = "ACTIVE"
            else: 
                act = "INACTIVE"
            print(f"{name} | {act}")
    elif(ans == 6):
        cid = int(input("Enter the Cusomter ID: "))
        cursor.execute("SELECT H.HID, P.PNAME, H.PID FROM HUB AS H, CUSTOMER AS C, PLAN AS P WHERE H.CID = C.CID AND P.PID = H.PID AND C.CID = %s", (cid, ))
        for (hid, name, pid) in cursor:
            print(f"{hid} | {name} | {pid}")

        temp = input("Would you like to change a plan (y/n): ")
        if(temp == "y"):
            hid = int(input("Enter the Hub ID: "))
            pid = int(input("Enter the Plan ID: "))
            cursor.execute("UPDATE HUB SET PID = %s WHERE HID = %s", (pid, hid))
            conn.commit()
            print("Updated!")

#Handles other queries
def report():
    ans = int(input(("\nSelect From the following menu:\n" +
                    "1. Total number of events per device category per month.\n" +
                    "2. Average number of readings per device.\n" +
                    "3. Top 10 devices generating the most events.\n" +
                    "4. The customers with the highest monthly cost.\n" +
                    "5. Number of automation rules per customer.\n")))
    if (ans == 1):
        cursor.execute("""Select DATE_FORMAT(ev.TIMESTAMP, '%Y-%m') as yr_mo, dev.Category, count(ev.EID)
                        From device dev
                        Join event ev
                        On ev.DID = dev.DID
                        Group by yr_mo, dev.Category
                        Order by yr_mo desc""")
        for(date, cat, count) in cursor:
            print(f"{date} | {cat} | {count}")
    if (ans == 2):
        cursor.execute("""With Readings_per_device as (
                        Select DID,Count(ReadID) as num_readings
                        From reading
                        Group by DID) 
                        Select avg(num_readings)
	                    From Readings_per_device;""")
        for (read) in cursor:
            print(f"{read}")
    if (ans == 3):
        cursor.execute("""Select Dense_rank() over(order by count(ev.EID) DESC) as d_rank,Dev.DID,count(ev.EID)
                        From Device as dev
                        Join Event as ev
                        On dev.DID=ev.DID
                        Group by dev.DID
                        Order by d_rank
                        Limit 10""")
        for (rank, did, count) in cursor:
            print(f"{rank} | {did} | {count}")
    if (ans == 4):
        cursor.execute("""Select c.CID,c.CName,sum(Cost) as total_cost
	                    From Customer c
	                    Join hub 
	                    On c.CID=hub.CID
	                    Join plan
	                    On plan.PID=hub.PID
                    Group by c.CID,c.CName
                    Order by total_cost
                    Limit 10""")
        for (id, name, cost) in cursor:
            print(f"{id} | {name} | {cost}")
    if (ans == 5):
        cursor.execute("""Select c.CID,c.CName,Count(rule.RID)
	                    From Customer c
	                    Left Join Hub 
                        On hub.CID = c.CID
                        Left Join rule
                        On rule.HID = hub.HID
                        Group by c.CID,c.CName""")
        for (id, name, count) in cursor:
            print(f"{id} | {name} | {count}")

#Loop for menu, call other functions for sub-menus
while(True):
    menu = int(input(
        "Select from the following Options:\n" +
        "1. Devices and Event Manager\n"+
        "2. Rules and Automation Manager\n" +
        "3. Customer and Subscription Manager\n" +
        "4. Reports\n" +
        "5. Quit\n"))
    if (menu == 1):
        DevAndEv()
    elif(menu == 2):
        RuleAndAuto()
    elif(menu == 3):
        CustAndSub()
    elif(menu == 4):
        report()
    else:
        break

    print("\n")

print("SQL is interesting")
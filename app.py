from flask import Flask,request,render_template,redirect,url_for,flash,jsonify,json,make_response
import psycopg2
from psycopg2 import sql
from datetime import date
from datetime import datetime
import pdfkit

app=Flask(__name__)
app.secret_key='Hrishi@1109'

db_config={
    'dbname':'indira',
    'user':'postgres',
    'password':'hri@123',
    'host':'localhost',
    'port':5432,
}

def validate_user(user_id,password):
    try:
        connection=psycopg2.connect(**db_config)
        cur=connection.cursor()

        query=sql.SQL('select * from loginadmin where user_id={} and password={}').format(sql.Literal(user_id),sql.Literal(password))
        cur.execute(query)
        result=cur.fetchall()

        if result:
            return True
        else:
            return False
        
    except Exception as e:
        print(f"Error:{e}")
    finally:
        cur.close()
        connection.close()

@app.route('/')
def start():
    return render_template('start.html')


@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        user_id=request.form['user_id']
        password=request.form['password']

        if validate_user(user_id,password):
            flash('Login sucessfull','sucess')
            return redirect(url_for('navigation'))
        else:
            flash('Invalid user_id or password','danger')

    return render_template('login.html')



'''@app.route('/loginchk',methods=['GET','POST'])
def loginchk():
    if request.method=='POST':
        user_id=request.form['user_id']
        password=request.form['password']

        if validate_user(user_id,password):
            flash('Login sucessfull','sucess')
            return redirect(url_for('start'))
        else:
            flash('Invalid user_id or password','danger')'''

@app.route('/custmast',methods=['GET','POST'])
def custmast():
    if request.method=='POST' and "custcode" in request.form and "sub" not in request.form  and "dele" not in request.form:
        data=request.form
        if data["amdv"] == '1':
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            custcode=data['custcode']
            print(data)
            print(type(custcode))
            query=sql.SQL('select * from custmast where custcode={}').format(sql.Literal(custcode))
            cur.execute(query)
            rows=cur.fetchone()
            if rows:
                return "Customer Code Already Exist"
            
        else:
            custcode=data['custcode']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            query=sql.SQL('select * from custmast where custcode={}').format(sql.Literal(custcode))
            cur.execute(query)
            rows=cur.fetchone()
            if rows:
                 data_dict = {
                     
                    'custname':rows[2],
                    'address1':rows[3],
                    'address2':rows[4],
                    'address3':rows[5],
                    'state':rows[6],
                    'city':rows[7],
                    'pincode':rows[8],
                    'con_per1':rows[9],
                    'phone1':rows[10],
                    'con_per2':rows[11],
                    'phone2':rows[12],
                    'email_id':rows[13],
                    'panno':rows[14],
                    'gst':rows[15]   
                }
                 print(data_dict)
                 #raw_data=json.dumps(data_dict)
                 return data_dict
                
            else:
                rows="Customer Code Does Not Exist"
                return rows
                          
    if request.method=='POST' and "sub"  in request.form :
        data=request.form
        if data["amdv"]=='1':
            dateno=date.today()
            custcode=request.form['custcode']
            custname=request.form['custname']
            address1=request.form['address1']
            address2=request.form['address2']
            address3=request.form['address3']
            state=request.form['state']
            city=request.form['city']
            pincode=request.form['pincode']
            con_per1=request.form['con_per1']
            phone1=request.form['phone1']
            con_per2=request.form['con_per2']
            phone2=request.form['phone2']
            email_id=request.form['email_id']
            panno=request.form['panno']
            gst=request.form['gst']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("insert into custmast(date,custcode,custname,address1,address2,address3,state,city,pincode,con_per1,phoneno1,con_per2,phoneno2,emailid,panno,gstno) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(dateno,custcode,custname,address1,address2,address3,state,city,pincode,con_per1,phone1,con_per2,phone2,email_id,panno,gst))
                                                    
            conn.commit()
            conn.close()
        if data["amdv"]=='2':
            dateno=date.today()
            custcode=request.form['custcode']
            custname=request.form['custname']
            address1=request.form['address1']
            address2=request.form['address2']
            address3=request.form['address3']
            state=request.form['state']
            city=request.form['city']
            pincode=request.form['pincode']
            con_per1=request.form['con_per1']
            phone1=request.form['phone1']
            con_per2=request.form['con_per2']
            phone2=request.form['phone2']
            email_id=request.form['email_id']
            panno=request.form['panno']
            gst=request.form['gst']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("update custmast set date=%s,custname=%s,address1=%s,address2=%s,address3=%s,state=%s,city=%s,pincode=%s,con_per1=%s,phoneno1=%s,con_per2=%s,phoneno2=%s,emailid=%s,panno=%s,gstno=%s where custcode=%s",(dateno,custname,address1,address2,address3,state,city,pincode,con_per1,phone1,con_per2,phone2,email_id,panno,gst,custcode))                                        
            conn.commit()
            conn.close()

        if data["amdv"]=='3':
            
            custcode=request.form['custcode']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("delete from custmast where custcode=%s",(custcode,))                                        
            conn.commit()
            conn.close()



    return render_template("custmastdetails.html",amdv="1")

@app.route('/itemmaster', methods=['GET','POST'])
def itemmaster():
    if request.method=='POST' and "partno" in request.form and "sub" not in request.form:
        data=request.form
        if data['amdv'] == '1':
            
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            partno=data['partno']
            query=sql.SQL('select * from itemmast where partno={}').format(sql.Literal(partno))
            cur.execute(query)
            rows=cur.fetchone()
            if rows:
                return "Part Number Already Exist"
            
        else:
            partno=request.form['partno']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            query=sql.SQL('select * from itemmast where partno={}').format(sql.Literal(partno))
            cur.execute(query)
            rows=cur.fetchone()
            if rows:
                data_dict = {

                     
                    'desc':rows[2],
                    'parttype':rows[3],
                    'unit':rows[4],
                    'rate':rows[5],
                    'hsn_code':rows[6], 
                }

                print(data_dict)
                 #raw_data=json.dumps(data_dict)
                return data_dict
                
            else:
                rows="Part Number Does Not Exist"
                return rows
                          
    if request.method=='POST' and "sub"  in request.form :
        data=request.form
        if data['amdv']=='1':
            dateno=date.today()
            partno=request.form['partno']
            desc=request.form['desc']
            parttype=request.form['parttype']
            unit=request.form['unit']
            rate=request.form['rate']
            hsn_code=request.form['hsn_code']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("insert into itemmast (dateno,partno,description,parttype,unit,rate,hsn_code) values(%s,%s,%s,%s,%s,%s,%s)",(dateno,partno,desc,parttype,unit,rate,hsn_code))                                        
            conn.commit()
            conn.close()

        if data['amdv']=='2':
            partno=request.form['partno']
            desc=request.form['desc']
            parttype=request.form['parttype']
            unit=request.form['unit']
            rate=request.form['rate']
            hsn_code=request.form['hsn_code']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("update itemmast set description=%s,parttype=%s,unit=%s,rate=%s,hsn_code=%s where partno=%s",(desc,parttype,unit,rate,hsn_code,partno))                                        
            conn.commit()
            conn.close()

        if data['amdv']=='3':
            
            partno=request.form['partno']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("delete from itemmast where partno=%s",(partno,))                                        
            conn.commit()
            conn.close()

    return render_template("itemmasterentry.html")


@app.route('/orderacceptance',methods=['GET','POST'])
def orderacceptance():
    conn=psycopg2.connect(**db_config)
    cur=conn.cursor()
    cur.execute("select * from orderacceptancehdr order by oano desc")
    hj=cur.fetchone()
    print(hj)
    print("hrishi")
    if hj:
        hoano=hj[0]
        current_date = date.today()
        myymm = current_date.strftime("%Y-%m-%d")
        myymm1 = myymm[2:4] + myymm[5:7]
        hj=int(hoano[4:10])+1
        oano="000000"+str(hj)
        oano=oano[-6:]
        oano=myymm1+oano
        print(oano)
           
    else:
        current_date=date.today()
        myymm = current_date.strftime("%Y-%m-%d")
        myymm1 = myymm[2:4] + myymm[5:7]
        oano=myymm1+'000001'
        print(myymm1)
               

     
    conn=psycopg2.connect(**db_config)
    cur=conn.cursor()
    cur.execute('select * from excmast')
    ab=cur.fetchall()
    excmslist=[]
    for row in ab:
        data_dict={
            "excise_cd":row[0],
            "ex_per":row[1],
            "description":row[2],

        }
        excmslist.append(data_dict)

    cur.execute('select * from stmast')
    ab=cur.fetchall()
    stlist=[]
    for row in ab:
        data_dict={
            "st_cd":row[0],
            "vat_tax":row[1],
            "description":row[2],

        }
        stlist.append(data_dict)                                             
    conn.close()
    
    if request.method=='POST' and "save" in request.form:
        data=request.form
        if data['amdv']=='1':
            oano=data['oano']
            oadate=request.form['oadate']
            oadate = datetime.strptime(oadate,'%Y-%m-%d').date()
            custcode=data['custcode']
            
            refno=request.form['refno']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("insert into orderacceptancehdr(oano,oadate,custcode,refno) values(%s,%s,%s,%s)",(oano,oadate,custcode,refno))
            length=int(len(data)/11)
            print(length)
            for i in range(1,length):
                sr_no=data["sr_no"+str(i)]
                part_no=data["part_no"+str(i)]
                part_desc=data["part_desc"+str(i)]
                unit=data["unit"+str(i)]
                qty=data["qty"+str(i)]
                rate=data["rate"+str(i)]
                discount=data["discount"+str(i)]
                hsn_code=data["hsn_cd"+str(i)]
                excise_cd=data["excise_cd"+str(i)]
                st_cd=data["st_cd"+str(i)]
                cur.execute("insert into oadetails(oano,oadate,custcode,sr_no,part_no,part_desc,unit,qty,rate,discount,hsn_cd,ex_cd,st_cd) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(oano,oadate,custcode,sr_no,part_no,part_desc,unit,qty,rate,discount,hsn_code,excise_cd,st_cd))                                        
                conn.commit()
            conn.close()

        elif data['amdv']=='2':
            oano=data['oano']
            oadate=request.form['oadate']
            custcode=request.form['custcode']
            refno=request.form['refno']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("update orderacceptancehdr set oano=%s,oadate=%s,refno=%s where custcode=%s",(oano,oadate,refno,custcode))
            length=int(len(data)/11)
            print(length)
            for i in range(1,length):
                sr_no=data["sr_no"+str(i)]
                part_no=data["part_no"+str(i)]
                part_desc=data["part_desc"+str(i)]
                unit=data["unit"+str(i)]
                qty=data["qty"+str(i)]
                rate=data["rate"+str(i)]
                discount=data["discount"+str(i)]
                hsn_code=data["hsn_cd"+str(i)]
                excise_cd=data["excise_cd"+str(i)]
                st_cd=data["st_cd"+str(i)]
                query=sql.SQL('select * from oadetails where oano={} and part_no={}').format(sql.Literal(oano),sql.Literal(part_no))
                cur.execute(query)
                rows=cur.fetchone()
                if rows:                                        
                    cur.execute("update oadetails set st_cd=%s,ex_cd=%s,hsn_cd=%s,unit=%s,qty=%s,rate=%s,discount=%s where oano=%s and part_no=%s",(st_cd,excise_cd,hsn_code,unit,qty,rate,discount,oano,part_no))
                else:
                    cur.execute("insert into oadetails(oano,oadate,custcode,sr_no,part_no,part_desc,unit,qty,rate,discount,hsn_cd,ex_cd,st_cd) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(oano,oadate,custcode,sr_no,part_no,part_desc,unit,qty,rate,discount,hsn_code,excise_cd,st_cd))                                        
                conn.commit()
            conn.close()

        elif data['amdv']=='3':
            oano=data['oano']
            oadate=request.form['oadate']
            refno=request.form['refno']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("delete from orderacceptancehdr where custcode=%s",(custcode,))                                        
            conn.commit()
            conn.close()



    if request.method=='POST' and "custcode" in request.form and "save" not in request.form:
            data=request.form
            if data['amdv']=='1':
                custcode=request.form['custcode']
                conn=psycopg2.connect(**db_config)
                cur=conn.cursor()
                query=sql.SQL('select * from custmast where custcode={}').format(sql.Literal(custcode))
                cur.execute(query)
                rows=cur.fetchone()
                if rows:
                    data_dict = {
                        'custname':rows[2],
                        'address1':rows[3],
                        'address2':rows[4],
                        'address3':rows[5],
                        'city':rows[7],
                        'pincode':rows[8],     
                    }

                    return data_dict
                    
                else:
                    rows="Customer Code Does Not Exist"
                    return rows
                
            elif data['amdv']=='2':
                custcode=request.form['custcode']
                conn=psycopg2.connect(**db_config)
                cur=conn.cursor()
                query=sql.SQL('select * from orderacceptancehdr where custcode={}').format(sql.Literal(custcode))
                cur.execute(query)
                rows=cur.fetchone()
                if rows:
                    data_dict = {
                        'oano':rows[0],
                        'oadate':rows[1],
                        'refno':rows[3],     
                    }

                    print(data_dict)
                    #raw_data=json.dumps(data_dict)
                    return data_dict
                    
                else:
                    rows="Customer Code Does Not Exist"
                    return rows
    
    
    if request.method=='POST' and "part_no" in request.form and "save" not in request.form:
            data=request.form
            if data['amdv']=='1' or data['amdv']=='2':
                part_no=data['part_no']
                conn=psycopg2.connect(**db_config)
                cur=conn.cursor()
                query=sql.SQL('select * from itemmast where partno={}').format(sql.Literal(part_no))
                cur.execute(query)
                rows=cur.fetchone()
                if rows:
                    data_dict = {
                        'part_desc':rows[2],
                        'unit':rows[4],
                        'rate':rows[5],
                        'hsn_cd':rows[6],
                             
                    }

                    #print(data_dict)
                    #raw_data=json.dumps(data_dict)
                    return data_dict
                    
                else:
                    rows="Part Number is Not Valid"
                    return rows

    if request.method=='POST' and "oano" in request.form and "save" not in request.form and "custcode" not in request.form:
        data=request.form
        oano=data["oano"]
        oahlist=[]
        oadtlist=[]
        conn=psycopg2.connect(**db_config)
        cur=conn.cursor()
        query=sql.SQL('select * from orderacceptancehdr where oano={}').format(sql.Literal(oano))
        cur.execute(query)
        rows=cur.fetchone()
        if rows!=None:    
            custcode=rows[2]
            query=sql.SQL('select * from custmast where custcode={}').format(sql.Literal(custcode))
            cur.execute(query)
            rows1=cur.fetchone()
            if rows:
                data_dict = {
                    'oadate':rows[1],
                    'custcode':rows[2],
                    'refno':rows[3],
                    'custname':rows1[2],
                    'address1':rows1[3],
                    'address2':rows1[4],
                    'address3':rows1[5],
                    'city':rows1[7],
                    'pincode':rows1[8],     
                    }
                oahlist.append(data_dict)
                query=sql.SQL('select * from oadetails where oano={}').format(sql.Literal(oano))
                cur.execute(query)
                rows2=cur.fetchall()
                print(rows2)
                print("hrishi")
                if rows2:
                    for hh in rows2:

                        data_dict1={
                            'sr_no':hh[3],
                            'part_no':hh[4],
                            'part_desc':hh[5],
                            'unit':hh[6],
                            'qty':hh[7],
                            'rate':hh[8],
                            'discount':hh[9],
                            'hsn_cd':hh[10],
                            'ex_cd':hh[11],
                            'st_cd':hh[12],
                    
                        } 

                        oadtlist.append(data_dict1)
                print(oadtlist)
                conn.close()
                return jsonify([oahlist, oadtlist])
            
            
        else:
            conn.close()
            return "Order Does not Exist"
    return render_template("orderacceptance.html",excmslist=excmslist,stlist=stlist,oano=oano)




@app.route('/invmenu',methods=['GET','POST'])
def invmenu():
    conn=psycopg2.connect(**db_config)
    cur=conn.cursor()
    cur.execute("select * from invdtl order by invno desc")
    hj=cur.fetchone()
    print(hj)
    print("hrishi")
    if hj:
        hoano=hj[0]
        current_date=date.today()
        myymm = current_date.strftime("%Y-%m-%d")
        myymm1 = myymm[2:4] + myymm[5:7]+"D"
        hj=int(hoano[5:10])+1
        invno="000000"+str(hj)
        invno=invno[-5:]
        invno=myymm1+invno
           
    else:
        current_date=date.today()
        myymm = current_date.strftime("%Y-%m-%d")
        myymm1 = myymm[2:4] + myymm[5:7]+"D"
        invno=myymm1+'00001'
    conn.close()
               

     
    conn=psycopg2.connect(**db_config)
    cur=conn.cursor()
    cur.execute('select * from excmast')
    ab=cur.fetchall()
    excmslist=[]
    for row in ab:
        data_dict={
            "excise_cd":row[0],
            "ex_per":row[1],
            "description":row[2],

        }
        excmslist.append(data_dict)

    cur.execute('select * from stmast')
    ab=cur.fetchall()
    stlist=[]
    for row in ab:
        data_dict={
            "st_cd":row[0],
            "vat_tax":row[1],
            "description":row[2],

        }
        stlist.append(data_dict)                                             
    conn.close()
    
    if request.method=='POST' and "save" in request.form:
        data=request.form
        if data['amdv']=='1':
            invno=data['invno']
            invdate=request.form['invdate']
            oano=data["oano"]
            oadate = data["oadate"]
            custcode=data['custcode']            
            refno=request.form['refno']
            conn=psycopg2.connect(**db_config)
            cur=conn.cursor()
            cur.execute("insert into invhdr(invno,invdate,oano,oadate,custcode,refno) values(%s,%s,%s,%s,%s,%s)",(invno,invdate,oano,oadate,custcode,refno))
            length=int(len(data)/11)
            print(length)
            for i in range(1,length):
                sr_no=data["sr_no"+str(i)]
                part_no=data["part_no"+str(i)]
                part_desc=data["part_desc"+str(i)]
                unit=data["unit"+str(i)]
                invqty=data["invqty"+str(i)]
                rate=data["rate"+str(i)]
                discount=data["discount"+str(i)]
                hsn_code=data["hsn_cd"+str(i)]
                excise_cd=data["excise_cd"+str(i)]
                st_cd=data["st_cd"+str(i)]
                cur.execute("insert into invdtl(invno,invdate,oano,oadate,custcode,sr_no,part_no,part_desc,unit,invqty,rate,discount,hsn_cd,ex_cd,st_cd) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(invno,invdate,oano,oadate,custcode,sr_no,part_no,part_desc,unit,invqty,rate,discount,hsn_code,excise_cd,st_cd))
                cur.execute("update oadetails set invqty=%s where oano=%s and part_no=%s",(invqty,oano,part_no))                                        
                conn.commit()
            conn.close()

       
    if request.method=='POST' and "oano" in request.form and "save" not in request.form and "custcode" not in request.form:
        data=request.form
        oano=data["oano"]
        oahlist=[]
        oadtlist=[]
        conn=psycopg2.connect(**db_config)
        cur=conn.cursor()
        query=sql.SQL('select * from orderacceptancehdr where oano={}').format(sql.Literal(oano))
        cur.execute(query)
        rows=cur.fetchone()
        if rows!=None:    
            custcode=rows[2]
            query=sql.SQL('select * from custmast where custcode={}').format(sql.Literal(custcode))
            cur.execute(query)
            rows1=cur.fetchone()
            if rows:
                data_dict = {
                    'oadate':rows[1],
                    'custcode':rows[2],
                    'refno':rows[3],
                    'custname':rows1[2],
                    'address1':rows1[3],
                    'address2':rows1[4],
                    'address3':rows1[5],
                    'city':rows1[7],
                    'pincode':rows1[8],     
                    }
                oahlist.append(data_dict)
                query=sql.SQL('select * from oadetails where oano={}').format(sql.Literal(oano))
                cur.execute(query)
                rows2=cur.fetchall()
                print(rows2)
                if rows2:
                    for i in range(0,len(rows2)):
                        hh=rows2[i]
                        data_dict1={
                            'sr_no':hh[3],
                            'part_no':hh[4],
                            'part_desc':hh[5],
                            'unit':hh[6],
                            'qty':hh[7]-hh[13],
                            'rate':hh[8],
                            'discount':hh[9],
                            'hsn_cd':hh[10],
                            'ex_cd':hh[11],
                            'st_cd':hh[12],
                    
                        } 

                        oadtlist.append(data_dict1)
                print(oadtlist)
                conn.close()
                return jsonify([oahlist, oadtlist])
            
            
        else:
            conn.close()
            return "Order Does not Exist"
    
    return render_template("invmenu.html",excmslist=excmslist,stlist=stlist,invno=invno)

    
@app.route('/navigation')
def navigation():
    return render_template('navigation.html')




@app.route('/oaprint',methods=['GET','POST'])
def oaprint():
    html = render_template('index.html')
    
    # Convert HTML to PDF
    pdf = pdfkit.from_string(html, False)

    # Create response with PDF
    response = make_response(pdf)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = 'inline; filename=output.pdf'
    
    return render_template('oaprint.html')


if __name__=='__main__':
    app.run(debug=True,port=7000)
        
   
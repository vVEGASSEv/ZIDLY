from postgres_db import Row, translate

def test_row_compatible():
    r=Row(('id','name'),(1,'Test'))
    assert r[0]==r['id']==1 and dict(r)=={'id':1,'name':'Test'} and list(r)==[1,'Test']

def test_insert_translation():
    q,ret=translate('INSERT INTO users(name,email) VALUES(?,?)',('x','y'))
    assert ret and q=='INSERT INTO users(name,email) VALUES(%s,%s) RETURNING id'
    q,ret=translate('INSERT OR IGNORE INTO subscription_payments(business_id,reference) VALUES(?,?)',(1,'r'))
    assert ret and q.endswith('ON CONFLICT DO NOTHING RETURNING id')

def test_select_translation():
    assert translate("SELECT * FROM users WHERE email LIKE '%demo'",())[0].endswith("'%demo'")
    assert translate("SELECT * FROM users WHERE email LIKE ?",('%demo',))[0].endswith('LIKE %s')

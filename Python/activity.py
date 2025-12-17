from db import connection

def add_activity(username,action):
    conn = connection()
    if conn is None:
        return False , 'Database Connection Error'
    cur = conn.cursor()
    cur.execute("INSERT INTO activity_logs(username,action) VALUES(%s,%s)",(username,action))
    conn.commit()
    cur.close()
    conn.close()
    return True , 'Activity Log'
def get_activities(username=None):
    conn = connection()
    if conn is None:
        return []
    cur = conn.cursor()
    cur.execute("SELECT action , created_at FROM activity_logs WHERE username = %s ORDER BY created_at DESC",(username,))
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results
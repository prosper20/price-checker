import psycopg2
from psycopg2.extras import RealDictCursor

# 🔧 Update these based on your Odoo server config
DB_CONFIG = {
    "host": "ep-divine-darkness-adags2fc-pooler.c-2.us-east-1.aws.neon.tech",
    "port": 5432,
    "database": "neondb",
    "user": "neondb_owner",
    "password": "npg_POJbijm38aQN",
}

#psql 'postgresql://neondb_owner:npg_POJbijm38aQN@ep-divine-darkness-adags2fc-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require'
#

def get_connection():
    return psycopg2.connect(**DB_CONFIG, sslmode="require")
    # return psycopg2.connect(**DB_CONFIG)

def lookup_product_by_barcode(barcode: str):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    # Join product_product and product_template
    query = """
        SELECT 
            pt.name AS name,
            pt.list_price AS price,
            pt.description_sale AS description
        FROM product_product pp
        JOIN product_template pt ON pp.product_tmpl_id = pt.id
        WHERE pp.barcode = %s
        LIMIT 1;
    """

    cur.execute(query, (barcode,))
    product = cur.fetchone()
    cur.close()
    conn.close()
    return product

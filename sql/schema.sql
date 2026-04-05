DROP TABLE IF EXISTS retail_transactions;

CREATE TABLE retail_transactions (
    transaction_id TEXT PRIMARY KEY,
    order_date TEXT,
    region TEXT,
    state TEXT,
    city TEXT,
    segment TEXT,
    category TEXT,
    subcategory TEXT,
    quantity INTEGER,
    unit_price REAL,
    gross_sales REAL,
    discount_rate REAL,
    discount_amount REAL,
    net_sales REAL,
    cost REAL,
    profit REAL,
    shipping_cost REAL,
    profit_margin REAL
);

-- Inventory optimization schema
CREATE TABLE IF NOT EXISTS products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(150),
    category VARCHAR(100),
    unit_cost DECIMAL(10,2),
    lead_time_days INT,
    safety_stock_days INT
);

CREATE TABLE IF NOT EXISTS sales_transactions (
    transaction_id INT PRIMARY KEY,
    product_id INT,
    transaction_date DATE,
    qty_sold INT,
    revenue DECIMAL(12,2),
    warehouse VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS inventory_movements (
    movement_id INT PRIMARY KEY,
    product_id INT,
    movement_date DATE,
    opening_stock INT,
    received_qty INT,
    sold_qty INT,
    closing_stock INT,
    warehouse VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS inventory_health_summary (
    product_id INT,
    category VARCHAR(100),
    avg_daily_sales DECIMAL(10,2),
    stockout_events INT,
    overstock_days INT,
    holding_cost DECIMAL(12,2),
    recommended_reorder_point INT,
    recommended_order_qty INT
);

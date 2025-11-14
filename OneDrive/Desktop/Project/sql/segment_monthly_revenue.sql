WITH order_totals AS (
    SELECT
        o.order_id,
        o.user_id,
        DATE(substr(o.order_date, 1, 7) || "-01") AS order_month,
        SUM(oi.quantity * oi.item_price) AS gross_sales
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY o.order_id, o.user_id, order_month
),
payments_clean AS (
    SELECT p.order_id, p.amount
    FROM payments p
    WHERE p.status = 'paid'
)
SELECT
    u.segment,
    order_month,
    COUNT(DISTINCT ot.order_id) AS orders,
    SUM(pc.amount) AS collected_amount,
    ROUND(AVG(pc.amount), 2) AS avg_ticket
FROM order_totals ot
JOIN users u ON u.user_id = ot.user_id
JOIN payments_clean pc ON pc.order_id = ot.order_id
GROUP BY u.segment, order_month
ORDER BY order_month, collected_amount DESC;

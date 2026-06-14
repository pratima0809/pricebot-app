from flask import Flask, request
import mysql.connector

app = Flask(__name__)

DB_CONFIG = {
    "host": "db",
    "user": "pricebot",
    "password": "PriceBot123!",
    "database": "pricebot"
}

@app.route('/')
def home():

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    total_products = len(products)
    total_value = sum(float(p[3]) for p in products)

    avg_price = round(total_value / total_products, 2) if total_products else 0

    highest_price = max(float(p[3]) for p in products)
    lowest_price = min(float(p[3]) for p in products)

    regions = len(set([p[2] for p in products]))

    html = f"""
<!DOCTYPE html>
<html>
<head>

<title>PriceBot Dynamic Pricing Cloud</title>

<meta name="viewport" content="width=device-width, initial-scale=1">

<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

<link rel="stylesheet"
href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">

<style>

body {{
    background: #f4f7fb;
}}

.sidebar {{
    position: fixed;
    top: 0;
    left: 0;
    width: 240px;
    height: 100%;
    background: #111827;
    color: white;
    padding-top: 25px;
}}

.sidebar h3 {{
    text-align: center;
    margin-bottom: 30px;
}}

.sidebar a {{
    display: block;
    color: white;
    text-decoration: none;
    padding: 15px 25px;
}}

.sidebar a:hover {{
    background: #1f2937;
}}

.main {{
    margin-left: 250px;
    padding: 25px;
}}

.hero {{
    border-radius: 20px;
    padding: 35px;
    color: white;
    background: linear-gradient(
        -45deg,
        #0d6efd,
        #6610f2,
        #20c997,
        #0dcaf0
    );

    background-size: 400% 400%;
    animation: gradient 12s ease infinite;
}}

@keyframes gradient {{

0% {{
background-position:0% 50%;
}}

50% {{
background-position:100% 50%;
}}

100% {{
background-position:0% 50%;
}}

}}

.card-box {{
    background:white;
    border-radius:18px;
    padding:20px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.1);
    text-align:center;
    height:100%;
}}

.section {{
    background:white;
    border-radius:18px;
    padding:25px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.1);
    margin-top:25px;
}}

.status-online {{
    color:green;
    font-weight:bold;
}}

.footer {{
    text-align:center;
    margin-top:40px;
    color:#666;
}}

</style>

</head>

<body>

<div class="sidebar">

    <h3>☁ PriceBot</h3>

    <a href="#"><i class="bi bi-speedometer2"></i> Dashboard</a>

    <a href="#"><i class="bi bi-box"></i> Products</a>

    <a href="#"><i class="bi bi-currency-rupee"></i> Pricing Engine</a>

    <a href="#"><i class="bi bi-graph-up"></i> Analytics</a>

    <a href="#"><i class="bi bi-hdd-network"></i> Monitoring</a>

</div>

<div class="main">

<div class="hero">

    <h1>🚀 PriceBot Dynamic Pricing Cloud</h1>

    <p class="mb-0">
    AWS Cloud Based Retail Pricing Analytics Platform
    </p>

</div>

<div class="row mt-4">

<div class="col-md-2">
<div class="card-box">
<h6>Products</h6>
<h2>{total_products}</h2>
</div>
</div>

<div class="col-md-2">
<div class="card-box">
<h6>Inventory Value</h6>
<h4>₹ {total_value:,.0f}</h4>
</div>
</div>

<div class="col-md-2">
<div class="card-box">
<h6>Average Price</h6>
<h4>₹ {avg_price}</h4>
</div>
</div>

<div class="col-md-2">
<div class="card-box">
<h6>Highest</h6>
<h4>₹ {highest_price}</h4>
</div>
</div>

<div class="col-md-2">
<div class="card-box">
<h6>Lowest</h6>
<h4>₹ {lowest_price}</h4>
</div>
</div>

<div class="col-md-2">
<div class="card-box">
<h6>Regions</h6>
<h2>{regions}</h2>
</div>
</div>

</div>

<div class="section">

<h3>⚙ Dynamic Pricing Control Panel</h3>

<form action="/update_price" method="post">

<div class="row">

<div class="col-md-4">

<label class="form-label">Product</label>

<select class="form-select" name="product_id">
"""
    for product in products:

        html += f"""
<option value="{product[0]}">
{product[0]} - {product[1]}
</option>
"""

    html += """
</select>

</div>

<div class="col-md-3">

<label class="form-label">Action</label>

<select class="form-select" name="action">

<option value="increase">
Increase
</option>

<option value="decrease">
Decrease
</option>

</select>

</div>

<div class="col-md-3">

<label class="form-label">Amount (₹)</label>

<input
type="number"
class="form-control"
name="amount"
required>

</div>

<div class="col-md-2 d-flex align-items-end">

<button
class="btn btn-primary w-100"
type="submit">

Update

</button>

</div>

</div>

</form>

</div>

<div class="section">

<h3>📦 Products Database</h3>

<input
class="form-control mb-3"
placeholder="Search Product (UI only)">

<table class="table table-striped table-hover">

<thead class="table-dark">

<tr>

<th>ID</th>
<th>Product</th>
<th>Region</th>
<th>Price</th>
<th>Category</th>
<th>Updated</th>

</tr>

</thead>

<tbody>
"""

    for product in products:

        category = "Budget"

        if float(product[3]) > 30000:
            category = "Premium"

        elif float(product[3]) > 10000:
            category = "Standard"

        html += f"""
<tr>

<td>{product[0]}</td>

<td>{product[1]}</td>

<td>{product[2]}</td>

<td>₹ {product[3]}</td>

<td>
<span class="badge bg-primary">
{category}
</span>
</td>

<td>{product[4]}</td>

</tr>
"""

    html += """
</tbody>
</table>

</div>

<div class="section">

<h3>🖥 System Health Dashboard</h3>

<div class="row">

<div class="col-md-4">

<div class="card-box">

<h5>Web Server</h5>

<p class="status-online">
ONLINE
</p>

</div>

</div>

<div class="col-md-4">

<div class="card-box">

<h5>Database</h5>

<p class="status-online">
CONNECTED
</p>

</div>

</div>

<div class="col-md-4">

<div class="card-box">

<h5>AWS EC2</h5>

<p class="status-online">
RUNNING
</p>

</div>

</div>

</div>

</div>

<div class="footer">

<hr>

<h5>PriceBot Dynamic Pricing Cloud</h5>

<p>
ITM Skills University • AWS Cloud Computing Project
</p>

<p>
Built with Flask + MySQL + AWS EC2
</p>

</div>

</div>

</body>

</html>
"""

    cursor.close()
    conn.close()

    return html


@app.route('/update_price', methods=['POST'])
def update_price():

    product_id = request.form['product_id']
    action = request.form['action']
    amount = float(request.form['amount'])

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    if action == "increase":

        cursor.execute(
            "UPDATE products SET price = price + %s WHERE id = %s",
            (amount, product_id)
        )

    else:

        cursor.execute(
            "UPDATE products SET price = price - %s WHERE id = %s",
            (amount, product_id)
        )

    conn.commit()

    cursor.close()
    conn.close()

    return """
    <html>
    <head>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>

    <body class="container mt-5">

    <div class="alert alert-success">

    <h3>
    Price Updated Successfully ✅
    </h3>

    </div>

    <a href="/" class="btn btn-primary">
    Return To Dashboard
    </a>

    </body>

    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

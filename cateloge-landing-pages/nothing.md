# Flask + JavaScript Product Search Engine
## Complete Practical Tutorial — Kitchen Product Catalogue

**Technology:** Python, Flask, HTML, CSS, Vanilla JavaScript  
**Project:** Kitchen Product Search Page  
**Data:** 74 product images  
**Architecture:** Flask Blueprint + Python Data Module + JavaScript DOM

---

# 1. Project Objective

Build a product search page where customers can:

- View all kitchen products.
- Search products by name.
- Search products by category.
- See matching products instantly.
- Hide products that do not match.
- Clear the search and display all products again.

### How it works

The Python module stores product information.

Flask loads the product data and sends it to the HTML template.

JavaScript reads the customer's search input and filters the displayed product cards.

**Important:** This first version uses client-side search. It does not require a database or a Flask request for every search.

---

# 2. Project Architecture

Create this folder structure:

```text
kitchen_catalog/
│
├── app.py
├── run.py
│
├── data/
│   ├── __init__.py
│   └── products_data.py
│
├── routes/
│   ├── __init__.py
│   └── product_routes.py
│
├── templates/
│   └── product_search.html
│
└── static/
    ├── css/
    │   └── product_search.css
    │
    ├── js/
    │   └── search.js
    │
    └── images/
        └── products-img/
            ├── glass.jpg
            ├── pot.jpg
            ├── plate.jpg
            └── ... (remaining images)
```

### Responsibilities

| Module | Responsibility |
|---|---|
| `products_data.py` | Stores product dictionaries |
| `product_routes.py` | Handles the Flask route |
| `app.py` | Creates Flask app and registers Blueprint |
| `product_search.html` | Displays search input and products |
| `search.js` | Handles search input and DOM filtering |
| `product_search.css` | Styles the page |

---

# 3. Phase 1 — Prepare Product Images

Put all 74 images inside:

```text
static/images/products-img/
```

Use meaningful filenames.

Example:

```text
glass-water-bottle.jpg
steel-cooking-pot.jpg
ceramic-dinner-plate.jpg
kitchen-knife.jpg
storage-container.jpg
```

Avoid filenames such as:

```text
IMG_001.jpg
IMG_002.jpg
IMG_003.jpg
```

Meaningful filenames make your project easier to maintain.

---

# 4. Phase 2 — Create Product Data Module

File: `data/products_data.py`

Create a list of dictionaries.

Each dictionary represents one product.

```python
products = [

    {
        "id": 1,
        "name": "Glass Water Bottle",
        "category": "Kitchen",
        "image": "images/products-img/glass-water-bottle.jpg"
    },

    {
        "id": 2,
        "name": "Steel Cooking Pot",
        "category": "Cookware",
        "image": "images/products-img/steel-cooking-pot.jpg"
    },

    {
        "id": 3,
        "name": "Ceramic Dinner Plate",
        "category": "Dinnerware",
        "image": "images/products-img/ceramic-dinner-plate.jpg"
    }

]


def get_all_products():
    return products
```

### Your task

Add all 74 products using the same dictionary structure.

Remember:

- Every product needs a unique ID.
- Product names should be meaningful.
- Categories should be consistent.
- Image paths must match actual filenames.

Example categories:

```text
Kitchen
Cookware
Dinnerware
Storage
Appliances
Utensils
```

**Engineering concept:** A Python dictionary stores structured product information. The list groups multiple products together. This is currently in-memory data, not a persistent database.

---

# 5. Phase 3 — Create Flask Product Route

File: `routes/product_routes.py`

```python
from flask import Blueprint, render_template

from data.products_data import get_all_products


product_bp = Blueprint(
    "product",
    __name__
)


@product_bp.route("/products")
def show_products():

    products = get_all_products()

    return render_template(
        "product_search.html",
        products=products
    )
```

### Understand the route

1. Flask receives a request for `/products`.
2. The route calls `get_all_products()`.
3. The Python module returns the product list.
4. Flask passes the list into the Jinja template.
5. The template renders the product cards.

---

# 6. Phase 4 — Register Blueprint

File: `app.py`

```python
from flask import Flask

from routes.product_routes import product_bp


def create_app():

    app = Flask(__name__)

    app.register_blueprint(
        product_bp
    )

    return app
```

File: `run.py`

```python
from app import create_app

app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
```

Run the application:

```bash
python run.py
```

Open:

```text
http://127.0.0.1:5000/products
```

---

# 7. Phase 5 — Create HTML Product Search Page

File: `templates/product_search.html`

```html
<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>Kitchen Product Search</title>

    <link rel="stylesheet"
          href="{{ url_for('static', filename='css/product_search.css') }}">

</head>

<body>

    <header>

        <h1>Kitchen Catalogue</h1>

        <p>Find your favourite kitchen products</p>

    </header>


    <main>

        <!-- Search Section -->

        <section class="search-section">

            <input
                type="text"
                id="searchInput"
                placeholder="Search products..."
                autocomplete="off"
            >

            <button id="clearSearch">
                Clear
            </button>

        </section>


        <!-- Product Section -->

        <section class="product-section">

            <div class="product-container"
                 id="productContainer">

                {% for product in products %}

                <article
                    class="product-card"
                    data-name="{{ product.name | lower }}"
                    data-category="{{ product.category | lower }}"
                >

                    <img src="{{ url_for('static', filename=product.image) }}"
                        alt="{{ product.name }}">

                    <h3>{{ product.name }}</h3>

                    <p>{{ product.category }}</p>

                </article>

                {% endfor %}

            </div>


            <p id="noResults" hidden>
                No products found.
            </p>

        </section>

    </main>


    <script src="{{ url_for('static', filename='js/search.js') }}"></script>

</body>

</html>
```

### Important HTML concepts

- `id="searchInput"` identifies the input field.
- `class="product-card"` identifies each product card.
- `data-name` stores the searchable product name.
- `data-category` stores the searchable category.
- Jinja's `for` loop creates all product cards.
- `hidden` initially hides the no-results message.

---

# 8. Phase 6 — Understand JavaScript Input

File: `static/js/search.js`

First, understand how JavaScript receives customer input.

```javascript
const searchInput = document.getElementById("searchInput");

searchInput.addEventListener("input", function () {

    const searchValue = searchInput.value;

    console.log(searchValue);

});
```

### What happens?

1. `getElementById()` selects the search input.
2. `addEventListener()` listens for typing.
3. The `input` event runs whenever the value changes.
4. `.value` reads what the customer typed.
5. `console.log()` displays the value in the browser console.

Try typing:

```text
glass
steel
plate
```

Open browser developer tools and inspect the Console.

**Your first objective:** Understand how user input reaches JavaScript before implementing filtering.

---

# 9. Phase 7 — Implement Product Filtering

Now implement the complete search logic.

File: `static/js/search.js`

```javascript
const searchInput = document.getElementById("searchInput");

const productCards = document.querySelectorAll(".product-card");

const clearButton = document.getElementById("clearSearch");

const noResults = document.getElementById("noResults");


searchInput.addEventListener("input", function () {

    const searchValue = searchInput.value
        .toLowerCase()
        .trim();

    let visibleProducts = 0;


    productCards.forEach(function (card) {

        const productName = card.dataset.name;

        const productCategory = card.dataset.category;


        if (
            productName.includes(searchValue) ||
            productCategory.includes(searchValue)
        ) {

            card.style.display = "";

            visibleProducts++;

        } else {

            card.style.display = "none";

        }

    });


    noResults.hidden = visibleProducts !== 0;

});


// Clear Search

clearButton.addEventListener("click", function () {

    searchInput.value = "";

    searchInput.dispatchEvent(
        new Event("input")
    );

});
```

### Understand the search logic

| JavaScript | Purpose |
|---|---|
| `getElementById()` | Selects an HTML element |
| `querySelectorAll()` | Selects all product cards |
| `addEventListener()` | Listens for user actions |
| `.value` | Reads user input |
| `.toLowerCase()` | Makes search case-insensitive |
| `.trim()` | Removes surrounding spaces |
| `dataset.name` | Reads product name from HTML |
| `includes()` | Checks whether text matches |
| `style.display` | Shows or hides a product |

### Example

Customer searches:

```text
steel
```

Product data:

```text
Glass Water Bottle
Steel Cooking Pot
Ceramic Dinner Plate
Steel Kitchen Spoon
```

Expected result:

```text
Steel Cooking Pot
Steel Kitchen Spoon
```

---

# 10. Phase 8 — Basic CSS

File: `static/css/product_search.css`

```css
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #f5f5f5;
}

header {
    text-align: center;
    padding: 35px;
}

.search-section {
    display: flex;
    justify-content: center;
    gap: 10px;
    margin: 25px;
}

#searchInput {
    width: 350px;
    padding: 13px;
    border: 1px solid #ccc;
    border-radius: 8px;
}

button {
    padding: 12px 20px;
    border: none;
    border-radius: 8px;
    cursor: pointer;
}

.product-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 20px;
    padding: 25px;
}

.product-card {
    background: white;
    padding: 15px;
    border-radius: 10px;
    text-align: center;
}

.product-card img {
    width: 100%;
    height: 200px;
    object-fit: contain;
}

.product-card h3 {
    margin-top: 12px;
}

.product-card p {
    margin-top: 8px;
    color: #666;
}

#noResults {
    text-align: center;
    padding: 30px;
}
```

---

# 11. Phase 9 — Testing Checklist

Test your search engine manually.

| Test | Input | Expected result |
|---|---|---|
| Product search | `glass` | Glass products |
| Category search | `cookware` | Cookware products |
| Uppercase | `STEEL` | Steel products |
| Partial search | `cook` | Matching products |
| Empty search | Empty input | All products |
| Invalid search | `xyz123` | No products found |
| Clear button | Click Clear | All products return |
| Spaces | `  steel  ` | Steel products |

Also check:

- All 74 images load correctly.
- No duplicate product IDs.
- No broken image paths.
- Search works on mobile.
- Browser console has no errors.

---

# 12. Phase 10 — Advanced Improvements

Do not implement everything immediately. Complete the first version first.

| Level | Feature | Technology |
|---|---|---|
| 1 | Product name search | JavaScript DOM |
| 2 | Category filtering | JavaScript DOM |
| 3 | Search + category combination | JavaScript |
| 4 | Sort by name | JavaScript |
| 5 | Product count | JavaScript |
| 6 | Debounced search | JavaScript |
| 7 | Search by keywords | Python data + JavaScript |
| 8 | Pagination | JavaScript or Flask |
| 9 | Database-backed search | Flask + MySQL |
| 10 | Admin product management | Flask CRUD + MySQL |

### Future architecture

For a larger catalogue:

```text
Customer Input
      |
      v
JavaScript Fetch API
      |
      v
Flask Search Route
      |
      v
Product Search Service
      |
      v
Product Repository
      |
      v
MySQL Database
      |
      v
JSON Response
      |
      v
JavaScript Updates Product Cards
```

This is a different architecture from the first client-side version. You do not need it for only 74 products.

---

# 13. Final Engineering Understanding

Remember these responsibilities:

**Python Data Module**
- Stores product dictionaries.
- Provides product information.

**Flask Route**
- Receives the page request.
- Calls the data module.
- Sends products to Jinja.

**HTML + Jinja**
- Creates product cards.
- Makes product information available in the DOM.

**JavaScript**
- Receives user input.
- Compares the search text with product information.
- Updates the visible product cards.

## Your Development Order

```text
STEP 1: Organize 74 images
        |
STEP 2: Create product dictionaries
        |
STEP 3: Create Flask Blueprint
        |
STEP 4: Register Blueprint
        |
STEP 5: Render products using Jinja
        |
STEP 6: Build HTML search input
        |
STEP 7: Capture user input using JavaScript
        |
STEP 8: Implement search filtering
        |
STEP 9: Style the page
        |
STEP 10: Test all 74 products
        |
STEP 11: Add advanced features
```

**Final rule:** Build one working feature at a time. Do not add MySQL, APIs, or machine learning just to make a simple 74-product search engine look advanced.

import streamlit as st

# -----------------------------
# PAGE SETTINGS
# -----------------------------
st.set_page_config(
    page_title="StudentLoop",
    page_icon="🔁",
    layout="wide"
)

# -----------------------------
# DESIGN
# -----------------------------
st.markdown("""
<style>
    .stApp {
        background-color: #F7F7F2;
    }

    h1, h2, h3 {
        color: #263B35;
    }

    .main-title {
        font-size: 46px;
        font-weight: 750;
        color: #263B35;
        margin-bottom: 0;
    }

    .tagline {
        font-size: 19px;
        color: #718477;
        margin-top: 5px;
    }

    .intro {
        background-color: #E8EEE7;
        padding: 28px;
        border-radius: 16px;
        margin-top: 20px;
        margin-bottom: 25px;
    }

    .product-name {
        font-size: 19px;
        font-weight: 650;
        color: #263B35;
    }

    .product-price {
        font-size: 21px;
        font-weight: 700;
        color: #526F5B;
    }

    div.stButton > button {
        background-color: #526F5B;
        color: white;
        border-radius: 9px;
        border: none;
    }

    div.stButton > button:hover {
        background-color: #263B35;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# SAMPLE PRODUCTS
# -----------------------------
if "products" not in st.session_state:
    st.session_state.products = [
        {
            "id": 1,
            "name": "City Bike",
            "category": "Bikes & Transport",
            "price": 450,
            "condition": "Good",
            "location": "Odense (demo)",
            "emoji": "🚲"
        },
        {
            "id": 2,
            "name": "Study Desk",
            "category": "Bedroom & Furniture",
            "price": 250,
            "condition": "Very good",
            "location": "Aarhus (demo)",
            "emoji": "🪑"
        },
        {
            "id": 3,
            "name": "Kitchen Starter Set",
            "category": "Kitchen",
            "price": 150,
            "condition": "Good",
            "location": "Copenhagen (demo)",
            "emoji": "🍳"
        },
        {
            "id": 4,
            "name": "Desk Lamp",
            "category": "Study Essentials",
            "price": 75,
            "condition": "Very good",
            "location": "Odense (demo)",
            "emoji": "💡"
        },
        {
            "id": 5,
            "name": "Single Bed Frame",
            "category": "Bedroom & Furniture",
            "price": 300,
            "condition": "Good",
            "location": "Aarhus (demo)",
            "emoji": "🛏️"
        },
        {
            "id": 6,
            "name": "Textbooks Bundle",
            "category": "Study Essentials",
            "price": 100,
            "condition": "Good",
            "location": "Copenhagen (demo)",
            "emoji": "📚"
        }
    ]

if "reservations" not in st.session_state:
    st.session_state.reservations = []

# -----------------------------
# HEADER
# -----------------------------
st.markdown(
    '<p class="main-title">StudentLoop 🔁</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="tagline">Find. Buy. Loop. Survive uni.</p>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="intro">
    <h2>Student life, made easier.</h2>
    <p>
        Find affordable second-hand essentials from other students.
        Buy what you need, sell what you no longer use, and keep things in the loop.
    </p>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# NAVIGATION
# -----------------------------
explore_tab, sell_tab, how_tab = st.tabs(
    ["🔎 Explore products", "＋ Sell an item", "ℹ️ How it works"]
)

# -----------------------------
# EXPLORE PRODUCTS
# -----------------------------
with explore_tab:

    st.subheader("Find what you need")

    categories = [
        "All categories",
        "Bikes & Transport",
        "Bedroom & Furniture",
        "Kitchen",
        "Study Essentials",
        "Everyday Essentials",
        "Starter Kits & Bundles"
    ]

    col1, col2 = st.columns([2, 1])

    with col1:
        search = st.text_input(
            "Search products",
            placeholder="Try bike, desk, lamp..."
        )

    with col2:
        selected_category = st.selectbox(
            "Category",
            categories
        )

    filtered_products = st.session_state.products

    if search:
        filtered_products = [
            p for p in filtered_products
            if search.lower() in p["name"].lower()
        ]

    if selected_category != "All categories":
        filtered_products = [
            p for p in filtered_products
            if p["category"] == selected_category
        ]

    st.write(f"**{len(filtered_products)} products available**")

    if not filtered_products:
        st.info("No products found. Try another search.")

    else:
        product_columns = st.columns(3)

        for index, product in enumerate(filtered_products):
            with product_columns[index % 3]:
                with st.container(border=True):
                    st.markdown(
                        f"<div style='font-size:55px; text-align:center;'>"
                        f"{product['emoji']}</div>",
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"<p class='product-name'>{product['name']}</p>",
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"<p class='product-price'>{product['price']} DKK</p>",
                        unsafe_allow_html=True
                    )

                    st.caption(product["category"])
                    st.caption(
                        f"Condition: {product['condition']}"
                    )
                    st.caption(product["location"])

                    if st.button(
                        "Request reservation",
                        key=f"reserve_{product['id']}"
                    ):
                        if product["id"] not in st.session_state.reservations:
                            st.session_state.reservations.append(
                                product["id"]
                            )
                            st.success("Reservation request created!")
                        else:
                            st.info("You have already requested this item.")

# -----------------------------
# SELL AN ITEM
# -----------------------------
with sell_tab:

    st.subheader("Give your item a new life")
    st.write("Have something you no longer need? List it on StudentLoop.")

    with st.form("sell_form"):

        item_name = st.text_input(
            "Product name",
            placeholder="e.g. Office chair"
        )

        item_category = st.selectbox(
            "Category",
            categories[1:]
        )

        item_price = st.number_input(
            "Price (DKK)",
            min_value=1,
            max_value=10000,
            value=100
        )

        item_condition = st.selectbox(
            "Condition",
            ["New", "Very good", "Good", "Used"]
        )

        item_location = st.text_input(
            "City",
            placeholder="e.g. Odense"
        )

        submitted = st.form_submit_button("Publish listing")

        if submitted:
            if item_name.strip() and item_location.strip():

                new_product = {
                    "id": max(
                        [p["id"] for p in st.session_state.products],
                        default=0
                    ) + 1,
                    "name": item_name.strip(),
                    "category": item_category,
                    "price": int(item_price),
                    "condition": item_condition,
                    "location": item_location.strip(),
                    "emoji": "📦"
                }

                st.session_state.products.append(new_product)
                st.success("Your item has been added to StudentLoop!")

            else:
                st.error("Please enter a product name and city.")

# -----------------------------
# HOW IT WORKS
# -----------------------------
with how_tab:

    st.subheader("Simple, student-to-student.")

    st.markdown("""
    **1. Find an item**

    Explore products and discover affordable essentials from other students.

    **2. Request a reservation**

    Send a reservation request to the seller.

    **3. Wait for the seller**

    The seller has 48 hours to accept or reject your request.

    **4. Meet and exchange**

    If accepted, the buyer and seller arrange payment and collection directly.

    **5. Keep it in the loop**

    Give your items a second life instead of throwing them away.
    """)

    st.info(
        "StudentLoop is free to use. Payments are arranged directly "
        "between buyers and sellers."
    )

    st.caption(
        "University email verification is planned for the platform. "
        "It is not active in this prototype."
    )

# -----------------------------
# FOOTER
# -----------------------------
st.divider()

st.markdown(
    "<p style='text-align:center; color:#718477;'>"
    "StudentLoop · Find. Buy. Loop. Survive uni."
    "</p>",
    unsafe_allow_html=True
)

st.caption(
    "Prototype version – sample listings are for demonstration only."
)

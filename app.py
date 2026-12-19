
import streamlit as st

st.set_page_config(
    page_title="StudentLoop",
    page_icon="S",
    layout="wide"
)

# -----------------------------
# PAGE DESIGN
# -----------------------------

st.markdown("""
<style>
.stApp {
    background-color: #F7F7F2;
    color: #263B35;
}

.stApp, .stApp p, .stApp label,
.stApp h1, .stApp h2, .stApp h3,
.stApp span, .stApp div,
[data-testid="stCaptionContainer"] {
    color: #263B35;
}

.main-title {
    font-size: 44px;
    font-weight: 750;
    color: #263B35;
    margin-bottom: 0;
}

.tagline {
    font-size: 18px;
    color: #718477 !important;
    margin-top: 4px;
}

.hero {
    background-color: #E8EEE7;
    padding: 35px;
    border-radius: 16px;
    margin: 25px 0;
}

.hero h2 {
    color: #263B35;
    font-size: 30px;
}

.hero p {
    color: #526F5B;
    font-size: 16px;
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: white !important;
    color: #263B35 !important;
    border: 1px solid #D5DDD4 !important;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: white !important;
    color: #263B35 !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #263B35 !important;
}

.stTabs [data-baseweb="tab"] {
    color: #263B35 !important;
}

.stTabs [aria-selected="true"] {
    color: #526F5B !important;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background-color: #526F5B;
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background-color: #263B35;
    color: white !important;
}

.product-card {
    background-color: white;
    border: 1px solid #E1E5DD;
    border-radius: 13px;
    padding: 18px;
    margin-bottom: 15px;
}

.product-name {
    font-size: 19px;
    font-weight: 650;
    color: #263B35;
}

.product-price {
    font-size: 20px;
    font-weight: 700;
    color: #526F5B;
}

.empty-state {
    background-color: #E8EEE7;
    padding: 30px;
    border-radius: 14px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# TEMPORARY SESSION DATA
# -----------------------------

if "products" not in st.session_state:
    st.session_state.products = []

if "reservations" not in st.session_state:
    st.session_state.reservations = []


categories = [
    "Bikes & Transport",
    "Bedroom & Furniture",
    "Kitchen",
    "Study Essentials",
    "Everyday Essentials",
    "Starter Kits & Bundles"
]


# -----------------------------
# HEADER
# -----------------------------

st.markdown(
    '<p class="main-title">StudentLoop</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="tagline">Find. Buy. Loop. Survive uni.</p>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="hero">
    <h2>Student life, made easier.</h2>
    <p>
        Buy and sell second-hand essentials with other students.
        Find what you need, save money and give your items a new life.
    </p>
</div>
""", unsafe_allow_html=True)


# -----------------------------
# NAVIGATION
# -----------------------------

explore_tab, sell_tab, how_tab = st.tabs([
    "Explore products",
    "Sell an item",
    "How it works"
])


# -----------------------------
# EXPLORE PRODUCTS
# -----------------------------

with explore_tab:

    st.subheader("Find what you need")

    col1, col2 = st.columns([2, 1])

    with col1:
        search = st.text_input(
            "Search products",
            placeholder="What are you looking for?"
        )

    with col2:
        selected_category = st.selectbox(
            "Category",
            ["All categories"] + categories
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

    st.write(f"{len(filtered_products)} products available")

    if not filtered_products:

        st.markdown("""
        <div class="empty-state">
            <h3>No listings yet</h3>
            <p>
                Be the first to give an item a new life.
                Publish your first listing on StudentLoop.
            </p>
        </div>
        """, unsafe_allow_html=True)

    else:

        product_columns = st.columns(3)

        for index, product in enumerate(filtered_products):

            with product_columns[index % 3]:

                with st.container(border=True):

                    if product["image"]:
                        st.image(
                            product["image"],
                            use_container_width=True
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
                    st.caption("Condition: " + product["condition"])
                    st.caption("Location: " + product["location"])

                    if st.button(
                        "Request reservation",
                        key=f"reserve_{product['id']}"
                    ):

                        if product["id"] not in st.session_state.reservations:
                            st.session_state.reservations.append(
                                product["id"]
                            )
                            st.success("Request created!")
                        else:
                            st.info("Request already created.")


# -----------------------------
# SELL AN ITEM
# -----------------------------

with sell_tab:

    st.subheader("Sell an item")
    st.write(
        "Give your unused items a second life by selling them to another student."
    )

    with st.form("sell_form"):

        item_name = st.text_input("Product name")

        item_category = st.selectbox(
            "Category",
            categories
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
            placeholder="Enter your city"
        )

        item_image = st.file_uploader(
            "Product photo",
            type=["jpg", "jpeg", "png", "webp"]
        )

        submitted = st.form_submit_button("Publish listing")

        if submitted:

            if item_name.strip() and item_location.strip() and item_image:

                new_product = {
                    "id": len(st.session_state.products) + 1,
                    "name": item_name.strip(),
                    "category": item_category,
                    "price": int(item_price),
                    "condition": item_condition,
                    "location": item_location.strip(),
                    "image": item_image.getvalue()
                }

                st.session_state.products.append(new_product)

                st.success("Your listing has been created!")

            else:
                st.error(
                    "Please enter the product name, city and a photo."
                )


# -----------------------------
# HOW IT WORKS
# -----------------------------

with how_tab:

    st.subheader("How StudentLoop works")

    st.markdown("""
    **1. Find an item**

    Explore products and discover affordable essentials from other students.

    **2. Request a reservation**

    Send a reservation request to the seller.

    **3. Wait for confirmation**

    The seller has 48 hours to accept or reject the request.

    **4. Meet and exchange**

    If accepted, buyer and seller arrange payment and collection directly.

    **5. Give items a second life**

    Keep useful products in circulation instead of throwing them away.
    """)

    st.info(
        "StudentLoop is free to use. Payments are arranged directly "
        "between buyers and sellers."
    )

    st.caption(
        "University email verification is planned but not yet active."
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

st.caption("StudentLoop prototype")



import streamlit as st

# =====================================
# STUDENTLOOP
# =====================================

st.set_page_config(
    page_title="StudentLoop",
    page_icon="S",
    layout="wide"
)

# =====================================
# DESIGN
# =====================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background-color: #F7F6F2;
    color: #263B35;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label {
    color: #263B35;
    font-family: 'DM Sans', sans-serif;
}

.brand {
    font-size: 32px;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #263B35;
}

.brand-dot {
    color: #C77C55;
}

.tagline {
    color: #718078;
    font-size: 14px;
}

.hero {
    background: #E8EBE4;
    border-radius: 20px;
    padding: 48px;
    margin: 30px 0;
}

.hero-title {
    font-size: clamp(36px, 5vw, 58px);
    line-height: 1.15;
    font-weight: 800;
    letter-spacing: -2px;
    color: #263B35;
}

.hero-description {
    font-size: 16px;
    line-height: 1.7;
    color: #65756B;
    margin-top: 20px;
}

.section-title {
    font-size: 27px;
    font-weight: 750;
    letter-spacing: -0.8px;
    color: #263B35;
    margin-bottom: 15px;
}

.category-card {
    background: white;
    border: 1px solid #E8E8E1;
    border-radius: 13px;
    padding: 20px;
    min-height: 90px;
    margin-bottom: 12px;
}

.category-card p {
    color: #263B35;
    font-weight: 700;
    font-size: 16px;
    margin: 0;
}

.category-card small {
    color: #879188;
    font-size: 11px;
    letter-spacing: 1px;
}

.product-name {
    font-size: 18px;
    font-weight: 700;
    color: #263B35;
}

.product-price {
    font-size: 20px;
    font-weight: 800;
    color: #526F5B;
}

.empty-box {
    background: white;
    border: 1px dashed #C9D0C7;
    border-radius: 15px;
    padding: 40px 20px;
    text-align: center;
}

.empty-box h3 {
    color: #263B35;
}

.empty-box p {
    color: #78857C;
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: white !important;
    color: #263B35 !important;
    border: 1px solid #DADFD7 !important;
    border-radius: 9px !important;
}

.stTextInput input::placeholder {
    color: #929C93 !important;
    opacity: 1 !important;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: white !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #263B35 !important;
}

.stTextInput label,
.stSelectbox label,
.stNumberInput label,
.stFileUploader label {
    color: #526158 !important;
}

.stTabs [data-baseweb="tab"] {
    color: #526158 !important;
}

.stTabs [aria-selected="true"] {
    color: #263B35 !important;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: #263B35;
    color: white !important;
    border: 1px solid #263B35;
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #526F5B;
    border-color: #526F5B;
    color: white !important;
}

.footer {
    color: #879188;
    font-size: 12px;
    text-align: center;
    padding-top: 20px;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# SESSION DATA
# =====================================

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


# =====================================
# HEADER
# =====================================

st.markdown(
    '<div class="brand">StudentLoop<span class="brand-dot">.</span></div>'
    '<div class="tagline">Find. Buy. Loop. Survive uni.</div>',
    unsafe_allow_html=True
)

st.divider()


# =====================================
# HERO
# =====================================

st.markdown("""
<div class="hero">
    <div class="hero-title">
        New place?<br>
        <span style="color:#C77C55; font-style:italic;">
            New stuff?
        </span><br>
        No big spending.
    </div>

    <div class="hero-description">
        Find what you need. Sell what you don't.
        Keep the student life going.
    </div>
</div>
""", unsafe_allow_html=True)


# =====================================
# NAVIGATION
# =====================================

page = st.radio(
    "Navigation",
    ["Explore", "Sell an item", "How it works"],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()


# =====================================
# EXPLORE PAGE
# =====================================

if page == "Explore":

    st.markdown(
        '<div class="section-title">Explore categories</div>',
        unsafe_allow_html=True
    )

    category_names = [
        ("Bikes & Transport", "GET AROUND"),
        ("Bedroom & Furniture", "MAKE IT HOME"),
        ("Kitchen", "COOK & EAT"),
        ("Study Essentials", "STUDY SMART"),
        ("Everyday Essentials", "DAILY LIFE"),
        ("Starter Kits & Bundles", "READY TO GO")
    ]

    category_cols = st.columns(3)

    for i, (name, subtitle) in enumerate(category_names):

        with category_cols[i % 3]:

            st.markdown(
                f"""
                <div class="category-card">
                    <p>{name}</p>
                    <small>{subtitle}</small>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")

    st.markdown(
        '<div class="section-title">Find your next essential</div>',
        unsafe_allow_html=True
    )

    search_col, category_col = st.columns([2, 1])

    with search_col:
        search = st.text_input(
            "Search products",
            placeholder="Search bikes, furniture, books..."
        )

    with category_col:
        selected_category = st.selectbox(
            "Filter by category",
            ["All categories"] + categories
        )

    filtered = st.session_state.products

    if search:
        filtered = [
            p for p in filtered
            if search.lower() in p["name"].lower()
        ]

    if selected_category != "All categories":
        filtered = [
            p for p in filtered
            if p["category"] == selected_category
        ]

    st.caption(f"{len(filtered)} listings available")

    if not filtered:

        st.markdown("""
        <div class="empty-box">
            <h3>No listings just yet</h3>
            <p>
                Be the first to list something on StudentLoop.
                Someone else might need exactly what you no longer use.
            </p>
        </div>
        """, unsafe_allow_html=True)

    else:

        cols = st.columns(3)

        for i, product in enumerate(filtered):

            with cols[i % 3]:

                with st.container(border=True):

                    st.image(
                        product["image"],
                        use_container_width=True
                    )

                    st.markdown(
                        f"<div class='product-name'>{product['name']}</div>",
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"<div class='product-price'>{product['price']} DKK</div>",
                        unsafe_allow_html=True
                    )

                    st.caption(product["category"])
                    st.caption(
                        f"{product['condition']} · {product['location']}"
                    )

                    if st.button(
                        "Request reservation",
                        key=f"reserve_{product['id']}",
                        use_container_width=True
                    ):

                        if product["id"] not in st.session_state.reservations:
                            st.session_state.reservations.append(
                                product["id"]
                            )
                            st.success("Demo request created!")

                        else:
                            st.info("Request already created.")


# =====================================
# SELL AN ITEM
# =====================================

elif page == "Sell an item":

    st.markdown(
        '<div class="section-title">List something for sale</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Give your unused items a second life. "
        "Add the details below to create your listing."
    )

    with st.form("listing_form"):

        name = st.text_input(
            "Product name",
            placeholder="e.g. White study desk"
        )

        category = st.selectbox(
            "Category",
            categories
        )

        col1, col2 = st.columns(2)

        with col1:
            price = st.number_input(
                "Price (DKK)",
                min_value=1,
                max_value=10000,
                value=100
            )

        with col2:
            condition = st.selectbox(
                "Condition",
                ["New", "Very good", "Good", "Used"]
            )

        location = st.text_input(
            "City",
            placeholder="Enter your city"
        )

        image = st.file_uploader(
            "Upload product photo",
            type=["jpg", "jpeg", "png", "webp"]
        )

        submit = st.form_submit_button(
            "Publish listing",
            use_container_width=True
        )

        if submit:

            if name.strip() and location.strip() and image:

                new_product = {
                    "id": max(
                        [p["id"] for p in st.session_state.products],
                        default=0
                    ) + 1,
                    "name": name.strip(),
                    "category": category,
                    "price": int(price),
                    "condition": condition,
                    "location": location.strip(),
                    "image": image.getvalue()
                }

                st.session_state.products.append(new_product)

                st.success("Your listing has been created!")

            else:
                st.error(
                    "Please complete the name, city and product photo."
                )


# =====================================
# HOW IT WORKS
# =====================================

elif page == "How it works":

    st.markdown(
        '<div class="section-title">How StudentLoop works</div>',
        unsafe_allow_html=True
    )

    st.write(
        "A simple way for students to buy and sell essentials."
    )

    st.markdown("""
    **01 — Find**

    Browse second-hand products from other students.

    **02 — Request**

    Send a reservation request for an item.

    **03 — Confirm**

    The seller has 48 hours to accept or reject your request.

    **04 — Exchange**

    Buyer and seller arrange payment and collection directly.

    **05 — Reuse**

    Give useful products a second life.
    """)

    st.info(
        "StudentLoop is free to use. Payments are arranged directly "
        "between buyers and sellers."
    )

    st.caption(
        "University email verification is planned for a future version."
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    '<div class="footer">'
    'STUDENTLOOP · FIND. BUY. LOOP. SURVIVE UNI.'
    '</div>',
    unsafe_allow_html=True
)



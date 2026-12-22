
import streamlit as st
from supabase import create_client
from datetime import datetime, timezone
import uuid

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="StudentLoop",
    page_icon="🔁",
    layout="wide"
)

# ==================================================
# DESIGN
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #F7F7F3;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

h1, h2, h3 {
    color: #263B35;
}

.brand {
    font-size: 36px;
    font-weight: 800;
    color: #263B35;
    letter-spacing: -1.5px;
}

.tagline {
    color: #718078;
    font-size: 13px;
    margin-top: -8px;
}

.hero {
    background: #E8EEE7;
    border-radius: 18px;
    padding: 38px;
    margin-top: 25px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 43px;
    line-height: 1.1;
    margin-bottom: 12px;
}

.hero p {
    font-size: 17px;
    color: #52635A;
}

.product-title {
    font-weight: 700;
    color: #263B35;
    font-size: 17px;
}

.price {
    font-size: 19px;
    font-weight: 800;
    color: #263B35;
}

div.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 40px;
}

div[data-testid="stForm"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E5E8E2;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# DATABASE CONNECTION
# ==================================================

def create_database_client():

    url = st.secrets["SUPABASE_URL"].strip().rstrip("/")
    key = st.secrets["SUPABASE_KEY"].strip()

    # Remove REST API path if it was copied into the URL
    if url.endswith("/rest/v1"):
        url = url[:-9]

    return create_client(url, key)


try:
    if "supabase_client" not in st.session_state:
        st.session_state.supabase_client = create_database_client()

    sb = st.session_state.supabase_client

except Exception as e:
    st.error("Could not connect to Supabase.")
    st.code(str(e))
    st.stop()


# ==================================================
# SESSION STATE
# ==================================================

if "user" not in st.session_state:
    st.session_state.user = None

if "page" not in st.session_state:
    st.session_state.page = "Explore"


# ==================================================
# CATEGORIES
# ==================================================

CATEGORIES = [
    "Bikes & Transport",
    "Bedroom & Furniture",
    "Kitchen",
    "Study Essentials",
    "Everyday Essentials",
    "Starter Kits & Bundles"
]


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def get_listings():

    try:
        result = (
            sb.table("listings")
            .select("*")
            .eq("status", "available")
            .order("created_at", desc=True)
            .execute()
        )

        return result.data or []

    except Exception as e:
        st.error(f"Could not load listings: {e}")
        return []


def money(value):
    return f"{float(value):.0f} DKK"


def upload_image(file, user_id):

    extension = file.name.split(".")[-1].lower()
    path = f"{user_id}/{uuid.uuid4()}.{extension}"

    content_type = file.type or "image/jpeg"

    sb.storage.from_("product-images").upload(
        path,
        file.getvalue(),
        {
            "content-type": content_type,
            "upsert": "false"
        }
    )

    return sb.storage.from_("product-images").get_public_url(path)


def go_to(page):
    st.session_state.page = page
    st.rerun()


# ==================================================
# HEADER
# ==================================================

left, right = st.columns([3, 2])

with left:

    st.markdown(
        '<div class="brand">StudentLoop ↻</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="tagline">Find. Buy. Loop. Survive uni.</div>',
        unsafe_allow_html=True
    )


with right:

    nav1, nav2, nav3 = st.columns(3)

    with nav1:
        if st.button(
            "Explore",
            key="nav_explore",
            use_container_width=True
        ):
            go_to("Explore")

    with nav2:
        if st.button(
            "Sell an item",
            key="nav_sell",
            use_container_width=True
        ):
            go_to("Sell")

    with nav3:

        if st.session_state.user:

            if st.button(
                "My account",
                key="nav_account",
                use_container_width=True
            ):
                go_to("Account")

        else:

            if st.button(
                "Log in",
                key="header_login",
                use_container_width=True
            ):
                go_to("Login")


st.divider()


if st.session_state.user:
    st.caption(
        f"Logged in as {st.session_state.user.email}"
    )


# ==================================================
# EXPLORE PAGE
# ==================================================

if st.session_state.page == "Explore":

    st.markdown("""
    <div class="hero">
        <h1>New place? New stuff?<br>No big spending.</h1>
        <p>Find what you need. Sell what you don't. Keep the student life going.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Find what you need")

    search = st.text_input(
        "Search",
        placeholder="Search bikes, furniture, kitchen items...",
        key="product_search"
    )

    category = st.selectbox(
        "Category",
        ["All categories"] + CATEGORIES,
        key="product_category"
    )

    listings = get_listings()

    if search:

        listings = [
            item for item in listings
            if search.lower() in item["title"].lower()
            or search.lower() in (
                item.get("description") or ""
            ).lower()
        ]

    if category != "All categories":

        listings = [
            item for item in listings
            if item["category"] == category
        ]

    st.subheader("Recently listed")

    if not listings:

        st.info(
            "No listings yet. Be the first student to sell something!"
        )

    else:

        columns = st.columns(3)

        for index, item in enumerate(listings):

            with columns[index % 3]:

                with st.container(border=True):

                    if item.get("image_url"):
                        st.image(
                            item["image_url"],
                            use_container_width=True
                        )
                    else:
                        st.markdown("📦")

                    st.markdown(
                        f'<div class="product-title">{item["title"]}</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f'<div class="price">{money(item["price"])}</div>',
                        unsafe_allow_html=True
                    )

                    st.caption(
                        f'{item["category"]} · '
                        f'{item["condition"]} · '
                        f'{item["city"]}'
                    )

                    with st.expander("View details"):

                        st.write(
                            item.get("description") or "No description."
                        )

                        st.write(f'Location: {item["city"]}')

                        if st.session_state.user:

                            if str(item["seller_id"]) == str(
                                st.session_state.user.id
                            ):

                                st.caption("This is your listing.")

                            else:

                                if st.button(
                                    "Request reservation",
                                    key=f'request_{item["id"]}',
                                    use_container_width=True
                                ):

                                    try:

                                        sb.table("reservations").insert({
                                            "listing_id": item["id"],
                                            "buyer_id": str(
                                                st.session_state.user.id
                                            ),
                                            "status": "pending"
                                        }).execute()

                                        st.success(
                                            "Reservation request sent!"
                                        )

                                    except Exception as e:

                                        st.error(
                                            f"Could not send request: {e}"
                                        )

                        else:

                            st.caption(
                                "Log in to request a reservation."
                            )


# ==================================================
# LOGIN AND SIGN UP
# ==================================================

elif st.session_state.page == "Login":

    st.title("Welcome to StudentLoop")

    login_tab, signup_tab = st.tabs(
        ["Log in", "Create account"]
    )

    # LOGIN

    with login_tab:

        email = st.text_input(
            "Email address",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button(
            "Log in",
            key="submit_login",
            use_container_width=True
        ):

            try:

                response = sb.auth.sign_in_with_password({
                    "email": email,
                    "password": password
                })

                st.session_state.user = response.user

                st.success("Welcome back!")

                go_to("Explore")

            except Exception as e:

                st.error(f"Login failed: {e}")

    # SIGN UP

    with signup_tab:

        new_email = st.text_input(
            "Email address",
            key="signup_email"
        )

        new_password = st.text_input(
            "Create password",
            type="password",
            key="signup_password"
        )

        if st.button(
            "Create account",
            key="submit_signup",
            use_container_width=True
        ):

            if not new_email or not new_password:

                st.error("Please enter an email and password.")

            elif len(new_password) < 6:

                st.error("Your password must contain at least 6 characters.")

            else:

                try:

                    response = sb.auth.sign_up({
                        "email": new_email,
                        "password": new_password
                    })

                    if response.session:

                        st.session_state.user = response.user

                        st.success("Account created!")

                        go_to("Explore")

                    else:

                        st.success(
                            "Account created! Check your email to confirm "
                            "your account, then log in."
                        )

                except Exception as e:

                    st.error(f"Registration failed: {e}")


# ==================================================
# SELL PAGE
# ==================================================

elif st.session_state.page == "Sell":

    st.title("Sell an item")

    st.write(
        "Give your item a second life with another student."
    )

    if not st.session_state.user:

        st.warning(
            "You need to log in before publishing an item."
        )

        if st.button(
            "Go to login",
            key="sell_login"
        ):
            go_to("Login")

    else:

        with st.form("listing_form"):

            title = st.text_input("Product title")

            description = st.text_area("Description")

            selected_category = st.selectbox(
                "Category",
                CATEGORIES
            )

            price = st.number_input(
                "Price (DKK)",
                min_value=0.0,
                step=10.0
            )

            condition = st.selectbox(
                "Condition",
                ["New", "Like new", "Good", "Fair"]
            )

            city = st.text_input(
                "City",
                value="Odense"
            )

            image_file = st.file_uploader(
                "Product photo",
                type=["jpg", "jpeg", "png", "webp"]
            )

            submitted = st.form_submit_button(
                "Publish listing",
                use_container_width=True
            )

        if submitted:

            if not title or not city:

                st.error(
                    "Please add a product title and city."
                )

            elif not image_file:

                st.error(
                    "Please upload a product photo."
                )

            else:

                try:

                    image_url = upload_image(
                        image_file,
                        str(st.session_state.user.id)
                    )

                    sb.table("listings").insert({

                        "seller_id": str(
                            st.session_state.user.id
                        ),

                        "title": title,
                        "description": description,
                        "category": selected_category,
                        "price": price,
                        "condition": condition,
                        "city": city,
                        "image_url": image_url,
                        "status": "available"

                    }).execute()

                    st.success(
                        "Your item has been published!"
                    )

                    go_to("Explore")

                except Exception as e:

                    st.error(
                        f"Could not publish listing: {e}"
                    )


# ==================================================
# ACCOUNT AND RESERVATIONS
# ==================================================

elif st.session_state.page == "Account":

    st.title("My account")

    if not st.session_state.user:

        st.warning("Please log in.")

        if st.button(
            "Go to login",
            key="account_login"
        ):
            go_to("Login")

    else:

        user_id = str(st.session_state.user.id)

        st.write(
            f"Email: {st.session_state.user.email}"
        )

        if st.button(
            "Log out",
            key="logout_button"
        ):

            try:
                sb.auth.sign_out()

            except Exception:
                pass

            st.session_state.user = None

            go_to("Explore")

        st.divider()

        st.subheader("Reservation requests")

        try:

            result = (
                sb.table("reservations")
                .select("*")
                .or_(
                    f"buyer_id.eq.{user_id},seller_id.eq.{user_id}"
                )
                .order("created_at", desc=True)
                .execute()
            )

            reservations = result.data or []

            if not reservations:

                st.info(
                    "You don't have any reservation requests yet."
                )

            for reservation in reservations:

                st.markdown("---")

                listing_result = (
                    sb.table("listings")
                    .select("*")
                    .eq("id", reservation["listing_id"])
                    .execute()
                )

                listing = (
                    listing_result.data[0]
                    if listing_result.data
                    else None
                )

                if listing:

                    st.write(
                        f'**Product:** {listing["title"]}'
                    )

                st.write(
                    f'Status: **{reservation["status"].upper()}**'
                )

                is_seller = (
                    str(reservation["seller_id"]) == user_id
                )

                is_buyer = (
                    str(reservation["buyer_id"]) == user_id
                )

                if (
                    is_seller
                    and reservation["status"] == "pending"
                ):

                    expires = datetime.fromisoformat(
                        reservation["expires_at"].replace(
                            "Z", "+00:00"
                        )
                    )

                    if expires <= datetime.now(timezone.utc):

                        try:

                            sb.table("reservations").update({
                                "status": "expired"
                            }).eq(
                                "id", reservation["id"]
                            ).execute()

                            st.warning(
                                "This request has expired."
                            )

                        except Exception:

                            st.warning(
                                "This request has expired."
                            )

                    else:

                        st.caption(
                            "Respond before: "
                            + expires.strftime("%d %b %Y, %H:%M UTC")
                        )

                        accept_col, reject_col = st.columns(2)

                        with accept_col:

                            if st.button(
                                "Accept",
                                key=f'accept_{reservation["id"]}'
                            ):

                                try:

                                    sb.table("reservations").update({
                                        "status": "accepted"
                                    }).eq(
                                        "id", reservation["id"]
                                    ).execute()

                                    sb.table("listings").update({
                                        "status": "reserved"
                                    }).eq(
                                        "id", reservation["listing_id"]
                                    ).execute()

                                    # Close other pending requests
                                    sb.table("reservations").update({
                                        "status": "rejected"
                                    }).eq(
                                        "listing_id",
                                        reservation["listing_id"]
                                    ).eq(
                                        "status", "pending"
                                    ).neq(
                                        "id", reservation["id"]
                                    ).execute()

                                    st.success(
                                        "Reservation accepted!"
                                    )

                                    st.rerun()

                                except Exception as e:

                                    st.error(
                                        f"Could not accept: {e}"
                                    )

                        with reject_col:

                            if st.button(
                                "Reject",
                                key=f'reject_{reservation["id"]}'
                            ):

                                try:

                                    sb.table("reservations").update({
                                        "status": "rejected"
                                    }).eq(
                                        "id", reservation["id"]
                                    ).execute()

                                    st.success(
                                        "Request rejected."
                                    )

                                    st.rerun()

                                except Exception as e:

                                    st.error(
                                        f"Could not reject: {e}"
                                    )

                elif (
                    is_buyer
                    and reservation["status"] == "accepted"
                ):

                    st.info(
                        "Your reservation was accepted! "
                        "Contact the seller to arrange payment "
                        "and collection."
                    )

                elif (
                    is_buyer
                    and reservation["status"] == "pending"
                ):

                    st.info(
                        "Your request is waiting for the seller."
                    )

        except Exception as e:

            st.error(
                f"Could not load reservations: {e}"
            )




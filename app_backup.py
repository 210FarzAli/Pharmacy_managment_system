import streamlit as st
import mysql.connector
import pandas as pd

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Pharmacy Management System",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#1e1b4b,#312e81,#4338ca);
    color:white;
}

.block-container{
    padding-top:1rem;
}

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

[data-testid="stElementToolbar"]{
    display:none;
}

.section-title{
    font-size:35px;
    font-weight:700;
    color:white;
    margin-bottom:20px;
}

.stTextInput input,
.stNumberInput input{

    background:white !important;
    color:black !important;

    border:none !important;

    border-radius:12px !important;

    padding:12px !important;
}

.stButton button{

    width:100%;

    background:linear-gradient(to right,#7c3aed,#2563eb);

    color:white;

    border:none;

    border-radius:12px;

    padding:14px;

    font-size:18px;

    font-weight:700;
}

[data-testid="stDataFrame"]{

    border-radius:20px;

    overflow:hidden;
}

</style>
""", unsafe_allow_html=True)

# =========================
# DATABASE CONNECTION
# =========================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Faraz.@12345",
    database="pharmacy___db"
)

cursor = conn.cursor()

# =========================
# SESSION STATES
# =========================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "show_receipt" not in st.session_state:
    st.session_state.show_receipt = False

if "admin_action" not in st.session_state:
    st.session_state.admin_action = ""

# =========================
# HOME PAGE
# =========================

if st.session_state.page == "home":

    left,right = st.columns([1.1,0.9])

    with left:

        st.markdown("""

        <div style="margin-top:80px;">

        <h1 style="
        font-size:85px;
        font-weight:800;
        line-height:1;
        color:white;
        ">

        ONLINE<br>
        PHARMACY<br>
        STORE

        </h1>

        <p style="
        font-size:22px;
        color:#d1d5db;
        margin-top:25px;
        max-width:600px;
        ">

        Smart Pharmacy Management System
        For Searching, Purchasing And
        Managing Medicines Easily.

        </p>

        </div>

        """, unsafe_allow_html=True)

        st.write("")
        st.write("")

        col1,col2 = st.columns(2)

        with col1:

            if st.button("Use As User"):

                st.session_state.page = "user"

                st.rerun()

        with col2:

            if st.button("Use As Admin"):

                st.session_state.page = "admin_login"

                st.rerun()

# =========================
# ADMIN LOGIN PAGE
# =========================

elif st.session_state.page == "admin_login":

    st.markdown("""
    <div class="section-title">
    🔐 Admin Login
    </div>
    """, unsafe_allow_html=True)

    admin_password = st.text_input(
        "Enter Admin Password",
        type="password"
    )

    if st.button("Login"):

        if admin_password == "admin123":

            st.session_state.page = "admin"

            st.rerun()

        else:

            st.error("Incorrect Password!")

    if st.button("Back"):

        st.session_state.page = "home"

        st.rerun()

# =========================
# ADMIN PAGE
# =========================

elif st.session_state.page == "admin":

    st.markdown("""
    <div class="section-title">
    🛠️ Admin Dashboard
    </div>
    """, unsafe_allow_html=True)

    cursor.callproc("get_all_medicines")

    for result in cursor.stored_results():

        df = pd.DataFrame(
            result.fetchall(),
            columns=result.column_names
        )

    st.subheader("Available Medicines")

    st.dataframe(df, use_container_width=True)

    st.write("")

    col1,col2,col3 = st.columns(3)

    with col1:

        if st.button("➕ Add Medicine"):

            st.session_state.admin_action = "add"

    with col2:

        if st.button("✏️ Update Medicine"):

            st.session_state.admin_action = "update"

    with col3:

        if st.button("🗑️ Delete Medicine"):

            st.session_state.admin_action = "delete"

    # =========================
    # ADD MEDICINE
    # =========================

    if st.session_state.admin_action == "add":

        st.subheader("Add Medicine")

        add_medicine_id = st.number_input(
            "Medicine ID",
            min_value=1,
            step=1
        )

        add_name = st.text_input(
            "Medicine Name"
        )

        add_category = st.text_input(
            "Category"
        )

        add_manufacturer = st.text_input(
            "Manufacturer"
        )

        add_batch = st.text_input(
            "Batch Number"
        )

        add_expiry = st.date_input(
            "Expiry Date"
        )

        add_price = st.number_input(
            "Price",
            min_value=1.0
        )

        add_stock = st.number_input(
            "Stock Quantity",
            min_value=0
        )

        if st.button("Submit Medicine"):

            cursor.callproc(
                "add_medicine",
                (
                    add_medicine_id,
                    add_name,
                    add_category,
                    add_manufacturer,
                    add_batch,
                    add_expiry,
                    add_price,
                    add_stock
                )
            )

            conn.commit()

            st.success("Medicine Added Successfully!")

    # =========================
    # UPDATE MEDICINE
    # =========================

    elif st.session_state.admin_action == "update":

        st.subheader("Update Medicine")

        update_id = st.number_input(
            "Enter Medicine ID",
            min_value=1
        )

        new_price = st.number_input(
            "New Price",
            min_value=1.0
        )

        new_stock = st.number_input(
            "New Stock Quantity",
            min_value=0
        )

        if st.button("Update"):

            cursor.callproc(
                "update_medicine",
                (
                    update_id,
                    new_price,
                    new_stock
                )
            )

            conn.commit()

            st.success("Medicine Updated Successfully!")

    # =========================
    # DELETE MEDICINE
    # =========================

    elif st.session_state.admin_action == "delete":

        st.subheader("Delete Medicines")

        delete_ids = st.text_input(
            "Enter Medicine IDs Separated By Comma"
        )

        st.write("Example: 1,2,5")

        if st.button("Delete"):

            ids_list = delete_ids.split(",")

            for med_id in ids_list:

                cursor.callproc(
                    "delete_medicine",
                    (int(med_id),)
                )

            conn.commit()

            st.success("Medicines Deleted Successfully!")

    st.write("")

    if st.button("Logout"):

        st.session_state.page = "home"

        st.rerun()

# =========================
# USER PAGE
# =========================

elif st.session_state.page == "user":

    st.markdown("""
    <div class="section-title">
    💊 Pharmacy Management System
    </div>
    """, unsafe_allow_html=True)

    # SHOW MEDICINES

    cursor.callproc("get_all_medicines")

    for result in cursor.stored_results():

        df = pd.DataFrame(
            result.fetchall(),
            columns=result.column_names
        )

    st.subheader("Available Medicines")

    st.dataframe(df, use_container_width=True)

    # SEARCH

    st.subheader("Search Medicine")

    search = st.text_input(
        "Type Medicine Name, Category Or Manufacturer"
    )

    if search != "":

        cursor.callproc(
            "search_medicine",
            (search,)
        )

        for result in cursor.stored_results():

            search_df = pd.DataFrame(
                result.fetchall(),
                columns=result.column_names
            )

        st.dataframe(search_df, use_container_width=True)

    # BUY MEDICINE

    st.subheader("Buy Medicine")

    customer_name = st.text_input(
        "Enter Customer Name"
    )

    medicine_id = st.number_input(
        "Enter Medicine ID",
        min_value=1,
        step=1
    )

    quantity = st.number_input(
        "Enter Quantity",
        min_value=1,
        step=1
    )

    if st.button("Buy Medicine"):

        cursor.callproc(
            "get_medicine_by_id",
            (medicine_id,)
        )

        for result in cursor.stored_results():

            medicine = result.fetchone()

        if medicine:

            medicine_name = medicine[0]
            price = medicine[1]
            current_stock = medicine[2]

            if quantity > current_stock:

                st.error("Not Enough Stock Available!")

            else:

                total_price = price * quantity

                cursor.callproc(
                    "purchase_medicine",
                    (
                        medicine_id,
                        quantity
                    )
                )

                conn.commit()

                st.session_state.show_receipt = True

                st.session_state.customer = customer_name

                st.session_state.medicine = medicine_name

                st.session_state.qty = quantity

                st.session_state.total = total_price

                st.rerun()

        else:

            st.error("Medicine ID Not Found!")

    # RECEIPT

    if st.session_state.show_receipt:

        @st.dialog("Purchase Receipt")

        def show_receipt():

            st.success(
                "Medicine Purchased Successfully"
            )

            st.write(
                f"Customer Name: {st.session_state.customer}"
            )

            st.write(
                f"Medicine Name: {st.session_state.medicine}"
            )

            st.write(
                f"Quantity: {st.session_state.qty}"
            )

            st.write(
                f"Total Price: Rs {st.session_state.total}"
            )

            if st.button("Close"):

                st.session_state.show_receipt = False

                st.rerun()

        show_receipt()

    st.write("")

    if st.button("Back To Home"):

        st.session_state.page = "home"

        st.rerun()
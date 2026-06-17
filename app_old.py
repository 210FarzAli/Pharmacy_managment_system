# =====================================
# PART 1 START
# =====================================

import streamlit as st
import mysql.connector
import pandas as pd

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Pharmacy Management System",
    layout="wide"
)

# =====================================
# DATABASE CONNECTION
# =====================================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Faraz.@12345",
    database="pharmacy_db"
)

cursor = conn.cursor()

# =====================================
# SESSION STATE
# =====================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "logged_user_id" not in st.session_state:
    st.session_state.logged_user_id = None

if "logged_username" not in st.session_state:
    st.session_state.logged_username = ""

if "logged_role" not in st.session_state:
    st.session_state.logged_role = ""

# =====================================
# HOME PAGE
# =====================================

if st.session_state.page == "home":

    st.title("Pharmacy Management System")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("User Login"):

            st.session_state.page = "user_login"
            st.rerun()

    with col2:

        if st.button("Admin Login"):

            st.session_state.page = "admin_login"
            st.rerun()

# =====================================
# USER LOGIN
# =====================================

elif st.session_state.page == "user_login":

    st.header("User Login")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        cursor.execute(
            """
            SELECT user_id,username,role
            FROM users
            WHERE username=%s
            AND password=%s
            AND role='user'
            """,
            (username, password)
        )

        user = cursor.fetchone()

        if user:

            st.session_state.logged_user_id = user[0]
            st.session_state.logged_username = user[1]
            st.session_state.logged_role = user[2]

            st.session_state.page = "user"

            st.rerun()

        else:

            st.error("Invalid Credentials")

    if st.button("Back"):

        st.session_state.page = "home"

        st.rerun()

# =====================================
# ADMIN LOGIN
# =====================================

elif st.session_state.page == "admin_login":

    st.header("Admin Login")

    username = st.text_input(
        "Admin Username"
    )

    password = st.text_input(
        "Admin Password",
        type="password"
    )

    if st.button("Login"):

        cursor.execute(
            """
            SELECT user_id,username,role
            FROM users
            WHERE username=%s
            AND password=%s
            AND role='admin'
            """,
            (username, password)
        )

        admin = cursor.fetchone()

        if admin:

            st.session_state.logged_user_id = admin[0]
            st.session_state.logged_username = admin[1]
            st.session_state.logged_role = admin[2]

            st.session_state.page = "admin"

            st.rerun()

        else:

            st.error("Invalid Credentials")

    if st.button("Back"):

        st.session_state.page = "home"

        st.rerun()

# =====================================
# PART 1 END
# =====================================

# =====================================
# ADMIN DASHBOARD
# =====================================

elif st.session_state.page == "admin":

    st.title("Admin Dashboard")

    menu = st.sidebar.selectbox(

        "Select Option",

        [

            "View Medicines",

            "Add Medicine",

            "Update Medicine",

            "Deactivate Medicine",

            "Low Stock Alert",

            "Expiry Alert",

            "Top Selling Medicines",

            "Logout"

        ]

    )

    # =========================
    # VIEW MEDICINES
    # =========================

    if menu == "View Medicines":

        cursor.callproc("get_all_medicines")

        for result in cursor.stored_results():

            df = pd.DataFrame(
                result.fetchall(),
                columns=result.column_names
            )

            st.dataframe(
                df,
                use_container_width=True
            )

    # =========================
    # ADD MEDICINE
    # =========================

    elif menu == "Add Medicine":

        st.subheader("Add Medicine")

        medicine_id = st.number_input("Medicine ID", step=1)

        brand_name = st.text_input("Brand Name")

        formula_name = st.text_input("Formula Name")

        strength = st.text_input("Strength")

        medicine_type = st.text_input("Medicine Type")

        category = st.text_input("Category")

        manufacturer = st.text_input("Manufacturer")

        batch_no = st.text_input("Batch No")

        expiry_date = st.date_input("Expiry Date")

        price = st.number_input("Price")

        stock_quantity = st.number_input("Stock Quantity", step=1)

        supplier_id = st.number_input("Supplier ID", step=1)

        if st.button("Add Medicine"):

            cursor.callproc(

                "add_medicine",

                (

                    int(medicine_id),

                    brand_name,

                    formula_name,

                    strength,

                    medicine_type,

                    category,

                    manufacturer,

                    batch_no,

                    expiry_date,

                    float(price),

                    int(stock_quantity),

                    int(supplier_id)

                )

            )

            conn.commit()

            st.success("Medicine Added Successfully")

            st.rerun()

    # =========================
    # UPDATE MEDICINE
    # =========================

    elif menu == "Update Medicine":

        st.subheader("Update Medicine")

        medicine_id = st.number_input(
            "Medicine ID",
            step=1
        )

        price = st.number_input(
            "New Price"
        )

        stock_quantity = st.number_input(
            "New Stock Quantity",
            step=1
        )

        if st.button("Update"):

            cursor.callproc(

                "update_medicine",

                (

                    int(medicine_id),

                    float(price),

                    int(stock_quantity)

                )

            )

            conn.commit()

            st.success("Medicine Updated")

            st.rerun()

    # =========================
    # DEACTIVATE MEDICINE
    # =========================

    elif menu == "Deactivate Medicine":

        st.subheader("Deactivate Medicine")

        medicine_id = st.number_input(
            "Medicine ID",
            step=1
        )

        if st.button("Deactivate"):

            cursor.callproc(

                "deactivate_medicine",

                (

                    int(medicine_id),

                )

            )

            conn.commit()

            st.success("Medicine Deactivated")

            st.rerun()

    # =========================
    # LOW STOCK ALERT
    # =========================

    elif menu == "Low Stock Alert":

        cursor.callproc(
            "low_stock_alert"
        )

        for result in cursor.stored_results():

            df = pd.DataFrame(
                result.fetchall(),
                columns=result.column_names
            )

            st.dataframe(df)

    # =========================
    # EXPIRY ALERT
    # =========================

    elif menu == "Expiry Alert":

        cursor.callproc(
            "expiry_alert"
        )

        for result in cursor.stored_results():

            df = pd.DataFrame(
                result.fetchall(),
                columns=result.column_names
            )

            st.dataframe(df)

    # =========================
    # TOP SELLING MEDICINES
    # =========================

    elif menu == "Top Selling Medicines":

        query = """

        SELECT

            m.brand_name,

            SUM(p.quantity) AS total_sold

        FROM purchases p

        JOIN medicines m

        ON p.medicine_id = m.medicine_id

        WHERE p.transaction_type='Purchase'

        GROUP BY m.brand_name

        ORDER BY total_sold DESC

        """

        cursor.execute(query)

        data = cursor.fetchall()

        df = pd.DataFrame(

            data,

            columns=[

                "Brand Name",

                "Total Sold"

            ]

        )

        st.dataframe(df)

    # =========================
    # LOGOUT
    # =========================

    elif menu == "Logout":

        st.session_state.page = "home"

        st.rerun()

        # =====================================
# USER DASHBOARD
# =====================================

elif st.session_state.page == "user":

    st.title(
        f"Welcome {st.session_state.logged_username}"
    )

    menu = st.sidebar.selectbox(

        "Select Option",

        [

            "View Medicines",

            "Search Medicine",

            "Purchase Medicine",

            "Return Medicine",

            "Logout"

        ]

    )

    # =========================
    # VIEW MEDICINES
    # =========================

    if menu == "View Medicines":

        cursor.callproc(
            "get_all_medicines"
        )

        for result in cursor.stored_results():

            df = pd.DataFrame(

                result.fetchall(),

                columns=result.column_names

            )

            st.dataframe(
                df,
                use_container_width=True
            )

    # =========================
    # SEARCH MEDICINE
    # =========================

    elif menu == "Search Medicine":

        search_text = st.text_input(
            "Search Medicine"
        )

        if st.button("Search"):

            cursor.callproc(

                "search_medicine",

                (

                    search_text,

                )

            )

            for result in cursor.stored_results():

                df = pd.DataFrame(

                    result.fetchall(),

                    columns=result.column_names

                )

                st.dataframe(df)

    # =========================
    # PURCHASE MEDICINE
    # =========================

    elif menu == "Purchase Medicine":

        customer_name = st.text_input(
            "Customer Name"
        )

        phone_number = st.text_input(
            "Phone Number"
        )

        medicine_id = st.number_input(
            "Medicine ID",
            step=1
        )

        quantity = st.number_input(
            "Quantity",
            step=1,
            min_value=1
        )

        if st.button("Purchase"):

            cursor.execute(

                """

                SELECT customer_id

                FROM customers

                WHERE phone_number=%s

                """,

                (

                    phone_number,

                )

            )

            customer = cursor.fetchone()

            # Customer Exists

            if customer:

                customer_id = customer[0]

            else:

                cursor.execute(

                    """

                    INSERT INTO customers

                    (

                        customer_name,

                        phone_number

                    )

                    VALUES

                    (

                        %s,

                        %s

                    )

                    """,

                    (

                        customer_name,

                        phone_number

                    )

                )

                conn.commit()

                customer_id = cursor.lastrowid

            cursor.callproc(

                "purchase_medicine",

                (

                    customer_id,

                    int(medicine_id),

                    st.session_state.logged_user_id,

                    int(quantity)

                )

            )

            conn.commit()

            st.success(
                "Purchase Successful"
            )

            st.balloons()

            st.rerun()

    # =========================
    # RETURN MEDICINE
    # =========================

    elif menu == "Return Medicine":

        phone_number = st.text_input(
            "Customer Phone"
        )

        medicine_id = st.number_input(
            "Medicine ID",
            step=1
        )

        quantity = st.number_input(
            "Return Quantity",
            step=1,
            min_value=1
        )

        if st.button("Return"):

            cursor.execute(

                """

                SELECT customer_id

                FROM customers

                WHERE phone_number=%s

                """,

                (

                    phone_number,

                )

            )

            customer = cursor.fetchone()

            if customer:

                customer_id = customer[0]

                cursor.callproc(

                    "return_medicine",

                    (

                        customer_id,

                        int(medicine_id),

                        st.session_state.logged_user_id,

                        int(quantity)

                    )

                )

                conn.commit()

                st.success(
                    "Medicine Returned"
                )

                st.rerun()

            else:

                st.error(
                    "Customer Not Found"
                )

    # =========================
    # LOGOUT
    # =========================

    elif menu == "Logout":

        st.session_state.page = "home"

        st.rerun()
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

st.markdown("""
<style>

.stApp{
    background-color:#0f172a;
}

h1,h2,h3{
    color:white;
}

div[data-testid="stSidebar"]{
    background-color:#111827;
}

.stButton > button{
    width:100%;
    border-radius:10px;
    background-color:#2563eb;
    color:white;
    font-weight:bold;
}

.stButton > button:hover{
    background-color:#1d4ed8;
}

div[data-testid="stDataFrame"]{
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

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

if "show_receipt" not in st.session_state:
    st.session_state.show_receipt = False

if "receipt_data" not in st.session_state:
    st.session_state.receipt_data = {}    

if "logged_role" not in st.session_state:
    st.session_state.logged_role = ""

# =====================================
# HOME PAGE
# =====================================

if st.session_state.page == "home":

    st.markdown(
    """
    <h1 style='text-align:center;color:white;'>
         Pharmacy Management System
    </h1>
    """,
    unsafe_allow_html=True
    )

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

    st.markdown(
    """
    <h2 style='text-align:center;color:#60a5fa;'>
     User Login
    </h2>
    """,
    unsafe_allow_html=True
    )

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

    st.markdown(
    """
    <h2 style='text-align:center;color:#60a5fa;'>
     Admin Login
    </h2>
    """,
    unsafe_allow_html=True
    )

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

    st.markdown(
    f"""
    <h1 style='color:#38bdf8;'>
     Admin Dashboard
    </h1>
    """,
    unsafe_allow_html=True
    )
    
    st.sidebar.markdown(
    f"""
    ###  {st.session_state.logged_username}

    Role: Admin
    """
    )
    
    menu = st.sidebar.selectbox(

        "Select Option",

        [

            "View Medicines",

            "Add Medicine",

            "Update Medicine",

            "Deactivate Medicine",

            "Reactivate Medicine",
             
            "Customers",

            "Sales History",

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

            st.markdown("### Records")
            st.dataframe(
                df,
                use_container_width=True
            )

    # =========================
    # ADD MEDICINE
    # =========================

    elif menu == "Add Medicine":

        st.markdown(
        "### Add Medicine"
        )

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

        st.markdown(
        "###  Update Medicine"
        )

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

        st.markdown(
        "###  Deactivate Medicine"
        )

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
            
    elif menu == "Reactivate Medicine":

        st.markdown(
        "###  Reactivate Medicine"
        )

        medicine_id = st.number_input(
           "Medicine ID",
           step=1,
           key="reactivate_med"
        )

        if st.button(
            "Reactivate",
            key="reactivate_btn"
        ):

            cursor.callproc(
                "reactivate_medicine",
                (
                    int(medicine_id),
                )
            )

            conn.commit()

            st.success(
            " Medicine Reactivated Successfully"
            )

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

            st.markdown("### Records")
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

            st.markdown("### Records")
            st.dataframe(df)
    elif menu == "Customers":

        cursor.callproc(
              "customer_report"
        )

        for result in cursor.stored_results():

             df = pd.DataFrame(
            result.fetchall(),
            columns=result.column_names
            )
             st.markdown("### Records")
             st.dataframe(
            df,
            use_container_width=True
        )        
    elif menu == "Sales History":

        cursor.callproc(
              "sales_history"
    )

        for result in cursor.stored_results():

             df = pd.DataFrame(
            result.fetchall(),
            columns=result.column_names
             )

        st.markdown("### Records")
        st.dataframe(
            df,
            use_container_width=True
        )         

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

        st.markdown("### Records")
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

    st.markdown(
    f"""
    <h1 style='color:#38bdf8;'>
     Welcome {st.session_state.logged_username}
    </h1>
    """,
    unsafe_allow_html=True
    )

    st.sidebar.markdown(
    f"""
    ###  {st.session_state.logged_username}

    Role: User
    """
    )

    menu = st.sidebar.selectbox(

        "Select Option",

        [

            "View Medicines",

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

            st.markdown("### Records")
            st.dataframe(
                df,
                use_container_width=True
            )

    # =========================
    # SEARCH MEDICINE
    # =========================

    #elif menu == "Search Medicine":

    #   search_text = st.text_input(
    #    "Search Medicine"
    #)

    #if st.button("Search"):

    #    cursor.callproc(
    #        "search_medicine",
    #        (
    #            search_text,
    #        )
    #    )

    #    for result in cursor.stored_results():

    #        df = pd.DataFrame(
    #            result.fetchall(),
    #            columns=result.column_names
    #        )

    #        st.dataframe(
    #            df,
    #            use_container_width=True
    #        )

    #        st.dataframe(df)

    # =========================
    # PURCHASE MEDICINE
    # =========================

    elif menu == "Purchase Medicine":

        customer_name = st.text_input(
            "Customer Name",
            key="customer_name_input"
        )

        phone_number = st.text_input(
            "Phone Number",
            key="phone_number_input"
        )

        medicine_id = st.number_input(
            "Medicine ID",
            step=1,
            key="medicine_id_input"
        )

        quantity = st.number_input(
            "Quantity",
            step=1,
            min_value=1,
            key="quantity_input"
        )

         
        if st.button("Purchase"):
                if len(phone_number) != 11:

                    st.error(
                        " Please Enter a valid Phone Number (11 digits)"
                    )

                    st.stop()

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


                try:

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

                    cursor.execute(
                    """
                    SELECT brand_name, price
                    FROM medicines
                    WHERE medicine_id=%s
                    """,
                    (int(medicine_id),)
                    )

                    medicine = cursor.fetchone()

                    medicine_name = medicine[0]
                    price = medicine[1]

                    total_price = price * int(quantity)

                    st.session_state.receipt_data = {

                        "customer_name": customer_name,

                        "phone_number": phone_number,

                        "medicine_name": medicine_name,

                        "medicine_id": medicine_id,

                        "quantity": quantity,

                        "total_price": total_price,

                        "sold_by": st.session_state.logged_username

                    }

                    st.session_state.show_receipt = True

                    if st.session_state.show_receipt:

                        data = st.session_state.receipt_data

                        st.markdown(
                            """
                            <div style="
                                position:fixed;
                                top:15%;
                                left:25%;
                                width:50%;
                                background-color:#111827;
                                padding:25px;
                                border-radius:15px;
                                border:2px solid #3b82f6;
                                z-index:9999;
                                box-shadow:0px 0px 20px rgba(0,0,0,0.5);
                            ">
                            <h2 style="color:white;text-align:center;">
                                PURCHASE RECEIPT
                            </h2>

                            <p style="color:white;">
                            Customer Name: """ + str(data["customer_name"]) + """
                            </p>

                            <p style="color:white;">
                            Phone Number: """ + str(data["phone_number"]) + """
                            </p>

                            <p style="color:white;">
                            Medicine Name: """ + str(data["medicine_name"]) + """
                            </p>

                            <p style="color:white;">
                            Medicine ID: """ + str(data["medicine_id"]) + """
                            </p>

                            <p style="color:white;">
                            Quantity: """ + str(data["quantity"]) + """
                            </p>

                            <p style="color:white;">
                            Total Price: """ + str(data["total_price"]) + """
                            </p>

                            <p style="color:white;">
                            Sold By: """ + str(data["sold_by"]) + """
                            </p>

                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        col1, col2, col3 = st.columns([3,2,3])

                        with col2:

                            if st.button(
                                " Close Receipt",
                                key="close_receipt"
                            ):

                                st.session_state.show_receipt = False

                                st.session_state.receipt_data = {}

                                for key in [
                                    "customer_name_input",
                                    "phone_number_input",
                                    "medicine_id_input",
                                    "quantity_input"
                                ]:

                                    if key in st.session_state:

                                        del st.session_state[key]

                                st.rerun()

                except Exception as e:

                    if "Insufficient Stock" in str(e):

                        st.error(
                            "Insufficient Stock Available"
                        )

                    else:

                        st.error(
                        str(e)
                    )

# st.rerun()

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
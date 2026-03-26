import streamlit as st

# ---------------- Page Config ---------------- #
st.set_page_config(page_title="SBI Bank", page_icon="🏦", layout="wide")

# ---------------- Custom CSS ---------------- #
st.markdown("""
<style>
body {
    background-color: #eef2f7;
}
.card {
    padding: 18px;
    border-radius: 12px;
    background: white;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
    text-align: center;
}
.balance-card {
    padding: 30px;
    border-radius: 15px;
    background: linear-gradient(135deg, #4facfe, #00f2fe);
    color: white;
    text-align: center;
    font-size: 30px;
    font-weight: bold;
}
.btn {
    padding: 10px;
    border-radius: 10px;
    background: #2c3e50;
    color: white;
    text-align: center;
}
.title {
    text-align: center;
    font-size: 32px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Business Logic ---------------- #
class BankApplication:
    def __init__(self, name, acc, age, mobile, balance):
        self.name = name
        self.acc = acc
        self.age = age
        self.mobile = mobile
        self.balance = balance

    def deposit(self, amt):
        self.balance += amt
        return f"✅ Deposited ₹{amt}"

    def withdraw(self, amt):
        if amt <= self.balance:
            self.balance -= amt
            return f"✅ Withdrawn ₹{amt}"
        return "❌ Insufficient Balance"

    def update_mobile(self, new):
        self.mobile = new
        return "📱 Updated Successfully"


# ---------------- Session ---------------- #
if "user" not in st.session_state:
    st.session_state.user = None

# ---------------- Sidebar ---------------- #
st.sidebar.title("🏦 SBI Bank")
menu = st.sidebar.radio("Menu", ["Create Account", "Dashboard"])

# ---------------- Create Account ---------------- #
if menu == "Create Account":

    st.markdown("<div class='title'>Create Account</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("👤 Name")
        age = st.number_input("🎂 Age", min_value=1)

    with col2:
        acc = st.text_input("🏦 Account Number")
        mobile = st.text_input("📱 Mobile")

    balance = st.number_input("💰 Initial Balance", min_value=0)

    if st.button("Create Account", use_container_width=True):
        st.session_state.user = BankApplication(name, acc, age, mobile, balance)
        st.success("🎉 Account Created Successfully!")

# ---------------- Dashboard ---------------- #
else:
    user = st.session_state.user

    if user is None:
        st.warning("⚠️ Please create account first")
    else:
        st.markdown(f"<div class='title'>Welcome, {user.name}</div>", unsafe_allow_html=True)

        # -------- Top Cards -------- #
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"<div class='card'><b>Account</b><br>{user.acc}</div>", unsafe_allow_html=True)

        with col2:
            st.markdown(f"<div class='card'><b>Mobile</b><br>{user.mobile}</div>", unsafe_allow_html=True)

        with col3:
            st.markdown(f"<div class='balance-card'>₹{user.balance}</div>", unsafe_allow_html=True)

        st.markdown("### ⚡ Quick Actions")

        # -------- Action Buttons -------- #
        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("💰 Deposit", use_container_width=True):
                st.session_state.action = "deposit"

        with col2:
            if st.button("💸 Withdraw", use_container_width=True):
                st.session_state.action = "withdraw"

        with col3:
            if st.button("📱 Update Mobile", use_container_width=True):
                st.session_state.action = "update"

        st.markdown("---")

        # -------- Dynamic Section -------- #
        action = st.session_state.get("action")

        if action == "deposit":
            amt = st.number_input("Enter Amount", min_value=1, key="d")
            if st.button("Confirm Deposit"):
                st.success(user.deposit(amt))
                st.rerun()

        elif action == "withdraw":
            amt = st.number_input("Enter Amount", min_value=1, key="w")
            if st.button("Confirm Withdraw"):
                st.success(user.withdraw(amt))
                st.rerun()

        elif action == "update":
            new = st.text_input("New Mobile Number")
            if st.button("Confirm Update"):
                st.success(user.update_mobile(new))
                st.rerun()
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Food ordering system",
    page_icon="🍚"
)

#กำหนดราคาอาหาร
prices = {
    "Shrimp Fried Rice":60,
    "Omelet over rice":40,
    "Mixed Seafood Fried Rice":80
}

#แสดงหัวข้อเว็บไซต์
st.title("🍚Food ordering system")
st.write("ระบบจองอาหารออนไลน์")

st.divider()

#แสดงประเภทอาหาร
st.subheader("ประเภทอาหาร")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Shrimp Fried Rice")
  st.write("60 บาท")

with col2:
  st.info("Omelet over rice")
  st.write("40 บาท")

with col3:
  st.info("Mixed Seafood Fried Rice")
  st.write("80 บาท")

st.divider()

#แบบฟอร์มจองอาหาร
st.subheader("แบบฟอร์มจองอาหาร")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทอาหาร",
    ["Shrimp Fried Rice","Omelet over rice","Mixed Seafood Fried Rice"]
)
quantity = st.number_input(
    "จำนวนที่สั่ง",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาอาหาร
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อเมนู: ",price,"บาท")
st.write("จำนวน: ",quantity,"จาน")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อตั๋วเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทเมนู:",ticket)
    st.write("จำนวน:",quantity,"จาน")
    st.write("ราคาต่อเมนู:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("Food ordering system")

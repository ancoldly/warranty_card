import streamlit as st
from docxtpl import DocxTemplate
from jinja2 import Environment
import pytz
from datetime import datetime
import tempfile
import os

st.set_page_config(page_title="Phiếu bảo hành - Tuấn Anh", layout="centered")
st.title("📄 Phiếu Bảo Hành - Cửa hàng điện thoại Tuấn Anh")

# ======================
# Session state
# ======================
if "docx_file" not in st.session_state:
    st.session_state.docx_file = None

# ======================
# Thông tin khách hàng
# ======================
st.subheader("Thông tin khách hàng")
customer = st.text_input("👤 Tên khách hàng")
phone = st.text_input("📞 Số điện thoại")
address = st.text_input("🏠 Địa chỉ")

# ======================
# Ngày giờ VN
# ======================
tz = pytz.timezone("Asia/Ho_Chi_Minh")
now = datetime.now(tz)
date = now.strftime("%d/%m/%Y %H:%M:%S")

# ======================
# Thông tin sản phẩm
# ======================
st.subheader("Thông tin sản phẩm")
info_product = st.text_area("📱 Tên hàng hóa (có thể xuống dòng)", height=150)
quantity = st.number_input("Số lượng", min_value=1, step=1)
price = st.number_input("Đơn giá", min_value=0.0, step=1000.0, format="%.0f")
discount = st.number_input("Chiết khấu", min_value=0.0, step=1000.0, format="%.0f")
vat = st.number_input("VAT", min_value=0.0, step=1000.0, format="%.0f")

subtotal = price * quantity
total = subtotal - discount + vat

# ======================
# Jinja filter
# ======================
def nl2br(value):
    return value.replace("\n", "\n") if value else ""

jinja_env = Environment()
jinja_env.filters["nl2br"] = nl2br

# ======================
# Tạo phiếu
# ======================
if st.button("📄 Tạo phiếu bảo hành"):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as tmp:
        doc = DocxTemplate("template_with_placeholders.docx")

        context = {
            "date": date,
            "customer": customer,
            "phone": phone,
            "address": address,
            "info_product": info_product,
            "quantity": quantity,
            "price": f"{price:,.0f} VNĐ",
            "discount": f"{discount:,.0f} VNĐ",
            "vat": f"{vat:,.0f} VNĐ",
            "total": f"{total:,.0f} VNĐ",
            "stt": 1,
        }

        doc.render(context, jinja_env=jinja_env)
        doc.save(tmp.name)

        st.session_state.docx_file = tmp.name

    st.success("✅ Tạo phiếu bảo hành thành công!")

# ======================
# Download DOCX
# ======================
if st.session_state.docx_file and os.path.exists(st.session_state.docx_file):
    with open(st.session_state.docx_file, "rb") as f:
        st.download_button(
            "⬇️ Tải xuống phiếu bảo hành (DOCX)",
            f,
            file_name=f"{phone or 'phieu_bao_hanh'}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )

import streamlit as st

st.set_page_config(page_title="Phòng khám hỗ trợ chẩn đoán", page_icon="🩺")

# ===== Thông tin phòng khám =====
with st.sidebar:
    st.title("Phòng khám")
    st.write("👨‍⚕️ Bác sĩ: Nguyễn Quốc Thắng")
    st.write("📍 Địa chỉ: 37 Phan Văn Trị, Quận 5")
    st.write("📞 Điện thoại: 0909898838")

st.title("Hệ thống hỗ trợ chẩn đoán sức khỏe")

# ===== TÍNH BMI =====
st.header("1. Tính chỉ số BMI")

ho_ten = st.text_input("Họ và tên")
tuoi = st.number_input("Tuổi", 1, 120)

can_nang = st.number_input("Cân nặng (kg)", 1.0, 200.0)
chieu_cao = st.number_input("Chiều cao (m)", 0.5, 2.5)

if st.button("Tính BMI"):
    bmi = can_nang / (chieu_cao ** 2)
    st.write("BMI của bạn:", round(bmi,2))

    if bmi < 18.5:
        st.warning("Bạn thiếu cân")
    elif bmi < 25:
        st.success("Cân nặng bình thường")
    elif bmi < 30:
        st.warning("Bạn thừa cân")
    else:
        st.error("Bạn béo phì")

# ===== CHẨN ĐOÁN TRIỆU CHỨNG =====
st.header("2. Chuẩn đoán bệnh cơ bản")

trieu_chung_ho = st.checkbox("Ho")
trieu_chung_sot = st.checkbox("Sốt")
trieu_chung_dau_hong = st.checkbox("Đau họng")
trieu_chung_so_mui = st.checkbox("Sổ mũi")
trieu_chung_met_moi = st.checkbox("Mệt mỏi")
trieu_chung_dau_dau = st.checkbox("Đau đầu")

if st.button("Chuẩn đoán bệnh"):
    if trieu_chung_sot and trieu_chung_ho and trieu_chung_dau_hong:
        st.warning("Bạn có thể bị CẢM CÚM")
    elif trieu_chung_so_mui and trieu_chung_dau_hong:
        st.warning("Bạn có thể bị CẢM LẠNH")
    elif trieu_chung_ho and not trieu_chung_sot:
        st.warning("Bạn có thể bị HO thông thường")
    elif trieu_chung_sot and trieu_chung_met_moi and trieu_chung_dau_dau:
        st.warning("Bạn có thể bị SỐT VIRUS")
    else:
        st.info("Chưa xác định rõ bệnh, nên đến phòng khám")

# ===== CHAT TRIỆU CHỨNG =====
st.header("3. Chat mô tả triệu chứng")

if "tin_nhan" not in st.session_state:
    st.session_state.tin_nhan = []

for tin in st.session_state.tin_nhan:
    with st.chat_message(tin["vai_tro"]):
        st.markdown(tin["noi_dung"])

noi_dung_nhap = st.chat_input("Hãy mô tả triệu chứng của bạn...")

if noi_dung_nhap:
    st.session_state.tin_nhan.append({"vai_tro":"user","noi_dung":noi_dung_nhap})

    with st.chat_message("user"):
        st.markdown(noi_dung_nhap)

    tra_loi = "Cảm ơn bạn đã mô tả triệu chứng. Vui lòng liên hệ 0909898838 hoặc đến phòng khám để được bác sĩ kiểm tra."

    st.session_state.tin_nhan.append({"vai_tro":"assistant","noi_dung":tra_loi})

    with st.chat_message("assistant"):
        st.markdown(tra_loi)

st.write("---")
st.write("⚠️ Đây chỉ là hệ thống hỗ trợ chẩn đoán cơ bản")
st.write("📞 Liên hệ phòng khám: 0909898838")
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    'Họ và tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.5, 10.0],
    'Giữa kỳ':    [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.0, 9.0],
    'Cuối kỳ':    [8.0, 8.5, 6.5, 9.2, 7.2, 6.0, 8.8, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

st.subheader("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

st.subheader("2. Thống kê lớp học")
diem_tb = df['Tổng kết'].mean()
sv_cao_nhat = df.loc[df['Tổng kết'].idxmax()]
sv_thap_nhat = df.loc[df['Tổng kết'].idxmin()]
so_sv_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)}")
with col2:
    st.success(f"**Cao nhất:** {sv_cao_nhat['Họ và tên']} ({sv_cao_nhat['Tổng kết']} điểm)")
    st.error(f"**Thấp nhất:** {sv_thap_nhat['Họ và tên']} ({sv_thap_nhat['Tổng kết']} điểm)")

st.subheader("3. Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn một sinh viên để xem chi tiết:", df['Họ và tên'].tolist())
sv = df[df['Họ và tên'] == ten_sv].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv['Chuyên cần'])
c2.metric("Giữa kỳ", sv['Giữa kỳ'])
c3.metric("Cuối kỳ", sv['Cuối kỳ'])
c4.metric("Tổng kết", sv['Tổng kết'])
c5.metric("Xếp loại", sv['Xếp loại'])

st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df['Họ và tên'], df['Tổng kết'], color='#5D9DF5')
ax.set_title('Biểu đồ điểm tổng kết của 10 sinh viên', fontsize=13, fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Tên sinh viên')
ax.set_xlim(0, 10)
ax.invert_yaxis()
ax.grid(axis='x', linestyle='--', alpha=0.5)
st.pyplot(fig)

st.markdown("---")
st.caption("Người thực hiện: TRẦN THỊ ANH THƯ - MSSV: 045308004511")

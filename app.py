
import streamlit as st
import random
from datetime import datetime

# ページ設定
st.set_page_config(
    page_title="学生向け便利ツール",
    page_icon="🎓",
    layout="centered"
)

# デザイン
st.markdown("""
<style>
    .stApp {
        background-color: #f0f4f8;
    }
    h1 {
        color: #2c3e50;
    }
    .stButton button {
        background-color: #3498db;
        color: white;
        border-radius: 10px;
    }
</style>
""", unsafe_allow=True)

# タイトル
st.title("🎓 学生向け便利ツール")
st.write("勉強や学校生活を便利にするアプリです！")

st.caption("今日の日付：" + datetime.now().strftime("%Y年%m月%d日"))

# タブ
tab1, tab2, tab3, tab4 = st.tabs([
    "📝 ToDoリスト",
    "🔢 文字数カウント",
    "📒 メモ",
    "🔮 今日の運勢"
])

# -------------------------
# ToDoリスト
# -------------------------
with tab1:
    st.header("📝 課題管理")

    if "tasks" not in st.session_state:
        st.session_state.tasks = []

    task = st.text_input("新しい課題を入力")

    if st.button("課題を追加"):
        if task:
            st.session_state.tasks.append({
                "name": task,
                "done": False
            })
            st.success("課題を追加しました！")

    for i, item in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([4, 1])

        with col1:
            checked = st.checkbox(
                item["name"],
                value=item["done"],
                key=f"task_{i}"
            )
            item["done"] = checked

        with col2:
            if st.button("削除", key=f"delete_{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()

    total = len(st.session_state.tasks)
    completed = sum(
        1 for item in st.session_state.tasks
        if item["done"]
    )

    st.write(f"完了した課題：{completed} / {total}")

# -------------------------
# 文字数カウント
# -------------------------
with tab2:
    st.header("🔢 文字数カウント")

    text = st.text_area("文章を入力してください")

    st.metric("文字数（空白含む）", len(text))
    st.metric("文字数（空白除く）", len(text.replace(" ", "").replace("\n", "").replace("\t", "")))
    st.metric("単語数（英語）", len(text.split()))

# -------------------------
# メモ
# -------------------------
with tab3:
    st.header("📒 簡易メモ")

    if "memo" not in st.session_state:
        st.session_state.memo = ""

    st.session_state.memo = st.text_area(
        "自由にメモしてください",
        value=st.session_state.memo,
        height=250
    )

    st.info("メモはアプリを開いている間、一時的に保存されます。")

# -------------------------
# 今日の運勢
# -------------------------
with tab4:
    st.header("🔮 今日の運勢")

    fortunes = [
        ("大吉 🌟", "最高の一日！積極的に行動しよう！"),
        ("中吉 😊", "落ち着いて行動すれば良いことがあるかも。"),
        ("小吉 🍀", "小さな幸せを見つけよう！"),
        ("吉 👍", "いつも通り頑張れば大丈夫！"),
        ("凶 😅", "今日は無理せずゆっくり過ごそう。")
    ]

    if st.button("運勢を占う"):
        fortune = random.choice(fortunes)

        st.subheader(fortune[0])
        st.write(fortune[1])

# -------------------------
# フッター
# -------------------------
st.divider()
st.caption("Pythonで作成した学生向け便利ツール")
st.caption("© 2026 Student Tools")

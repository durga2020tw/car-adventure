import streamlit as st

st.set_page_config(
    page_title="變形跑車大冒險",
    page_icon="🚗"
)

st.title("🚗 變形跑車大冒險")

st.write(
    "你是一名普通國中生，今天早上一出門，"
    "發現家裡那台老舊的跑車突然站了起來！"
)

st.info("「長官，霸王龍機器人要來襲了，快上車！」")

# 第一次進入遊戲
if "step" not in st.session_state:
    st.session_state.step = 1

if "choice1" not in st.session_state:
    st.session_state.choice1 = ""


# 第一層選擇
if st.session_state.step == 1:

    st.subheader("你要怎麼做？")

    if st.button("1️⃣ 跳進跑車駕駛座"):
        st.session_state.choice1 = "1"
        st.session_state.step = 2
        st.rerun()

    if st.button("2️⃣ 拿掃把打跑車"):
        st.session_state.choice1 = "2"
        st.session_state.step = 2
        st.rerun()


# 第二層：路線 1
elif st.session_state.step == 2 and st.session_state.choice1 == "1":

    st.write("霸王龍機器人距離只剩下 100 公尺！")

    if st.button("🔴 按下超能變形"):
        st.session_state.step = "win1"
        st.rerun()

    if st.button("🔵 按下緊急彈射"):
        st.session_state.step = "lose1"
        st.rerun()


# 第二層：路線 2
elif st.session_state.step == 2 and st.session_state.choice1 == "2":

    st.write("跑車被你打得發出奇怪的聲音……")

    if st.button("🧹 繼續打"):
        st.session_state.step = "win2"
        st.rerun()

    if st.button("🙏 向跑車道歉"):
        st.session_state.step = "lose2"
        st.rerun()


# 結局 1
elif st.session_state.step == "win1":

    st.success("🎉 成功！")

    st.write(
        "跑車變形成巨型機器人，"
        "一拳把霸王龍機器人打飛！"
    )

    st.write("🏆 結局：拯救世界的跑車駕駛員")


# 結局 2
elif st.session_state.step == "lose1":

    st.error("💀 失敗！")

    st.write(
        "你按下彈射按鈕，"
        "直接飛進霸王龍機器人的嘴巴裡！"
    )

    st.write("🍖 結局：恐龍的午餐")


# 結局 3
elif st.session_state.step == "win2":

    st.success("🎉 成功！")

    st.write(
        "跑車被掃把打到狂笑，"
        "音波震退霸王龍機器人！"
    )

    st.write("🥋 結局：掃把武術大師")


# 結局 4
elif st.session_state.step == "lose2":

    st.error("💀 失敗！")

    st.write(
        "霸王龍只是想問路，"
        "結果誤會你不理牠，把整條街踩扁了！"
    )

    st.write("🦖 結局：被霸王龍踩扁")


# 重新開始
if st.session_state.step != 1:

    st.divider()

    if st.button("🔄 重新開始"):
        st.session_state.step = 1
        st.session_state.choice1 = ""
        st.rerun()
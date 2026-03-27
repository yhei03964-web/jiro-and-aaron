import streamlit as st
import time

# 初始化状态
if "scene" not in st.session_state:
    st.session_state.scene = None

st.write("東綸.同人小遊戲")
st.write("<我们没有未来了吗？没关系我们有过去>")
st.write("本游戏纯属同人创作，仅供同好交流，请勿用于商业用途。所有素材版权归原作者及所属公司所有。")

time.sleep(1)
st.write("炎亚纶睁开眼，发现自己被困在了一个多维空间\n周围全是莫名的场景，好像是，梦？还是，回忆？")
time.sleep(1)
st.write("'这是哪里?'")
time.sleep(1)
st.write("'这是你们的梦里啊!'")
time.sleep(1)
st.write("'!😡你有病吧？犯什么神经？😤把我放出去！'")
time.sleep(1)
st.write("'想都别想!'")
time.sleep(1)
st.write("'我为什么会来到这里？'")
time.sleep(1)
st.write("'你口业造太多了呗。😜'")
time.sleep(1)
st.write("炎亚纶哽住，但是拜托，他一直求神拜佛可不是希望灵验到这个地方🙏🏻")
time.sleep(1)
st.write("那个声音再次响了起来，'炎亚纶，吾集广大信女所愿，将你带到这个地方，机会把握在你自己手中，结局在你，我下面给你三次机会，你要选择哪个？'")
time.sleep(1)
st.write("'你有病吧？💅🏻选你妈。'")
time.sleep(1)
st.write("……")
time.sleep(1)
st.write("'不选拉到,🙄反正有人替你选😈!'")
time.sleep(1)
st.write("炎亚纶看见，周围所有不管他是否所熟悉的场景，都已极快的速度像一个地方涌去！")
st.write("⚠️ ⚠️ ⚠️")

st.write("代码错误###%接下来将由[你]，是的，##⚠️%#[屏幕前的你]，来替炎亚纶选择他将前往的空间！")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("[A]未知 ⚠️"):
        st.session_state.scene = "A"

with col2:
    if st.button("[B]未知 ⚠️"):
        st.session_state.scene = "B"

with col3:
    if st.button("[C]未知 ⚠️"):
        st.session_state.scene = "C"

choice = st.session_state.scene

# ================= A =================
if choice == "A":
    time.sleep(1)
    st.write("炎亚纶睁开眼，发现自己来到了飞轮海在日本的宣传期间")
    time.sleep(1)
    st.write("不偏不倚，他身上还穿着那件黑白条纹长袖，嘴里还唱着'happy birthday to me!'")
    time.sleep(1)
    st.write("他现在真的怀疑是在故意整自己")
    st.write("现在的他压根没法控制自己的身体！")
    st.write("'有病吧，😡这再怎么说也是我的身体！凭什么我没法控制😬！'")
    st.write("“你见过有谁能改变自己的回忆吗？”")
    time.sleep(1)
    st.write("越来越和记忆里的靠进，他就这样不受控制的和汪东城击掌，拥抱，然后就要说出来那句“jiro桑，i love you”")
    time.sleep(1)
    st.write("凭什么！")
    time.sleep(1)
    st.write("凭什么他回到现在还要屈辱的说出那句话？")
    time.sleep(1)
    st.write("凭什么他还是控制不了自己的身体？情绪")
    time.sleep(1)
    st.write("凭什么他在说完那句话之后还还要尴尬，不堪，去找补")
    time.sleep(1)
    st.write("凭什么汪东城就默认他说出来这句话是在给他表白？")
    time.sleep(1)
    st.write("凭什么就默认这句表白是爱情意义上的？")
    time.sleep(1)
    st.write("凭什么？")
    time.sleep(1)
    st.write("凭什么")
    time.sleep(1)
    st.write("凭什么？")
    time.sleep(1)
    st.write("警报⚠️警报⚠️警报⚠️感受到剧烈情绪波动！")
    time.sleep(1)
    st.write("代码错误❌\n代码错误❌\n代码❌错误")
    time.sleep(1)
    st.write("##fyuhgtuo––¥%%#")
    st.write("####+_=:+﹉#&&%%%&……###")

    choice2 = st.radio(
        "jiro桑，i love you这句话，将由你来选择，说，还是，不说[a]说，[b]不说",
        ["a", "b"]
    )

    if choice2 == "a":
        st.write("再说出这句话的时候，炎亚纶心里很复杂，屈辱，愤怒，还有，心里的气慢慢放松…")

    if choice2 == "b":
        st.write("警报⚠️警报⚠️")
        time.sleep(1)
        st.write("根据计算以及人物心里评估！此结果为不可能！")
        st.write("结果为乱码，有病毒侵扰您的设备风险！警告！hazardous article! Please stop🛑 watching.")

    st.write("炎亚纶要从这里抽离的时候，看见了逐渐清醒的吴秉如")
    st.write("“喂，吴秉如，我劝你离他远点哦！”")
    st.write("“你谁啊？刚才占据我身体现在还挑拨我和哥的关系。有病去治行吗？”")
    time.sleep(1)
    st.write("“……低能儿”")
    time.sleep(1)
    st.write("“你个哥布林骂谁呢？”吴秉如开始输出🤬")
    st.write("还好炎亚纶这时已经离开了，不然就是一场恶战！")
    st.write("等他在睁开眼，手里面握着一张他和汪东城拥抱🫂的照片")
    time.sleep(1)
    st.write("他看了一下，把照片撕了……")

# ================= B =================
elif choice == "B":
    st.write("一睁眼，炎亚纶发现自己来到了一个全然不认识的地方")
    st.write("这次他是以👻旁观者的形式看着这一期")
    st.write("眼前的汪东城看着还很年轻")
    st.write("'炎亞綸呢，就當小丸子吧🥰'")
    st.write("他想起来了，这个时候他俩其实已经闹掰了，但是采访问到这个问题，汪东城还是这样说了")
    time.sleep(1)
    st.write("你汪东城就是这样的一个烂好人，你装什么装？")
    time.sleep(1)
    st.write("你为什么这么好？你凭什么这么好？")
    time.sleep(1)
    st.write("当时我受伤了是你把我背到台上")
    time.sleep(1)
    st.write("每次我生气了也都是你来哄我")
    time.sleep(1)
    st.write("为什么？")
    time.sleep(1)
    st.write("他知道这件事，可是知道和亲眼看到完全不是一回儿事")
    time.sleep(1)
    st.write("原以为自己已经铁石心肠，却还是会哭")
    time.sleep(1)
    st.write("人为什么都是这么复杂，恶心的要死")
    time.sleep(1)
    st.write("他已经泪流满面")
    time.sleep(1)
    st.write("汪东城说完那句话，看着镜头笑了一下")
    time.sleep(1)
    st.write("总感觉对视上了，这么多年，炎亚纶还是会浑身颤栗")
    time.sleep(1)
    st.write("'喂，结束了没？我不想在这儿呆了'")
    time.sleep(1)
    st.write("'……查询到请求，同意。'")

# ================= C =================
elif choice == "C":
    st.write("再睁眼，这次是一个空间比较小，却很温馨的房间")
    st.write("炎亚纶还没反应过来，就听到一个声音'亚纶'")
    st.write("'这是哪儿'")
    st.write("'这是你的梦里幻想，检测到你的潜意识里想好好谈一谈'")
    st.write("他又听见汪东城再说话'亚纶，你还好吗'")
    st.write("代码错误❌")
    time.sleep(1)
    st.write("空间紊乱，待暂不可查")
    time.sleep(1)
    st.write("We are sorry for this mistake❌")
    time.sleep(1)
    st.write("Please wait patiently and give us a remedy.")
    time.sleep(1)
    st.write("%%&&﹉……%;$***:###")
    st.write("We have tried our best to repair and find a trace of residual program.")
    st.write("为您播报")
    time.sleep(1)
    st.write("'你傻吧？'")
    time.sleep(1)
    st.write("jiro， ❤️heart rate100")
    time.sleep(1)
    st.write("Aaron,💗heart rate105")
    time.sleep(1)
    st.write("Aaron，heart rate120!!!")
    time.sleep(1)
    st.write("……")
    time.sleep(2)
    st.write("Temporarily unknown")

    st.write("炎亚纶躺在这个空间里，可能是在这里的时间太久，真正的身体负荷不了长时间的睡眠，又或者是入眠就被拉入这里，身体过于劳累，反正他已经不想动了")
    st.write("他看着头顶上所展示的一幅幅画面。慢慢感受着经历这一切够莫名的情绪，感受着心跳，感受着一呼一吸……")
    time.sleep(1)
    st.write("'亚纶，你还好吗？'")
    time.sleep(3)
    st.write("汪东城")
    time.sleep(1)
    st.write("这个时候炎亚纶才想起来，他刚到这里是，那个声音说的是，这是，你们，的梦")
    st.write("……")

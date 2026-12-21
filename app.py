
import streamlit as st
import requests

# 網頁設定
st.set_page_config(
    page_title="CineMind｜電影分析與視覺文化",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CineMind 視覺設計
st.markdown("""
<style>

.stApp {
    background-color: #171717;
    color: #F2EEE5;
}

section[data-testid="stSidebar"] {
    background-color: #222222;
}

h1, h2, h3 {
    color: #E9D8B5 !important;
    font-family: serif;
}

p, label, span {
    color: #E8E4DC;
}

.stButton > button {
    background-color: #A88D5B;
    color: #171717;
    border: none;
    border-radius: 6px;
    padding: 0.6rem 1.2rem;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #C6AD7D;
    color: #171717;
}

div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea {
    background-color: #292929;
    color: #FFFFFF;
}

div[data-baseweb="select"] {
    background-color: #292929;
}

hr {
    border-color: #514735;
}

</style>
""", unsafe_allow_html=True)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:8b"

# CineMind 展示模式設定
try:
    DEMO_MODE = (
        str(st.secrets.get("CINEMIND_DEMO_MODE", "false")).lower()
        == "true"
    )
except Exception:
    DEMO_MODE = False

# AI 分析功能
def analyze_movie(movie_name, movie_content, analysis_type):

    prompt = f"""
你是一位專業的電影分析助手。
請使用台灣繁體中文回答。
請嚴格遵守以下語言規則：
1. 全程使用繁體中文（台灣用語）。
2. 禁止使用簡體中文字。
3. 電影名稱若有正式的台灣譯名，請優先使用台灣譯名。
4. 使用台灣常見的標點符號與詞彙。
5. 不要在回答中混用簡體中文。

電影名稱：{movie_name}

使用者提供的電影內容：
{movie_content}

分析方向：{analysis_type}

請依照分析方向進行有條理的分析。
可以從電影主題、角色、敘事、攝影、
構圖、色彩、光線及歷史文化背景切入。

請注意：
1. 不要捏造電影情節或不存在的場景。
2. 資訊不足時，請明確說明。
3. 區分客觀情節與主觀詮釋。
4. 使用清楚的小標題與段落。
5. 直接提供分析結果，不要列出內部推理過程。
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    result = response.json()
    return result["message"]["content"]

# AI 電影比較功能
def compare_movies(movie1, content1, movie2, content2):

    prompt = f"""
你是一位專業的電影研究與影像文化分析助手。
請使用台灣繁體中文，比較以下兩部電影。
請嚴格遵守以下語言規則：
1. 全程使用繁體中文（台灣用語）。
2. 禁止使用簡體中文字。
3. 電影名稱若有正式的台灣譯名，請優先使用台灣譯名。
4. 使用台灣常見的標點符號與詞彙。
5. 不要在回答中混用簡體中文。

第一部電影：{movie1}
相關內容：{content1}

第二部電影：{movie2}
相關內容：{content2}

請從以下五個面向進行比較：

一、故事與敘事
比較兩部電影的故事內容、敘事結構與表現方式。

二、核心主題
分析兩部電影共同關注的議題，以及彼此的差異。

三、角色與人物關係
比較主要角色的處境、性格與人物關係。

四、影像語言
比較攝影、構圖、色彩、光線及視覺風格。
如果提供的資料不足，請明確說明。

五、歷史與文化背景
探討兩部電影與各自社會、歷史及文化環境的關係。

最後請整理：
1. 兩部電影最重要的共同點。
2. 兩部電影最明顯的差異。
3. 你的整體比較觀察與結論。

注意：
- 不要捏造電影情節或不存在的場景。
- 不確定的歷史資料不可當成事實。
- 區分客觀描述與主觀詮釋。
- 以清楚的小標題呈現分析。
- 不要列出內部推理過程。
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    result = response.json()
    return result["message"]["content"]

# AI 電影推薦功能
def recommend_movies(preferences, favorite_movie, favorite_director):

    prompt = f"""
你是一位專業的電影策展人與電影研究助手。
請使用台灣繁體中文，根據使用者的觀影偏好推薦電影。
請嚴格遵守以下語言規則：
1. 全程使用繁體中文（台灣用語）。
2. 禁止使用簡體中文字。
3. 電影名稱若有正式的台灣譯名，請優先使用台灣譯名。
4. 使用台灣常見的標點符號與詞彙。
5. 不要在回答中混用簡體中文。

使用者的觀影偏好：
{preferences}

喜歡的電影：
{favorite_movie}

喜歡的導演：
{favorite_director}

請推薦 5 部電影，不可以少於 5 部。

請使用以下格式列出：
1. 電影名稱
   - 導演：
   - 類型：
   - 劇情簡介：
   - 推薦理由：

2. 電影名稱
   - 導演：
   - 類型：
   - 劇情簡介：
   - 推薦理由：

請依照相同格式列出第 3、4、5 部電影。

如果不確定電影資料，請標示不確定，不要編造電影或導演資訊。

最後請補充：
- 這五部電影之間的共同特色。
- 如果使用者想進一步探索，可以從哪一部開始觀看。

注意：
1. 不要捏造電影或導演。
2. 不確定的上映年份、導演或電影資料，請標示待確認。
3. 不要把推測當成客觀事實。
4. 推薦內容應有不同特色，不要只是重複同一類型。
5. 請使用清楚的小標題。
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    result = response.json()
    return result["message"]["content"]

# CineMind 側邊導覽
with st.sidebar:
    st.title("🎬 CineMind")
    st.caption("AI Film & Visual Culture")

    st.divider()

    st.markdown("### 探索功能")
    st.markdown("""
    - 🎥 單部電影分析
    - 🎞️ 電影比較
    - 🍿 電影推薦
    """)

    st.divider()

    if DEMO_MODE:
        st.caption("展示模式")
        st.caption("Sample Content · Streamlit")
    else:
        st.caption("Powered by Qwen 3 8B")
        st.caption("Local AI · Streamlit · Ollama")

# 網頁標題
st.title("🎬 CineMind")
st.subheader("AI 電影分析與視覺文化探索平台")

st.write(
    "從電影故事、角色、影像語言到文化背景，"
    "探索電影背後更深層的意義。"
)

st.divider()

# 電影分析區
st.header("🎥 AI 電影分析")

movie_name = st.text_input(
    "請輸入電影名稱",
    placeholder="例如：再見列寧"
)

movie_content = st.text_area(
    "請輸入電影劇情或你想分析的內容",
    placeholder="輸入電影簡介、劇情片段或自己的觀察……",
    height=160
)

analysis_type = st.selectbox(
    "選擇分析方向",
    [
        "完整電影分析",
        "劇情與核心主題",
        "角色與人物關係",
        "攝影與影像語言",
        "歷史與文化背景"
    ]
)

if st.button("開始 AI 電影分析", type="primary"):

    if not movie_name.strip():
        st.warning("請先輸入電影名稱。")

    elif not movie_content.strip():
        st.warning("請輸入電影劇情或相關內容。")

    else:
        with st.spinner("CineMind 正在分析電影，請稍候……"):

            try:
                result = analyze_movie(
                    movie_name,
                    movie_content,
                    analysis_type
                )

                st.success("電影分析完成！")

                st.subheader("📖 AI 分析結果")
                st.markdown(result)

            except requests.exceptions.ConnectionError:
                st.error(
                    "無法連接 Ollama。請確認 Ollama "
                    "已經在電腦上執行。"
                )

            except requests.exceptions.Timeout:
                st.error(
                    "AI 回應時間較長，請稍後再試。"
                )

            except requests.exceptions.RequestException as e:
                st.error(f"呼叫 AI 時發生錯誤：{e}")

            except Exception as e:
                st.error(f"發生未預期的錯誤：{e}")


st.divider()

# AI 電影比較區
st.divider()
st.header("🎞️ AI 電影比較")
st.write(
    "輸入兩部電影的名稱與相關內容，"
    "讓 CineMind 探索兩部電影之間的異同。"
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("🎬 第一部電影")

    movie1 = st.text_input(
        "第一部電影名稱",
        placeholder="例如：再見列寧",
        key="compare_movie_1"
    )

    content1 = st.text_area(
        "第一部電影內容",
        placeholder="輸入電影劇情、主題或相關觀察……",
        height=150,
        key="compare_content_1"
    )

with col2:
    st.subheader("🎬 第二部電影")

    movie2 = st.text_input(
        "第二部電影名稱",
        placeholder="例如：地下社會",
        key="compare_movie_2"
    )

    content2 = st.text_area(
        "第二部電影內容",
        placeholder="輸入電影劇情、主題或相關觀察……",
        height=150,
        key="compare_content_2"
    )

if st.button("開始 AI 電影比較", type="primary"):

    if not movie1.strip() or not movie2.strip():
        st.warning("請輸入兩部電影的名稱。")

    elif movie1.strip() == movie2.strip():
        st.warning("請選擇兩部不同的電影進行比較。")

    elif not content1.strip() or not content2.strip():
        st.warning("請輸入兩部電影的相關內容。")

    else:
        with st.spinner("CineMind 正在比較兩部電影……"):

            try:
                result = compare_movies(
                    movie1,
                    content1,
                    movie2,
                    content2
                )

                st.success("電影比較完成！")

                st.subheader("📊 AI 電影比較結果")
                st.markdown(result)

            except requests.exceptions.ConnectionError:
                st.error("無法連接 Ollama，請確認 Ollama 正在執行。")

            except requests.exceptions.Timeout:
                st.error("AI 回應時間較長，請稍後再試。")

            except requests.exceptions.RequestException as e:
                st.error(f"呼叫 AI 時發生錯誤：{e}")

            except Exception as e:
                st.error(f"發生未預期的錯誤：{e}")


st.divider()

st.caption(
    "CineMind｜AI 電影分析與視覺文化探索平台"
)

# AI 電影推薦區
st.divider()

st.header("🍿 AI 電影推薦")

st.write(
    "告訴 CineMind 你的觀影喜好，"
    "探索可能符合你興趣的電影。"
)

preferences = st.text_area(
    "你喜歡什麼樣的電影？",
    placeholder="例如：我喜歡探討歷史、政治、集體記憶與社會變遷的電影。",
    height=120,
    key="recommend_preferences"
)

favorite_movie = st.text_input(
    "你喜歡的電影",
    placeholder="例如：再見列寧",
    key="recommend_favorite_movie"
)

favorite_director = st.text_input(
    "你喜歡的導演（選填）",
    placeholder="例如：楊德昌",
    key="recommend_favorite_director"
)

if st.button("開始 AI 電影推薦", type="primary"):

    if not preferences.strip():
        st.warning("請先描述你的觀影喜好。")

    else:
        with st.spinner("CineMind 正在尋找適合你的電影……"):

            try:
                result = recommend_movies(
                    preferences,
                    favorite_movie,
                    favorite_director
                )

                st.success("電影推薦完成！")

                st.subheader("🎬 CineMind 推薦清單")
                st.markdown(result)

            except requests.exceptions.ConnectionError:
                st.error("無法連接 Ollama，請確認 Ollama 正在執行。")

            except requests.exceptions.Timeout:
                st.error("AI 回應時間較長，請稍後再試。")

            except requests.exceptions.RequestException as e:
                st.error(f"呼叫 AI 時發生錯誤：{e}")

            except Exception as e:
                st.error(f"發生未預期的錯誤：{e}")

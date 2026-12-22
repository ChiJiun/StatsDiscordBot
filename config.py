import os
from dotenv import load_dotenv

# 載入環境變數檔案
load_dotenv()

# Discord 和 OpenAI 設定
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = "gpt-6-luna"

# Google Drive 設定（OAuth2）
UPLOADS_FOLDER_ID = os.getenv("UPLOADS_FOLDER_ID")
REPORTS_FOLDER_ID = os.getenv("REPORTS_FOLDER_ID")

# 檔案路徑設定
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

# 確保目錄存在
os.makedirs(UPLOADS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

# Discord 頻道設定
WELCOME_CHANNEL_ID = int(os.getenv("WELCOME_CHANNEL_ID", 0))  # 歡迎頻道 ID
NCUFN_CHANNEL_ID = int(os.getenv("NCUFN_CHANNEL_ID", 0))  # 中央財金系頻道 ID
NCUEC_CHANNEL_ID = int(os.getenv("NCUEC_CHANNEL_ID", 0))  # 中央經濟系頻道 ID
CYCUIUBM_CHANNEL_ID = int(os.getenv("CYCUIUBM_CHANNEL_ID", 0))  # 中原國商頻道 ID
CYCUBA_CHANNEL_ID = int(os.getenv("CYCUBA_CHANNEL_ID", 0))  # CYCUBA 頻道 ID
HWIS_CHANNEL_ID = int(os.getenv("HWIS_CHANNEL_ID", 0))  # 作業公告頻道 ID

# 管理員通知設定
ADMIN_CHANNEL_ID = int(os.getenv("ADMIN_CHANNEL_ID", 0))  # 管理員通知頻道 ID
ADMIN_ROLE_ID = int(os.getenv("ADMIN_ROLE_ID", 0))  # 管理員身分組 ID（用於提及）

# Discord 身分組設定
NCUFN_ROLE_NAME = "NCUFN"  # 中央大學財金系
NCUEC_ROLE_NAME = "NCUEC"  # 中央大學經濟系
CYCUIUBM_ROLE_NAME = "CYCUIUBM"  # 中原大學國際商學學士學位學程
CYCUBA_ROLE_NAME = "CYCUBA"  # CYCUBA 班級
HWIS_ROLE_NAME = "HWIS"  # 作業公告身分組

# 可選：如果您有特定的身分組 ID，可以在這裡設定
NCUFN_ROLE_ID = int(os.getenv("NCUFN_ROLE_ID", 0))  # 可選：NCUFN 身分組 ID
NCUEC_ROLE_ID = int(os.getenv("NCUEC_ROLE_ID", 0))  # 可選：NCUEC 身分組 ID
CYCUIUBM_ROLE_ID = int(os.getenv("CYCUIUBM_ROLE_ID", 0))  # 可選：CYCUIUBM 身分組 ID
CYCUBA_ROLE_ID = int(os.getenv("CYCUBA_ROLE_ID", 0))  # 可選：CYCUBA 身分組 ID
HWIS_ROLE_ID = int(os.getenv("HWIS_ROLE_ID", 0))  # 可選：HWIS 身分組 ID

# 資料庫設定
DB_PATH = "homework.db"

# 目錄設定
PROMPTS_DIR = os.path.join(BASE_DIR, "prompts")

# 特定題目的 Prompt 檔案路徑配置（必須是字典格式，包含 english 和 statistics）
SPECIFIC_PROMPTS = {
    "Age and Viewing Habits 考卷": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Stats_prompt.txt")
    },
    "Typing Practice": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Typing Practice.txt")
    },
    "SOCS_S-M ratio": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "S-M ratio.txt")
    },
    "SOCS_S-M ratio-2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "S-M ratio.txt")
    },
    "SOCS_Midterm": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "S-M ratio.txt")
    },
    "Four-Step_Simulation_random guessing": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-Step_Simulation.txt")
    },
    "Four-Step_Proportion_App or in-store": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-Step_Proportion.txt")
    },
    "Four-Step_Population Mean": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-Step_Population Mean.txt")
    },
    "Four-Step_Final": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-step_Final.txt")
    },
    "Four-Step_Proportion Test": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-step_Proportion Test.txt")
    },
    "FRQ_Confidence Interval for Proportion_CB": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "FRQ_Confidence Interval for Proportion_CB.txt")
    },
    "FRQ_Ch6_CI for P": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "FRQ_Ch6_CI for P.txt")
    },
    "Four-Step_T Test": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-Step_T Test.txt")
    },
    "Four-Step_Difference in population proportion": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-Step_Difference in population proportion.txt")
    },
    "National Central University": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "National Central University.txt")
    },
    "Four-Step_Midterm_2 Sample F-Test for Equal Population Variances": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-Step_Midterm_2 Sample F-Test for Equal Population Variances.txt")
    },
    "Four-Step_1-Sample Chi squared Test for GOF": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-Step_1-Sample Chi squared Test for GOF.txt")
    },
    "Four-Step_Chi-square Test for Independence": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Four-Step_Chi-square Test for Independence.txt")
    },
    "National Central University 2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "National Central University 2.txt")
    },
    "Final Exam": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Final Exam.txt")
    },
    "Handwriting to Text Practice": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "Handwriting to Text Practice.txt")
    },
    "DFSO_Business_FRQ": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "DFSO_Business_FRQ.txt")
    },
    "DFSO_Demand_FRQ": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "DFSO_Demand_FRQ.txt")
    },
    "SOCS_Comparison_Practice 1st": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "SOCS_Comparison_Practice 1st.txt")
    },
    "SOCS_Comparison_Practice 2nd": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "SOCS_Comparison_Practice 2nd.txt")
    },
    "5.4-PROP-Practice 1-Round 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.4-PROP-Practice 1-Round 1.txt")
    },
    "5.4-PROP-Practice 1-Round 2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.4-PROP-Practice 1-Round 2.txt")
    },
    "5.3-MEAN-Practice 1-Round 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.3-MEAN-Practice 1-Round 1.txt")
    },
    "5.3-MEAN-Practice 1-Round 2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.3-MEAN-Practice 1-Round 2.txt")
    },
    "SOCS_Comparison_Fulfillment_Times": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "SOCS_Comparison_Fulfillment_Times.txt")
    },
    "5.4-PROP-Practice 2-Round 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.4-PROP-Practice 2-Round 1.txt")
    },
    "5.4-PROP-Practice 2-Round 2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.4-PROP-Practice 2-Round 2.txt")
    },
    "5.3-MEAN-Practice 2-Round 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.3-MEAN-Practice 2-Round 1.txt")
    },
    "5.3-MEAN-Practice 2-Round 2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.3-MEAN-Practice 2-Round 2.txt")
    },
    "5.4-PROP-Test 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.4-PROP-Test 1.txt")
    },
    "5.3-MEAN-Test 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "5.3-MEAN-Test 1.txt")
    },
    "SOCS_Comparison_Fulfillment_Test": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "SOCS_Comparison_Fulfillment_Test.txt")
    },
    "6.4-CI for p-Practice A-Round 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.4-CI for p-Practice A-Round 1.txt")
    },
    "6.4-CI for p-Practice A-Round 2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.4-CI for p-Practice A-Round 2.txt")
    },
    "6.4-CI for p-Practice B-Round 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.4-CI for p-Practice B-Round 1.txt")
    },
    "6.4-CI for p-Practice B-Round 2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.4-CI for p-Practice B-Round 2.txt")
    },
    "6.3-CI for mu-Practice A-Round 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.3-CI for mu-Practice A-Round 1.txt")
    },
    "6.3-CI for mu-Practice A-Round 2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.3-CI for mu-Practice A-Round 2.txt")
    },
    "6.4-PROP-Test1-Version A": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.4-PROP-Test1-Version A.txt")
    },
    "6.4-PROP-Test1-Version B": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.4-PROP-Test1-Version B.txt")
    },
    "6.3-CI for mu-Practice B-Round 1": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.3-CI for mu-Practice B-Round 1.txt")
    },
    "6.3-CI for mu-Practice B-Round 2": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.3-CI for mu-Practice B-Round 2.txt")
    },
    "6.3-MEAN-Test1-Version A": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.3-MEAN-Test1-Version A.txt")
    },
    "6.3-MEAN-Test1-Version B": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "6.3-MEAN-Test1-Version B.txt")
    },
    "SOCS_Kentucky_Milk_WWBID": {
        "english": os.path.join(PROMPTS_DIR, "Eng_prompt.txt"),
        "statistics": os.path.join(PROMPTS_DIR, "SOCS_Kentucky_Milk_WWBID.txt")
    }
}


def get_safe_filename(text):
    """將文字轉換為安全的檔案/資料夾名稱"""
    unsafe_chars = ["/", "\\", ":", "*", "?", '"', "<", ">", "|"]
    safe_text = text
    for char in unsafe_chars:
        safe_text = safe_text.replace(char, "_")
    return safe_text


def get_student_upload_path(class_name, student_id, filename):
    """取得學生上傳檔案的完整路徑"""
    safe_class_name = get_safe_filename(class_name)
    upload_dir = os.path.join(UPLOADS_DIR, safe_class_name, str(student_id))
    os.makedirs(upload_dir, exist_ok=True)
    return os.path.join(upload_dir, filename)


def get_student_report_path(class_name, student_id, filename):
    """取得學生報告檔案的完整路徑"""
    safe_class_name = get_safe_filename(class_name)
    report_dir = os.path.join(REPORTS_DIR, safe_class_name, str(student_id))
    os.makedirs(report_dir, exist_ok=True)
    return os.path.join(report_dir, filename)

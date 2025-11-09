import json

def read_setting_value(key):
    try:
        with open('seting.json', 'r') as f:
            settings = json.load(f)
        return settings.get(key)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Lỗi: Không thể load hoặc đọc file seting.json. Sử dụng giá trị mặc định.")
        return None

def read_prefix():
    return read_setting_value('prefix')

def read_admin():
    return read_setting_value('admin')

# --- BIẾN CẤU HÌNH CỐ ĐỊNH ---

IMEI = "ff374d91-c974-4042-9c36-2acd73e15027-3c9fc7ddec9b58823c1c96756dbd45d8"
SESSION_COOKIES = {"url":"https://chat.zalo.me","cookies":[
    {"name":"_ga","value":"GA1.2.1588431156.1762507018"},
    {"name":"__zi","value":"3000.SSZzejyD6zOgdh2mtnLQWYQN_RAG01ICFjIXe9fEM8WwdkMdc41NZt2MvQNMH52ESfBaeZ0t.1"},
    {"name":"__zi-legacy","value":"3000.SSZzejyD6zOgdh2mtzLQWYQN_RAG01ICFjIXe9fEM8WwdkMdc41NZt2MvQNMH52ESfBaeZ0t.1"},
    {"name":"ozi","value":"2000.QOBlzDCV2uGerkFzm09VqM3MwF_21LdRAjFhyOm1Njeer-hsC3S.1"},
    {"name":"app.event.zalo.me","value":"1362629301431752288"},
    {"name":"_ga_3EM8ZPYYN3","value":"GS2.2.s1762570582$o3$g0$t1762570582$j60$l0$h0"},
    {"name":"zpsid","value":"0h3P.447836974.2.jH55as35FOzEjeoLRCKzZnMsJxjKyWMyLlmAknIdFZn-s9eeOQICWGd5FOy"},
    {"domain":".chat.zalo.me","expirationDate":1770435225.883825,"hostOnly":False,"httpOnly":True,"name":"zpw_sek","path":"/","sameSite":"lax","secure":True,"session":False,"storeId":"0","value":"S-ri.447836974.a0.YlIF8M5kF3XF7OqYG6uyE1fCMLD3L1vk0ofVIYK_VaisEsfxKJi9I2fOQMu6Km4Q71fUEz9m8P_6Rrw9RmSyE0"},
    {"name":"_zlang","value":"vn"}
]}
API_KEY = 'api_key'
SECRET_KEY = 'secret_key'

# ID Zalo CỦA BẠN (Đã thêm ID bạn cung cấp)
OWNER_ID = "1398993662393647256"

# --- ĐẢM BẢO PREFIX LUÔN LÀ CHUỖI ---
raw_prefix = read_prefix()
PREFIX = str(raw_prefix) if raw_prefix is not None else "."

# --- ĐẢM BẢO ADMIN LUÔN LÀ DANH SÁCH CHUỖI (STRING LIST) ---
raw_admin = read_admin()
if raw_admin is None:
    ADMIN = []
elif isinstance(raw_admin, list):
    # Nếu là list, chuyển từng phần tử sang chuỗi
    ADMIN = [str(id) for id in raw_admin]
else:
    # Nếu là một giá trị đơn (float, int, string), chuyển nó sang chuỗi và đặt vào list
    ADMIN = [str(raw_admin)]
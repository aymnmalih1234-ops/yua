from flask import Flask, request, jsonify
import requests
import json
from SignerPy import sign, get
import re
import cloudscraper
from bs4 import BeautifulSoup
from user_agent import generate_user_agent as gen

app = Flask(__name__)

# الدالة الأولى من الكود الأول (لجلب user_id بدقة)
def get_user_id_v1(un):
    """الدالة الأصلية من الكود الأول للحصول على ID المستخدم"""
    un = un.strip().lstrip('@')
    ur = f'https://www.tiktok.com/@{un}'
    hd = {'User-Agent': str(gen())}
    
    try:
        rs = requests.get(ur, headers=hd)
        if '{"userInfo":{' in rs.text:
            if_ = str(rs.text).split('{"userInfo":{')[1]
            ui = if_.split(':{"id":')[1].split('""')[0].split('"')[1]  
            return ui
        elif '"user":{"id":"' in rs.text:
            match = re.search(r'"user":{"id":"([^"]+)"', rs.text)
            if match:
                return match.group(1)
        
        api_url = f"https://www.tikwm.com/api/user/info?unique_id={un}"
        response = requests.get(api_url)
        if response.status_code == 200:
            data = response.json()
            if data.get("code") == 0 and "data" in data:
                return data["data"]["user"]["id"]
        
        return None
    except Exception as e:
        return None

# الدالة الثانية من الكود الأول (لجلب معلومات تفصيلية)
def get_detailed_info_v1(ui):
    """الدالة الأصلية من الكود الأول للحصول على معلومات تفصيلية"""
    ur = "https://webcast22-normal-c-alisg.tiktokv.com/webcast/user/"

    hd = {
        "Host": "webcast22-normal-c-alisg.tiktokv.com",
        "cookie": "store-idc=alisg; passport_csrf_token=20e9da8b0e16abaa45d4ce2ad75a1325; passport_csrf_token_default=20e9da8b0e16abaa45d4ce2ad75a1325; d_ticket=913261767c3f16148c133796e661c1d83cf5d; multi_sids=7464926696447099909%3A686e699e8bbbc4e9f5e08d31c038c8e4; odin_tt=e2d5cd703c2e155d572ad323d28759943540088ddc6806aa9a9b48895713be4b585e78bf3eb17d28fd84247c4198ab58fab17488026468d3dde38335f4ab928ad1b9bd82a2fb5ff55da00e3368b4d215; cmpl_token=AgQQAPMsF-RPsLemUeAYPZ08_KeO5HxUv5IsYN75Vg; sid_guard=686e699e8bbbc4e9f5e08d31c038c8e4%7C1751310846%7C15552000%7CSat%2C+27-Dec-2025+19%3A14%3A06+GMT; uid_tt=683a0288ad058879bbc16d3b696fa815e1d72c050bdb2d14b824141806068417; uid_tt_ss=683a0288ad058879bbc16d3b696fa815e1d72c050bdb2d14b824141806068417; sid_tt=686e699e8bbbc4e9f5e08d31c038c8e4; sessionid=686e699e8bbbc4e9f5e08d31c038c8e4; sessionid_ss=686e699e8bbbc4e9f5e08d31c038c8e4; store-country-code=eg; store-country-code-src=uid; tt-target-idc=alisg; ttwid=1%7Cmdx9QyT3L35S3CFNpZ_6a1mG2Q3hbfWvwQh6gY5hjhw%7C1751310949%7C253ef523ddc8960c5f52b286d8ce0afc2623ec081a777dac3ba5606ecdc1bd40; store-country-sign=MEIEDPH3p6xlgJXYVovxBgQgMf22gnCf0op7iOSSy6oKKB7paF60OVLAsxbGkh6BUGAEEF0aMxzItZZ03IrkjedsuYY; msToken=Srtgt7p6ncYXI8gph0ecExfl9DpgLtzOynFNZjVGLkKUjqV0J1JI8aBoE8ERmO5f43HQhtJxcU2FeJweSbFIlIOADOHP_z75VvNeA2hp5LN1JZsKgj-wymAdEVJt",
        "x-tt-pba-enable": "1",
        "x-bd-kmsv": "0",
        "x-tt-dm-status": "login=1;ct=1;rt=1",
        "live-trace-tag": "profileDialog_batchRequest",
        "sdk-version": "2",
        "x-tt-token": "034865285659c6477b777dec3ab5cd0aa70363599c1acde0cd4e911a51fed831bdb2ec80a9a379e8e66493471e519ccf05287299287a55f0599a72988865752a3668a1a459177026096896cf8d50b6e8b5f4cec607bdcdee5a5ce407e70ce91d52933--0a4e0a20da4087f3b0e52a48822384ac63e937da36e5b0ca771f669a719cf633d66f8aed12206a38feb1f115b80781d5cead8068600b779eb2bba6c09d8ae1e6a7bc44b46b931801220674696b746f6b-3.0.0",
        "passport-sdk-version": "6031490",
        "x-vc-bdturing-sdk-version": "2.3.8.i18n",
        "x-tt-request-tag": "n=0;nr=011;bg=0",
        "x-tt-store-region": "eg",
        "x-tt-store-region-src": "uid",
        "rpc-persist-pyxis-policy-v-tnc": "1",
        "x-ss-dp": "1233",
        "x-tt-trace-id": "00-c24dca7d1066c617d7d3cb86105004d1-c24dca7d1066c617-01",
        "user-agent": "com.zhiliaoapp.musically/2023700010 (Linux; U; Android 11; ar; SM-A105F; Build/RP1A.200720.012; Cronet/TTNetVersion:f6248591 2024-09-11 QuicVersion:182d68c8 2024-05-28)",
        "accept-encoding": "gzip, deflate, br",
        "x-tt-dataflow-id": "671088640"
    }

    pr = {
        "user_role": '{"7464926696447099909":1,"7486259459669820432":1}',
        "request_from": "profile_card_v2",
        "sec_anchor_id": "MS4wLjABAAAAiwBH59yM2i_loS11vwxZsudy4Bsv5L_EYIkYDmxgf-lv3oZL4YhQCF5oHQReiuUV",
        "request_from_scene": "1",
        "need_preload_room": "false",
        "target_uid": ui,
        "anchor_id": "246047577136308224",
        "packed_level": "2",
        "need_block_status": "true",
        "current_room_id": "7521794357553400594",
        "device_platform": "android",
        "os": "android",
        "ssmix": "a",
        "_rticket": "1751311566864",
        "cdid": "808876f8-7328-4885-857d-8f15dd427861",
        "channel": "googleplay",
        "aid": "1233",
        "app_name": "musical_ly",
        "version_code": "370001",
        "version_name": "37.0.1",
        "manifest_version_code": "2023700010",
        "update_version_code": "2023700010",
        "ab_version": "37.0.1",
        "resolution": "720*1382",
        "dpi": "280",
        "device_type": "SM-A105F",
        "device_brand": "samsung",
        "language": "ar",
        "os_api": "30",
        "os_version": "11",
        "ac": "wifi",
        "is_pad": "0",
        "current_region": "IQ",
        "app_type": "normal",
        "sys_region": "IQ",
        "last_install_time": "1751308971",
        "timezone_name": "Asia/Baghdad",
        "residence": "IQ",
        "app_language": "ar",
        "timezone_offset": "10800",
        "host_abi": "armeabi-v7a",
        "locale": "ar",
        "content_language": "ar,",
        "ac2": "wifi",
        "uoo": "1",
        "op_region": "IQ",
        "build_number": "37.0.1",
        "region": "IQ",
        "ts": "1751311566",
        "iid": "7521814657976928001",
        "device_id": "7405632852996097552",
        "openudid": "c79c40b21606bf59",
        "webcast_sdk_version": "3610",
        "webcast_language": "ar",
        "webcast_locale": "ar_IQ",
        "es_version": "3",
        "effect_sdk_version": "17.6.0",
        "current_network_quality_info": '{"tcp_rtt":16,"quic_rtt":16,"http_rtt":584,"downstream_throughput_kbps":1400,"quic_send_loss_rate":-1,"quic_receive_loss_rate":-1,"net_effective_connection_type":3,"video_download_speed":1341}'
    }

    try:
        up = get(params=pr)
        
        def parse_cookies(cs):
            cookie_dict = {}
            for item in cs.split(';'):
                if item.strip():
                    try:
                        key, value = item.strip().split('=', 1)
                        cookie_dict[key.strip()] = value.strip()
                    except ValueError:
                        cookie_dict[item.strip()] = ''
            return cookie_dict

        cookies = parse_cookies(hd["cookie"])
        sg = sign(params=up, cookie=cookies)

        hd.update({
            'x-ss-req-ticket': sg['x-ss-req-ticket'],
            'x-ss-stub': sg['x-ss-stub'],
            'x-argus': sg["x-argus"],
            'x-gorgon': sg["x-gorgon"],
            'x-khronos': sg["x-khronos"],
            'x-ladon': sg["x-ladon"],
        })

        hd["accept-encoding"] = "identity"
        rs = requests.get(ur, headers=hd, params=up)
        
        try:
            jd = rs.json()
            return jd, rs
        except json.JSONDecodeError:
            return None, rs
        except Exception as e:
            return None, rs
        
    except Exception as e:
        return None, None

# الدالة من الكود الثاني (لجلب المعلومات الأساسية)
def get_basic_info_v2(target_username):
    """الدالة من الكود الثاني للحصول على المعلومات الأساسية"""
    un = target_username.strip().lstrip('@')
    scraper = cloudscraper.create_scraper()
    
    res_info = scraper.get(f"https://www.tiktok.com/@{un}", headers={"User-Agent": "Mozilla/5.0"})
    nickname, followers, likes, ui = "None", "None", "None", None

    if res_info.status_code == 200:
        soup = BeautifulSoup(res_info.text, 'html.parser')
        script_tag = soup.find('script', id='__UNIVERSAL_DATA_FOR_REHYDRATION__')
        if script_tag:
            try:
                data = json.loads(script_tag.text)
                user_info = data['__DEFAULT_SCOPE__']['webapp.user-detail']['userInfo']
                nickname = user_info['user'].get('nickname', 'None')
                followers = user_info['stats'].get('followerCount', 'None')
                likes = user_info['stats'].get('heartCount', 'None')
                ui = user_info['user'].get('id')
            except: 
                pass

    level_val = "None"
    if ui:
        ur_webcast = "https://webcast22-normal-c-alisg.tiktokv.com/webcast/user/"
        hd_webcast = {
            "Host": "webcast22-normal-c-alisg.tiktokv.com",
            "cookie": "store-idc=alisg; passport_csrf_token=20e9da8b0e16abaa45d4ce2ad75a1325; sid_tt=686e699e8bbbc4e9f5e08d31c038c8e4; sessionid=686e699e8bbbc4e9f5e08d31c038c8e4;",
            "user-agent": "com.zhiliaoapp.musically/2023700010 (Linux; U; Android 11; ar; SM-A105F)",
            "x-tt-pba-enable": "1", "sdk-version": "2", "aid": "1233"
        }
        pr_webcast = {
            "target_uid": ui, "packed_level": "2", "device_platform": "android", "aid": "1233",
        }
        try:
            up_final = get(params=pr_webcast)
            def parse_cookies_simple(cs):
                return {i.split('=')[0].strip(): i.split('=')[1].strip() for i in cs.split(';') if '=' in i}
            
            sg_final = sign(params=up_final, cookie=parse_cookies_simple(hd_webcast["cookie"]))
            hd_webcast.update({
                'x-ss-req-ticket': sg_final['x-ss-req-ticket'],
                'x-ss-stub': sg_final['x-ss-stub'],
                'x-argus': sg_final["x-argus"],
                'x-gorgon': sg_final["x-gorgon"],
                'x-khronos': sg_final["x-khronos"]
            })
            
            rs_final = requests.get(ur_webcast, headers=hd_webcast, params=up_final)
            jd_data = rs_final.json()
            if jd_data.get('status_code') == 0:
                badges = jd_data.get('data', {}).get('badge_list', [])
                for bg in badges:
                    pat = bg.get('combine', {}).get('text', {}).get('default_pattern', '')
                    if pat: 
                        level_val = pat
        except: 
            pass

    return {
        "username": un,
        "nickname": nickname,
        "followers": followers,
        "likes": likes,
        "level": level_val,
        "user_id": ui
    }

# الدالة الرئيسية التي تجمع كل المعلومات
def get_all_user_info(username):
    """جمع جميع المعلومات من الكودين"""
    
    # الخطوة 1: الحصول على user_id باستخدام الكود الأول
    user_id_method1 = get_user_id_v1(username)
    
    # الخطوة 2: الحصول على المعلومات الأساسية باستخدام الكود الثاني
    basic_info = get_basic_info_v2(username)
    
    # الخطوة 3: الحصول على المعلومات التفصيلية باستخدام الكود الأول
    detailed_info = None
    detailed_raw = None
    
    # استخدام user_id من الكود الأول أو الثاني
    user_id_to_use = user_id_method1 if user_id_method1 else basic_info.get("user_id")
    
    if user_id_to_use:
        detailed_info, detailed_raw = get_detailed_info_v1(user_id_to_use)
    
    # معالجة المعلومات التفصيلية
    detailed_data = {}
    level_info = "None"
    
    if detailed_info and detailed_info.get('status_code') == 0:
        detailed_data = detailed_info.get('data', {})
        
        # استخراج معلومات المستوى
        if 'badge_list' in detailed_data:
            for badge in detailed_data['badge_list']:
                combine = badge.get('combine', {})
                text_data = combine.get('text', {})
                if 'default_pattern' in text_data:
                    level_info = text_data['default_pattern']
                    break
    
    # تجميع جميع النتائج
    result = {
        "status": "success",
        "user": {
            "username": username,
            "user_id_method1": user_id_method1,
            "user_id_method2": basic_info.get("user_id"),
            "final_user_id": user_id_to_use
        },
        "basic_info": {
            "nickname": basic_info.get("nickname"),
            "followers": basic_info.get("followers"),
            "likes": basic_info.get("likes"),
            "level_from_basic": basic_info.get("level")
        },
        "detailed_info": {
            "level_from_detailed": level_info,
            "has_detailed_data": detailed_info is not None,
            "detailed_status_code": detailed_info.get('status_code') if detailed_info else None
        },
        "raw_data_available": {
            "basic_raw": basic_info,
            "detailed_raw_keys": list(detailed_data.keys()) if detailed_data else []
        }
    }
    
    # إضافة بيانات إضافية إذا كانت متوفرة
    if detailed_data:
        # يمكن إضافة حقول إضافية هنا حسب الحاجة
        if 'user' in detailed_data:
            result["detailed_info"]["user_data"] = detailed_data['user']
        
        if 'room' in detailed_data:
            result["detailed_info"]["room_data"] = detailed_data['room']
    
    return result

# واجهة API
@app.route('/tiktok/full', methods=['GET'])
def get_full_info():
    """API endpoint للحصول على جميع معلومات المستخدم"""
    username = request.args.get('user')
    if not username:
        return jsonify({
            "status": "error",
            "message": "يرجى تقديم اسم المستخدم. استخدم: /tiktok/full?user=username"
        }), 400
    
    try:
        result = get_all_user_info(username)
        return jsonify(result)
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"حدث خطأ: {str(e)}"
        }), 500

@app.route('/tiktok/basic', methods=['GET'])
def get_basic_info():
    """API endpoint للحصول على المعلومات الأساسية فقط"""
    username = request.args.get('user')
    if not username:
        return jsonify({
            "status": "error",
            "message": "يرجى تقديم اسم المستخدم. استخدم: /tiktok/basic?user=username"
        }), 400
    
    try:
        result = get_basic_info_v2(username)
        return jsonify({"status": "success", "data": result})
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"حدث خطأ: {str(e)}"
        }), 500

@app.route('/tiktok/detailed', methods=['GET'])
def get_detailed_info():
    """API endpoint للحصول على المعلومات التفصيلية فقط"""
    username = request.args.get('user')
    if not username:
        return jsonify({
            "status": "error",
            "message": "يرجى تقديم اسم المستخدم. استخدم: /tiktok/detailed?user=username"
        }), 400
    
    try:
        # الحصول على user_id أولاً
        user_id = get_user_id_v1(username)
        if not user_id:
            user_info = get_basic_info_v2(username)
            user_id = user_info.get("user_id")
        
        if not user_id:
            return jsonify({
                "status": "error",
                "message": "تعذر العثور على معرف المستخدم"
            }), 404
        
        detailed_info, raw_response = get_detailed_info_v1(user_id)
        
        if detailed_info and detailed_info.get('status_code') == 0:
            return jsonify({
                "status": "success",
                "user_id": user_id,
                "data": detailed_info.get('data', {})
            })
        else:
            return jsonify({
                "status": "error",
                "message": "تعذر الحصول على المعلومات التفصيلية",
                "raw_status": detailed_info.get('status_code') if detailed_info else None
            }), 500
            
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"حدث خطأ: {str(e)}"
        }), 500

@app.route('/tiktok/id', methods=['GET'])
def get_user_id():
    """API endpoint للحصول على معرف المستخدم فقط"""
    username = request.args.get('user')
    if not username:
        return jsonify({
            "status": "error",
            "message": "يرجى تقديم اسم المستخدم. استخدم: /tiktok/id?user=username"
        }), 400
    
    try:
        # تجربة الطريقة الأولى
        user_id1 = get_user_id_v1(username)
        
        # تجربة الطريقة الثانية
        basic_info = get_basic_info_v2(username)
        user_id2 = basic_info.get("user_id")
        
        result = {
            "status": "success",
            "username": username,
            "user_ids": {
                "method1": user_id1,
                "method2": user_id2
            },
            "final_recommended": user_id1 if user_id1 else user_id2
        }
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"حدث خطأ: {str(e)}"
        }), 500

@app.route('/', methods=['GET'])
def index():
    """الصفحة الرئيسية مع شرح API"""
    return jsonify({
        "message": "TikTok Information API",
        "endpoints": {
            "/tiktok/full?user=USERNAME": "جميع المعلومات (الرابط المطلوب)",
            "/tiktok/basic?user=USERNAME": "المعلومات الأساسية فقط",
            "/tiktok/detailed?user=USERNAME": "المعلومات التفصيلية فقط",
            "/tiktok/id?user=USERNAME": "معرف المستخدم فقط"
        },
        "note": "استبدل USERNAME باسم مستخدم TikTok الحقيقي"
    })

app = app

if __name__ == '__main__':
    print("Starting TikTok API Server...")
    print("Endpoints:")
    print("1. /tiktok/full?user=USERNAME")
    print("2. /tiktok/basic?user=USERNAME")
    print("3. /tiktok/detailed?user=USERNAME")
    print("4. /tiktok/id?user=USERNAME")
    app.run(host='0.0.0.0', port=5000, debug=True)
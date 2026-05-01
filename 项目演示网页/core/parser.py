import re

def extract_elements(text):
    return {
        "案号": re.findall(r"\(\d+\)京\d+民初\d+号", text)[0] if re.findall(r"\(\d+\)京\d+民初\d+号", text) else "未提取",
        "程序": "简易程序" if "简易程序" in text else "普通程序",
        "公告送达": "是" if "公告送达" in text else "否"
    }
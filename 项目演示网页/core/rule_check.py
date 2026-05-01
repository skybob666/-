import re

def run_rule_check(text):
    clues = []
    text = re.sub(r"\s+", " ", text)

    if "公告送达" in text and "公告费" in text and "直接支付" in text:
        clues.append("公告费表述不规范")
    if "简易程序" in text and "公告送达" in text and "转为普通" not in text:
        clues.append("简易程序违规公告送达")
    if "支付" in text and "加倍支付迟延履行期间债务利息" not in text:
        clues.append("未载明加倍迟延履行利息")
    return clues
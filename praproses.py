import re
import emoji

STOP = set("yang dan di ke dari pada dalam dengan untuk ini itu tersebut oleh kepada sebagai secara serta adalah merupakan sebuah para si sang pun nya".split())

def bersih(teks):
    teks = re.sub(r"https?://\S+|www\.\S+|@[\w.]+", " ", teks.lower())
    teks = emoji.replace_emoji(teks, replace=" ")
    # Pertahankan kata di balik tanda pagar, misalnya #TolakZonasi menjadi tolakzonasi.
    tokens = re.findall(r"[^\W\d_]+", teks, flags=re.UNICODE)
    return " ".join(t for t in tokens if t not in STOP)

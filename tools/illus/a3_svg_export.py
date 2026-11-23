"""Embed the existing Pretendard OFL font so lecture SVGs don't use OS fallback.

The installed originals retain their SIL OFL licensing metadata in the subset.
This helper is local to the new a3 illustration generators; illuskit stays unchanged.
"""
import base64, io, os, re
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
import illuskit

def _embed(path):
    p = Path(path)
    src = p.read_text(encoding='utf-8')
    text = ''.join(re.findall(r'<text\b[^>]*>(.*?)</text>', src, re.S))
    root = Path(os.environ['LOCALAPPDATA'])/'Microsoft/Windows/Fonts'
    styles=[]
    for weight,filename in [('100 550','Pretendard-Regular.ttf'),('551 900','Pretendard-Bold.ttf')]:
        font = TTFont(root/filename)
        options=subset.Options()
        options.name_IDs=['*']
        sub=subset.Subsetter(options=options)
        sub.populate(text=text)
        sub.subset(font)
        font.flavor='woff2'
        buf=io.BytesIO(); font.save(buf)
        data=base64.b64encode(buf.getvalue()).decode('ascii')
        styles.append('@font-face{font-family:Pretendard;font-style:normal;font-weight:'+weight+';src:url(data:font/woff2;base64,'+data+') format("woff2")}')
    end=src.index('>')+1
    src=src[:end]+'\n<!-- Pretendard: SIL Open Font License 1.1, copyright Kil Hyung-jin. Font subsets retain license metadata. -->\n<style>'+''.join(styles)+'</style>'+src[end:]
    p.write_text(src,encoding='utf-8')
    return str(p)

def save(name,body,comment=''):
    return _embed(illuskit.save(name,body,comment))
def save_sized(name,body,w,h,comment=''):
    return _embed(illuskit.save_sized(name,body,w,h,comment))

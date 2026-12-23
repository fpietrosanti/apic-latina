#!/usr/bin/env python3
"""Revisione del cinese nei documenti (ticket #2): applica le stesse sostituzioni
a documenti/markdown/*.md e a word/document.xml dei DOCX. Idempotente."""
from pathlib import Path
import sys, zipfile, shutil, tempfile
ROOT = Path(__file__).resolve().parents[2]
R = [
("两种文化，同一片土地，共创未来。华人及具有中国文化背景的居民是拉蒂纳地区的一部分。我们倡议成立一个开放的协会，欢迎中国公民、华裔意大利人、年轻人、中意家庭和所有愿意推动中意交流的人共同参与。",
 "两种文化，同一片土地，共创未来。华人以及具有中华文化背景的居民，早已是拉蒂纳地区不可或缺的一部分。我们倡议成立一个开放的协会，诚邀中国公民、华裔意大利人、年轻人、中意家庭，以及所有愿意推动中意交流的朋友共同参与。"),
("我们希望通过文化与教育、体育与社交、经济与商务交流及家庭与青少年四大领域，促进友谊、公民参与和共同发展。我们将尊重每个人的尊严，增进两种文化的相互了解，与公共机构、学校、企业和社会组织合作。",
 "我们希望在文化教育、体育社交、经贸交流、家庭与青少年四大领域开展活动，增进友谊，鼓励公民参与，实现共同发展。我们尊重每一个人的尊严，致力于增进两种文化之间的相互了解，并与公共机构、学校、企业和社会组织携手合作。"),
("协会将独立、民主、非营利，并向所有认同协会宗旨的人开放。双语服务旨在便利交流，而非入会限制。",
 "协会坚持独立、民主和非营利的原则，向所有认同协会宗旨的人开放。提供双语服务是为了方便交流，而不是设置入会门槛。"),
("APIC拟在拉蒂纳及全省建设开放的中意交流协会，欢迎中国公民、华裔意大利人、中意家庭和所有认同使命的人。通过文化与语言、体育与棋类、亲子和学校活动、商务与科技交流促进双向了解与地方发展。各项目以开源及公共资源理念组织，欢迎个人贡献或负责项目，并明确目标、任务和资源。",
 "APIC计划在拉蒂纳市及拉蒂纳省成立一个开放的中意交流协会，欢迎中国公民、华裔意大利人、中意家庭以及所有认同协会使命的人加入。协会将通过文化与语言、体育与棋牌、亲子与校园活动、经贸与科技交流，增进相互了解，促进地方发展。各项目借鉴开源和公共资源（commons）理念组织运作，每个项目都有明确的目标、任务和资源，欢迎大家贡献力量或担任项目负责人。"),
("欧洲与中国人工智能及数字公共资源交流日", "中欧人工智能与数字公共资源交流日"),
]
def fix(s):
    n = 0
    for a, b in R:
        n += s.count(a); s = s.replace(a, b)
    return s, n
tot = 0
for f in (ROOT/'documenti/markdown').glob('*.md'):
    s, n = fix(f.read_text()); f.write_text(s); tot += n
for f in (ROOT/'documenti/docx').glob('*.docx'):
    with zipfile.ZipFile(f) as z:
        items = [(i, z.read(i.filename)) for i in z.infolist()]
    out = []
    for i, data in items:
        if i.filename == 'word/document.xml':
            s, n = fix(data.decode()); data = s.encode(); tot += n
        out.append((i, data))
    tmp = Path(tempfile.mktemp(suffix='.docx'))
    with zipfile.ZipFile(tmp, 'w') as z:
        for i, data in out: z.writestr(i, data)
    shutil.move(tmp, f)
print(f'OK: {tot} sostituzioni applicate')

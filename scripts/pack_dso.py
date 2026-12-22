"""Deep-sky objects for the stargazing page: the Messier list and bright NGC/IC objects from OpenNGC
(Mattia Verga, CC BY-SA 4.0), with Messier distances from Fred Espenak's Messier catalog (astropixels.com)
and Chinese names added by hand. Writes out/dso.json.

Each object: [id, english name, chinese name, type, ra deg, dec deg, major arcmin, minor arcmin, position angle deg,
              magnitude, distance light years (0 = unknown), photo (0 none, 1 DSS2 colour, 2 Pan-STARRS colour), photo field deg]
"""
import csv, json, math, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/dl/openngc'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/out/dso.json'

# Messier distances in light years (astropixels.com Messier catalog), a few updated to current values
DIST = {1: 6300, 2: 37900, 3: 33900, 4: 7200, 5: 24500, 6: 1600, 7: 800, 8: 5200, 9: 26700, 10: 14400, 11: 6000, 12: 16000,
  13: 25100, 14: 29000, 15: 33600, 16: 7000, 17: 5000, 18: 4900, 19: 28400, 20: 5200, 21: 4250, 22: 10400, 23: 2150, 24: 10000,
  25: 2000, 26: 5000, 27: 1250, 28: 18600, 29: 4000, 30: 26100, 31: 2500000, 32: 2500000, 33: 2900000, 34: 1400, 35: 2800,
  36: 4100, 37: 4400, 38: 4200, 39: 825, 40: 510, 41: 2300, 42: 1350, 43: 1350, 44: 577, 45: 444, 46: 5400, 47: 1600, 48: 1500,
  49: 60000000, 50: 3000, 51: 37000000, 52: 5000, 53: 59700, 54: 88700, 55: 17600, 56: 32900, 57: 2300, 58: 60000000,
  59: 60000000, 60: 60000000, 61: 60000000, 62: 22500, 63: 37000000, 64: 19000000, 65: 35000000, 66: 35000000, 67: 2700,
  68: 33300, 69: 28000, 70: 29400, 71: 12700, 72: 55400, 73: 2000, 74: 35000000, 75: 61300, 76: 3400, 77: 60000000, 78: 1600,
  79: 42100, 80: 32600, 81: 12000000, 82: 12000000, 83: 15000000, 84: 60000000, 85: 60000000, 86: 60000000, 87: 60000000,
  88: 60000000, 89: 60000000, 90: 60000000, 91: 60000000, 92: 26700, 93: 3600, 94: 15000000, 95: 38000000, 96: 38000000,
  97: 2600, 98: 60000000, 99: 60000000, 100: 60000000, 101: 27000000, 102: 40000000, 103: 8500, 104: 50000000, 105: 38000000,
  106: 25000000, 107: 20900, 108: 45000000, 109: 55000000, 110: 2500000}

ZH = {'M1': '蟹状星云', 'M6': '蝴蝶星团', 'M7': '托勒密星团', 'M8': '礁湖星云', 'M11': '野鸭星团', 'M13': '武仙座大球状星团',
  'M16': '鹰状星云', 'M17': 'ω星云', 'M20': '三叶星云', 'M24': '人马座小恒星云', 'M27': '哑铃星云', 'M31': '仙女座星系',
  'M33': '三角座星系', 'M40': '温尼克4', 'M42': '猎户座大星云', 'M43': '德梅朗星云', 'M44': '蜂巢星团（鬼宿积尸气）', 'M45': '昴星团（昴宿）',
  'M51': '涡状星系', 'M57': '环状星云', 'M63': '向日葵星系', 'M64': '黑眼睛星系', 'M65': '狮子座三重星系', 'M66': '狮子座三重星系',
  'M74': '幻影星系', 'M76': '小哑铃星云', 'M81': '波德星系', 'M82': '雪茄星系', 'M83': '南风车星系', 'M87': '室女座A', 'M97': '夜枭星云',
  'M101': '风车星系', 'M102': '纺锤星系', 'M104': '草帽星系',
  'NGC 869': '英仙座双星团', 'NGC 884': '英仙座双星团', 'NGC 5139': '半人马座ω星团', 'NGC 104': '杜鹃座47', 'NGC 253': '玉夫座星系',
  'NGC 2070': '蜘蛛星云', 'NGC 3372': '船底座η星云', 'NGC 7000': '北美洲星云', 'NGC 6960': '面纱星云', 'NGC 6992': '面纱星云',
  'NGC 6995': '面纱星云', 'NGC 2237': '玫瑰星云', 'NGC 2244': '玫瑰星云星团', 'NGC 1499': '加州星云', 'NGC 7293': '螺旋星云',
  'NGC 6543': '猫眼星云', 'NGC 2392': '爱斯基摩星云', 'NGC 4565': '针状星系', 'NGC 5128': '半人马座A', 'NGC 2264': '圣诞树星团',
  'NGC 7009': '土星状星云', 'NGC 4755': '宝盒星团', 'NGC 7662': '蓝雪球星云', 'NGC 457': '猫头鹰星团', 'NGC 3532': '许愿井星团',
  'IC 2602': '南昴星团', 'Mel 111': '后发星团', 'IC 434': '马头星云一带', 'NGC 1977': '跑步者星云', 'LMC': '大麦哲伦云', 'SMC': '小麦哲伦云'}

EN_FIX = {'M102': 'Spindle Galaxy (often taken as M102)', 'NGC 5866': 'Spindle Galaxy', 'IC 434': 'Horsehead Nebula region',
  'M45': 'Pleiades', 'M44': 'Beehive Cluster', 'M42': 'Orion Nebula', 'M31': 'Andromeda Galaxy', 'M33': 'Triangulum Galaxy',
  'M8': 'Lagoon Nebula', 'M20': 'Trifid Nebula', 'M16': 'Eagle Nebula', 'M17': 'Omega Nebula', 'M27': 'Dumbbell Nebula',
  'M57': 'Ring Nebula', 'M1': 'Crab Nebula', 'M51': 'Whirlpool Galaxy', 'M104': 'Sombrero Galaxy', 'M101': 'Pinwheel Galaxy'}

TYPE = {'G': 'G', 'GPair': 'G', 'GTrpl': 'G', 'GGroup': 'G', 'GCl': 'GC', 'OCl': 'OC', 'Cl+N': 'CN', 'PN': 'PN', 'Neb': 'EN',
  'HII': 'EN', 'EmN': 'EN', 'RfN': 'RN', 'SNR': 'SN', '*Ass': 'SC', '**': 'DS', 'Other': 'AS'}

def deg(s, hours):
    sg = -1 if s.strip().startswith('-') else 1
    p = [float(x) for x in s.strip().lstrip('+-').split(':')]
    v = p[0] + p[1] / 60 + p[2] / 3600
    return sg * v * (15 if hours else 1)

def ident(name):
    for pre in ('NGC', 'IC', 'Mel', 'Cr', 'MWSC'):
        if name.startswith(pre):
            n = name[len(pre):]
            core = n.rstrip('ABCDEFGHIJKLMNOPQRSTUVWXYZ_')
            tail = n[len(core):]
            return f'{pre} {int(core)}{tail}' if core.isdigit() else name
    return name

rows = []
for f in ('NGC.csv', 'addendum.csv'):
    rows += list(csv.DictReader(open(f'{SRC}/{f}', encoding='utf-8'), delimiter=';'))

def mag(r):
    for k in ('V-Mag', 'B-Mag'):
        if r[k]:
            return float(r[k]) - (0.8 if k == 'B-Mag' and r['Type'] in ('G', 'GPair', 'GTrpl') else 0)
    return None

out, seen = [], set()
for r in rows:
    t = TYPE.get(r['Type'])
    m = int(r['M']) if r['M'] else 0
    if r['Name'] == 'M102':
        continue                                  # OpenNGC lists M102 as a duplicate of M101
    nid = ident(r['Name'])
    if nid == 'NGC 5866':
        m = 102
    mg = mag(r)
    maj = float(r['MajAx'] or 0); mn = float(r['MinAx'] or 0) or maj
    keep = m > 0 or (t and t not in ('DS', 'AS') and (
        (mg is not None and mg <= 10.0) or (t in ('G', 'GC', 'PN') and mg is not None and mg <= 11.0) or
        (t in ('EN', 'RN', 'SN', 'CN') and maj >= 10) or nid in ZH))
    if not keep or not t:
        if not (m > 0):
            continue
        t = t or 'AS'
    oid = f'M{m}' if m else nid
    if oid in seen:
        continue
    seen.add(oid)
    names = [s.strip() for s in (r['Common names'] or '').split(',') if s.strip()]
    en = EN_FIX.get(oid) or EN_FIX.get(nid) or (names[0] if names else '')
    zh = ZH.get(oid) or ZH.get(nid) or ''
    ra, dec = deg(r['RA'], True), deg(r['Dec'], False)
    pa = float(r['PosAng']) if r['PosAng'] else 0
    if not maj:
        maj = mn = {'PN': 0.5, 'GC': 5, 'OC': 10, 'G': 2}.get(t, 3)
    if mg is None:                                # no magnitude listed: treat as faint, and give no gaze label unless it is named
        mg = {'EN': 9.5, 'RN': 9.5, 'SN': 9, 'CN': 8.5}.get(t, 11)
    dist = DIST.get(m, 0) if m else 0
    # survey photo: Messier objects and the brighter extended objects, Pan-STARRS where it covers the sky and the object is small
    photo = m > 0 or (t not in ('OC', 'DS', 'AS') and (mg <= 9.5 and maj >= 2 or t in ('EN', 'RN', 'SN', 'CN') and maj >= 10)) or nid in ZH
    fov = min(6.0, max(8, maj * 1.5) / 60)
    survey = 0 if not photo or t == 'DS' else (2 if dec > -29 and maj < 25 and t in ('G', 'PN', 'GC') else 1)
    out.append([oid, en, zh, t, round(ra, 4), round(dec, 4), round(maj, 2), round(mn, 2), round(pa), round(mg, 1), dist, survey, round(fov, 3)])

# the Magellanic Clouds are not NGC objects
out.append(['LMC', 'Large Magellanic Cloud', ZH['LMC'], 'G', 80.894, -69.756, 645, 550, 170, 0.9, 163000, 0, 0])
out.append(['SMC', 'Small Magellanic Cloud', ZH['SMC'], 'G', 13.187, -72.829, 320, 185, 45, 2.7, 200000, 0, 0])
out.sort(key=lambda o: (0 if o[0].startswith('M') and o[0][1:].isdigit() else 1, int(o[0][1:]) if o[0][1:].isdigit() else 0, o[9]))
json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print(len(out), 'objects;', sum(1 for o in out if o[0][0] == 'M' and o[0][1:].isdigit()), 'Messier;', sum(1 for o in out if o[11]), 'with photos;',
      Counter(o[3] for o in out))

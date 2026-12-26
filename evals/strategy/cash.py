"""Reproduce all 12 monthly cash balances in the fictional board case."""
import json
from pathlib import Path

def balances(initial, operations, repay=4, close=None):
    assert len(operations)==12
    result=[initial]
    for m,op in enumerate(operations,1):
        if close is not None and m>close:
            result.append(result[-1])
            continue
        result.append(result[-1]+op-180*(m==repay)-80*(m==close))
    return result

paths={
    '立即出售':[600+170-220-180]*13,
    '维持现状':balances(600,[-45]*12),
    '裁员 · 留客':balances(480,[-45]*2+[20]*10),
    '裁员 · 丢客即退':balances(480,[-45,-45,20]+[0]*9,3,3),
    '裁员 · 丢客硬撑':balances(480,[-45,-45,20]+[-35]*9),
    '转型 · 成功':balances(510,[-60]*4+[85]*8),
    '转型 · 失败即退':balances(510,[-60]*4+[0]*8,4,4),
    '转型 · 失败硬撑':balances(510,[-60]*4+[-65]*8),
    '验证 · 成功再转':balances(580,[-45,-150]+[-60]*3+[85]*7),
    '验证 · 验后退出':balances(580,[-45]+[0]*11,1,1)
}
if __name__=='__main__':
    for name,row in paths.items():
        print(name,min(row),row[-1],next((i for i,b in enumerate(row) if b<100),None))
    Path(__file__).with_name('cash.json').write_text(json.dumps(paths,ensure_ascii=False,indent=2),encoding='utf8')

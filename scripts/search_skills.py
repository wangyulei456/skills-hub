#!/usr/bin/env python3
"""在 GitHub 全站搜索 AI 技能仓库（SKILL.md / agent skills）。

用法：python3 search_skills.py 视频剪辑
      python3 search_skills.py "video editing" 20
无需密钥（GitHub 公开搜索接口，未登录有频率限制）。
"""
import json, sys, urllib.parse, urllib.request

def search(q, n=10):
    query = urllib.parse.quote(f'{q} in:name,description,readme')
    url = f'https://api.github.com/search/repositories?q={query}&sort=stars&order=desc&per_page={n}'
    req = urllib.request.Request(url, headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'skills-hub'})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.load(r)
    for it in data.get('items', []):
        print(f"★{it['stargazers_count']:<7} {it['full_name']}")
        print(f"         {it['html_url']}")
        desc = (it.get('description') or '')[:110]
        if desc:
            print(f"         {desc}")
        print(f"         更新：{it['pushed_at'][:10]}")
        print()

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('用法：python3 search_skills.py <关键词> [条数]')
        sys.exit(1)
    kw = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    print(f'=== 搜「{kw}」相关技能仓库（按星星排序）===\n')
    search(f'{kw} skill', n)
    print('=== 搜含 SKILL.md 的仓库 ===\n')
    search(f'{kw} SKILL.md', n)

"""Refresh the AI infrastructure PR showcase from GitHub's public search API.

Run: python3 scripts/update_contributions.py
Use --from-snapshot to rebuild offline from contributions.json.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import re
from datetime import datetime, timezone
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'contributions.json'
REPOSITORIES = [
    'sgl-project/sglang', 'sgl-project/sglang-omni',
    'sgl-project/sglang-neuron', 'vllm-project/vllm',
    'OpenRSI-Foundation/OpenRSI-Index',
    'LMCache/LMCache',
]


def search(state):
    query = f'is:pr is:public author:yihong-w is:{state} ' + ' '.join(f'repo:{r}' for r in REPOSITORIES)
    results = []
    page = 1
    while True:
        url = 'https://api.github.com/search/issues?' + urlencode(dict(q=query, per_page=100, page=page, sort='created', order='desc'))
        headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'yihong-w-profile'}
        if os.environ.get('GITHUB_TOKEN'):
            headers['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
        with urlopen(Request(url, headers=headers), timeout=30) as response:
            data = json.load(response)
        if data['incomplete_results'] or data['total_count'] > 1000:
            raise RuntimeError('Incomplete search; leave the existing snapshot unchanged.')
        for p in data['items']:
            repo = p['repository_url'].removeprefix('https://api.github.com/repos/')
            if repo not in REPOSITORIES:
                raise RuntimeError('Unexpected repository in search results')
            results.append(dict(repo=repo, number=p['number'], title=p['title'], url=p['html_url'], draft=p.get('draft', False), merged_at=p['pull_request'].get('merged_at'), updated_at=p['updated_at']))
        if len(results) >= data['total_count']:
            break
        if not data['items']:
            raise RuntimeError('Missing search page')
        page += 1
    if len({p['url'] for p in results}) != len(results):
        raise RuntimeError('Search changed during pagination; try again.')
    return results


def table(prs, merged):
    rows = ['| Repository | Contribution | ' + ('Merged' if merged else 'Status') + ' |', '| :--- | :--- | :--- |']
    for p in sorted(prs, key=lambda p: p.get('merged_at') or p.get('updated_at', ''), reverse=True):
        title = re.sub(r'^(?:\[[^]]+\]\s*)+', '', p['title']).replace('|', '\\|').replace('\n', ' ')
        status = p['merged_at'][:10] if merged else ('Draft' if p['draft'] else 'Open')
        rows.append(f"| **{p['repo'].split('/')[-1]}** | [#{p['number']} · {title}]({p['url']}) | {status} |")
    return '\n'.join(rows)


def render(data):
    merged, opened = data['merged'], data['open']
    if any(p['repo'] not in REPOSITORIES for p in merged+opened):
        raise RuntimeError('Snapshot contains a repository outside the AI showcase')
    date = data['updated_at'][:10]
    scope = ' '.join(f'repo:{r}' for r in REPOSITORIES)
    merged_url = 'https://github.com/pulls?' + urlencode({'q': 'is:pr author:yihong-w is:merged '+scope})
    open_url = 'https://github.com/pulls?' + urlencode({'q': 'is:pr author:yihong-w is:open '+scope})
    return f'''### In progress · {len(opened)} open PRs

{table(opened, False)}

### Merged upstream · {len(merged)} PRs

{table(merged, True)}

<sub>Public AI infrastructure contributions · Status checked {date} · [Merged PRs]({merged_url}) · [Open PRs]({open_url})</sub>'''


def main():
    if '--from-snapshot' in sys.argv:
        data = json.loads(SNAPSHOT.read_text())
    else:
        data = dict(updated_at=datetime.now(timezone.utc).isoformat(), repositories=REPOSITORIES, merged=search('merged'), open=search('open'))
    content = render(data)
    path = ROOT / 'README.md'
    before, tail = path.read_text().split('<!-- contributions:start -->', 1)
    _, after = tail.split('<!-- contributions:end -->', 1)
    if '--from-snapshot' not in sys.argv:
        SNAPSHOT.write_text(json.dumps(data, indent=2) + '\n')
    readme = before + '<!-- contributions:start -->\n\n' + content + '\n\n<!-- contributions:end -->' + after
    alt = f"AI infrastructure contributions: {len(data['merged'])} merged upstream PRs and {len(data['open'])} open PRs across {len(REPOSITORIES)} repositories. Status checked {data['updated_at'][:10]}."
    readme = re.sub(r'alt="AI infrastructure contributions:[^"]+"', lambda _: f'alt="{alt}"', readme)
    scope = ' '.join(f'repo:{r}' for r in REPOSITORIES)
    all_prs = 'https://github.com/pulls?' + urlencode({'q': 'is:pr author:yihong-w '+scope})
    readme = re.sub(r'(<a href=")[^"]+("><picture>\s*<source[^>]+assets/upstream-dark\.svg)', lambda m: m[1] + all_prs + m[2], readme)
    path.write_text(readme)
    subprocess.run([sys.executable, str(ROOT/'scripts/generate_profile.py')], check=True)
    print(f"Updated {len(data['merged'])} merged and {len(data['open'])} open AI infrastructure PRs.")


if __name__ == '__main__':
    main()

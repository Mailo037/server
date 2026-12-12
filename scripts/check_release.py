"""Check a manually requested server release using read-only GitHub metadata."""
import json
import os
import re
import subprocess
import tomllib
from pathlib import Path


def api(path):
    return json.loads(subprocess.check_output(['gh', 'api', f'repos/glyphmusic/server/{path}']))


def check_refs(tag, sha):
    branch = api('branches/main')
    if branch['protected'] is not True or branch['commit']['sha'] != sha:
        raise ValueError('The requested SHA must still be the tip of protected main')
    ref = api(f'git/ref/tags/{tag}')
    if (ref['ref'] != f'refs/tags/{tag}' or ref['object']['type'] != 'commit'
            or ref['object']['sha'] != sha):
        raise ValueError('Expected an exact lightweight tag on the requested commit')


def check_release(tag, sha, workflow_sha):
    if not re.fullmatch(r'[a-f0-9]{40}', sha) or sha != workflow_sha:
        raise ValueError('Enter the full commit SHA used by this workflow')
    version = tomllib.loads(Path('Cargo.toml').read_text())['workspace']['package']['version']
    if (not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+', tag) or tag != f'v{version}'
            or json.loads(Path('npm/package.json').read_text())['version'] != version):
        raise ValueError('The tag must match the Cargo and npm versions')
    check_refs(tag, sha)

    env = api('environments/release')
    rules = api('environments/release/deployment-branch-policies')
    policy = env.get('deployment_branch_policy') or {}
    if (env.get('can_admins_bypass') is not False or policy.get('custom_branch_policies') is not True
            or rules['total_count'] != 1
            or [(p['type'], p['name']) for p in rules['branch_policies']] != [('branch', 'main')]):
        raise ValueError('Restrict release to main and disable administrator bypass')

    runs = api(f'actions/workflows/ci.yml/runs?event=push&branch=main&head_sha={sha}&per_page=1')
    run = next(iter(runs['workflow_runs']), {})
    if (run.get('head_sha') != sha or run['head_branch'] != 'main' or run['event'] != 'push'
            or run['path'] != '.github/workflows/ci.yml' or run['status'] != 'completed'
            or run['conclusion'] != 'success'):
        raise ValueError('The latest main push CI run for this exact commit must have passed')


if __name__ == '__main__':
    check_release(os.environ['RELEASE_TAG'], os.environ['RELEASE_SHA'], os.environ['GITHUB_SHA'])

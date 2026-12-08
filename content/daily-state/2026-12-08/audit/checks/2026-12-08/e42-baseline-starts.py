import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-baseline-starts', 'artifact': 'episode', 'type': 'number', 'story': 'Hono release', 'quote': 'coding agents using standard setups started a dev server in all fifteen test runs'}


def check(ctx):
    return ctx.require('hono', r'project made by create-hono for Cloudflare Workers', r'Without Hono CLI, the agent started a dev server in 15 of 15 runs', note='Specific no-CLI Cloudflare Workers setup, not all standard setups.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

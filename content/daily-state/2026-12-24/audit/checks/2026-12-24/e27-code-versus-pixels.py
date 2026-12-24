import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-code-versus-pixels', 'artifact': 'episode', 'type': 'comparison', 'story': 'GPT-Ada showcase', 'quote': 'GPT-Ada collaborating with artists to build editable 3D films and games through code and professional 3D tools rather than generating flat video pixels'}


def check(ctx):
    q = ctx.find('openai', r'GPT[‑-]Ada, a model that can write code and use professional 3D tools')
    if not (q and ctx.find('openai', r'artists can edit each of these elements independently') and ctx.find('openai', r'turn the world of an animated film into a playable game') and ctx.find('mr_salio', r'full 3D scene, not a video Gen model, built by artists working with GPT-Ada')):
        return ctx.need('openai', q, 'Need evidence for the workflow and the comparison.')
    return ctx.ok('openai', q, 'OpenAI describes the editable workflow and game adaptation; Salio describes the scene as 3D rather than generated video.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

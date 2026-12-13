"""From the research root, pass the local openai/math repository as argument."""
from pathlib import Path
import argparse
from prepare_period_join_lean302 import prepare


def build(repo):
    root = Path(__file__).resolve().parent
    prepare(repo)
    content = (root.parent / 'tmp/period302/JointCheck.lean').read_text(encoding='utf8')
    extra = (root / 'GammaBasis303.lean').read_text(encoding='utf8')
    imports, local = extra.split('/-!', 1)
    header = '\n'.join(line for line in imports.splitlines() if line.startswith('import Mathlib.'))
    dst = root.parent / 'tmp/period303/FourRows.lean'
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(header + '\n' + content + '\n/-!' + local, encoding='utf8')
    print(dst)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path)
    build(parser.parse_args().repo)

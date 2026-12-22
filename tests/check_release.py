"""Pre-release check: run before `git push` and before uploading to PyPI.

    python tests/check_release.py

1. Runs the test suite (opens the real window briefly).
2. Builds the sdist and wheel into a temporary folder.
3. Validates their metadata with twine.
4. Installs the wheel into a brand-new virtual environment and starts the
   app from there, so a missing module or dependency is caught before users
   see it.

Nothing is uploaded and nothing is left in the repository.
"""
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Runs inside the fresh environment: build the whole window, then close it.
START_APP = (
    "from p2i import main; root = main.create_root(); app = main.P2IApp(root); "
    "root.update(); "
    "assert app.dnd_manager.is_available(), 'drag and drop did not load'; "
    "import os, p2i; "
    "assert os.path.exists(os.path.join(os.path.dirname(p2i.__file__), "
    "'resources', 'icon', 'app_icon.ico')), 'icon missing from the wheel'; "
    "root.destroy(); print('app started, drag and drop available, icon present')"
)


def run(title, *cmd, cwd=REPO):
    print(f"\n=== {title} ===", flush=True)
    result = subprocess.run(cmd, cwd=cwd)
    if result.returncode != 0:
        sys.exit(f"\nFAILED: {title}")


def main():
    py = sys.executable
    run("Tests", py, "-m", "pytest", "tests", "-q")

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        dist = os.path.join(tmp, "dist")
        run("Build sdist and wheel", py, "-m", "build", "--outdir", dist)

        files = [os.path.join(dist, name) for name in os.listdir(dist)]
        run("Check package metadata", py, "-m", "twine", "check", "--strict", *files)

        env = os.path.join(tmp, "env")
        run("Create clean environment", py, "-m", "venv", env)
        env_py = os.path.join(env, "Scripts" if os.name == "nt" else "bin", "python")
        wheel = next(f for f in files if f.endswith(".whl"))
        run("Install the wheel", env_py, "-m", "pip", "install", "--quiet", wheel)
        # Run from the temp folder so the repo's own files cannot be imported.
        run("Start the installed app", env_py, "-c", START_APP, cwd=tmp)

    print("\nAll checks passed.")


if __name__ == "__main__":
    main()

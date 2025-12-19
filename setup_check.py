"""
Setup verification script - checks that all dependencies are installed correctly.
Run this after installing requirements.txt to ensure everything is working.
"""

import sys
from pathlib import Path


def check_import(module_name, package_name=None):
    """Try to import a module and report status."""
    package_name = package_name or module_name
    try:
        __import__(module_name)
        print(f"✓ {package_name:20s} - installed")
        return True
    except ImportError as e:
        print(f"✗ {package_name:20s} - NOT installed ({e})")
        return False


def check_directories():
    """Check that project directories exist."""
    print("\n" + "="*60)
    print("Checking Project Structure")
    print("="*60)

    required_dirs = [
        'data/raw',
        'data/processed',
        'data/cache',
        'src/data',
        'src/similarity',
        'src/visualization',
        'examples',
        'tests',
        'notebooks'
    ]

    all_exist = True
    for dir_path in required_dirs:
        full_path = Path(dir_path)
        exists = full_path.exists()
        status = "✓" if exists else "✗"
        print(f"{status} {dir_path:30s} - {'exists' if exists else 'MISSING'}")
        all_exist = all_exist and exists

    return all_exist


def check_dependencies():
    """Check all required Python packages."""
    print("\n" + "="*60)
    print("Checking Python Dependencies")
    print("="*60)

    dependencies = [
        ('pybaseball', 'pybaseball'),
        ('pandas', 'pandas'),
        ('numpy', 'numpy'),
        ('sklearn', 'scikit-learn'),
        ('matplotlib', 'matplotlib'),
        ('seaborn', 'seaborn'),
        ('plotly', 'plotly'),
        ('scipy', 'scipy'),
        ('requests', 'requests'),
    ]

    all_installed = True
    for module, package in dependencies:
        installed = check_import(module, package)
        all_installed = all_installed and installed

    return all_installed


def check_pybaseball_access():
    """Test pybaseball API access."""
    print("\n" + "="*60)
    print("Testing pybaseball Data Access")
    print("="*60)

    try:
        from pybaseball import cache
        cache.enable()
        print("✓ pybaseball cache enabled")

        # Try a minimal data fetch
        print("  Testing API access with small data fetch...")
        from pybaseball import batting_stats
        test_data = batting_stats(2023, 2023, qual=500)

        if test_data is not None and len(test_data) > 0:
            print(f"✓ Successfully fetched {len(test_data)} player records from 2023")
            print(f"  Columns available: {len(test_data.columns)}")
            return True
        else:
            print("✗ Data fetch returned empty results")
            return False

    except Exception as e:
        print(f"✗ pybaseball data fetch failed: {e}")
        return False


def check_project_modules():
    """Check that our custom modules can be imported."""
    print("\n" + "="*60)
    print("Checking Project Modules")
    print("="*60)

    # Add src to path
    sys.path.insert(0, str(Path.cwd()))

    modules = [
        'src.data.collector',
        'src.similarity.scorer',
        'src.visualization.comp_viz'
    ]

    all_working = True
    for module in modules:
        try:
            __import__(module)
            print(f"✓ {module:35s} - imports successfully")
        except ImportError as e:
            print(f"✗ {module:35s} - IMPORT ERROR: {e}")
            all_working = False

    return all_working


def main():
    """Run all checks."""
    print("\n" + "="*60)
    print("Baseball Free Agent Evaluation System - Setup Check")
    print("="*60)

    results = {
        'directories': check_directories(),
        'dependencies': check_dependencies(),
        'project_modules': check_project_modules(),
        'pybaseball': check_pybaseball_access()
    }

    print("\n" + "="*60)
    print("Summary")
    print("="*60)

    for check_name, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status:8s} - {check_name}")

    all_passed = all(results.values())

    print("\n" + "="*60)
    if all_passed:
        print("✓ ALL CHECKS PASSED - System is ready to use!")
        print("\nNext steps:")
        print("  1. Run: python examples/basic_comp_finder.py")
        print("  2. Run: python examples/comp_finder_with_viz.py")
        print("  3. Read: GETTING_STARTED.md")
    else:
        print("✗ SOME CHECKS FAILED - Please fix issues above")
        print("\nTroubleshooting:")
        if not results['dependencies']:
            print("  - Install dependencies: pip install -r requirements.txt")
        if not results['directories']:
            print("  - Recreate directories: mkdir -p data/{raw,processed,cache}")
        if not results['pybaseball']:
            print("  - Check internet connection")
            print("  - Try: pip install --upgrade pybaseball")

    print("="*60 + "\n")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
